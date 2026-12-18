import logging
import re
from collections.abc import Generator, Iterator
from pathlib import Path
from typing import Any

import allure
import pytest
from playwright.sync_api import (
    Browser,
    BrowserContext,
    Page,
    Route,
    sync_playwright,
)
from pytest import FixtureRequest

from config import config
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.home_page import HomePage

logger = logging.getLogger(__name__)

TRACKER_DOMAINS = (
    "googletagmanager.com",
    "google-analytics.com",
    "mc.yandex.ru",
    "analytics.tiktok.com",
    "tiktok.com",
    "connect.facebook.net",
    "facebook.com",
    "diginetica.net",
    "sentry.5element.by",
    "matomo.5element.by",
    "doubleclick.net",
    "hotjar.com",
    "criteo.com",
)
TRACKER_URL_PATTERN = re.compile(
    r"^https?://([a-z0-9-]+\.)*("
    + "|".join(re.escape(domain) for domain in TRACKER_DOMAINS)
    + r")(:\d+)?(/|$)",
    re.IGNORECASE,
)


def _abort_tracker(route: Route) -> None:
    route.abort()


@pytest.fixture(scope="session")
def browser() -> Iterator[Browser]:
    with sync_playwright() as p:
        browser_instance = p.chromium.launch(
            headless=config.headless,
            slow_mo=config.slow_mo)
        yield browser_instance
        browser_instance.close()


@pytest.fixture
def context(browser: Browser) -> Iterator[BrowserContext]:
    context = browser.new_context(
        viewport={
            "width": config.viewport_width,
            "height": config.viewport_height,
        },
        locale=config.locale,
        timezone_id=config.timezone)
    if config.block_trackers:
        context.route(TRACKER_URL_PATTERN, _abort_tracker)
    yield context
    context.close()


@pytest.fixture
def page(context: BrowserContext, request: FixtureRequest) -> Iterator[Page]:
    page = context.new_page()
    page.set_default_timeout(config.timeout)

    tracing_enabled = config.tracing
    if tracing_enabled:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield page

    rep_setup = getattr(request.node, "rep_setup", None)
    rep_call = getattr(request.node, "rep_call", None)
    failed = any(
        rep is not None and rep.failed for rep in (rep_setup, rep_call))
    if failed:
        # pytest-rerunfailures увеличивает execution_count перед каждым запуском.
        attempt = getattr(request.node, "execution_count", 1)
        suffix = f"_rerun{attempt - 1}" if attempt > 1 else ""
        _save_failure_artifacts(
            page, context, f"{request.node.name}{suffix}", tracing_enabled)
    elif tracing_enabled:
        context.tracing.stop()

    page.close()


def _save_failure_artifacts(
    page: Page,
    context: BrowserContext,
    test_name: str,
    tracing: bool,
) -> None:
    artifacts_dir = Path("test-results")
    artifacts_dir.mkdir(exist_ok=True)

    try:
        screenshot_path = artifacts_dir / f"{test_name}_failure.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
        allure.attach.file(
            str(screenshot_path),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG)
    except Exception as exc:  # noqa: BLE001
        logger.warning("Failed to capture failure screenshot: %s", exc)

    if tracing:
        trace_path = artifacts_dir / f"{test_name}_trace.zip"
        context.tracing.stop(path=str(trace_path))
        allure.attach.file(
            str(trace_path),
            name="playwright_trace",
            extension=".zip")


@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def catalog_page(page: Page) -> CatalogPage:
    return CatalogPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


# ─────────────────────────────────────────────────────────────
# Hook для pytest-rerunfailures — сохраняем отчёт о ретрае
# ─────────────────────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item,
    call: pytest.CallInfo[Any],
) -> Generator[None, Any, None]:
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # Логируем ретраи в Allure (пока не исчерпан лимит --reruns)
    if rep.when == "call" and rep.failed:
        attempt = getattr(item, "execution_count", 1)
        reruns = getattr(item.config.option, "reruns", 0) or 0
        if attempt <= reruns:
            allure.attach(
                f"Тест упал, будет ретрай #{attempt}",
                name="retry_info",
                attachment_type=allure.attachment_type.TEXT,
            )
