from pathlib import Path

import allure
import pytest
from pytest import FixtureRequest
from playwright.sync_api import sync_playwright

from config import config
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.home_page import HomePage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser_instance = p.chromium.launch(
            headless=config.headless,
            slow_mo=config.slow_mo)
        yield browser_instance
        browser_instance.close()


@pytest.fixture
def context(browser):
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        locale="ru-RU",
        timezone_id="Europe/Moscow")
    yield context
    context.close()


@pytest.fixture
def page(context, request: FixtureRequest):
    page = context.new_page()
    page.set_default_timeout(config.timeout)

    tracing = config.retries > 0
    if tracing:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield page

    rep_call = getattr(request.node, "rep_call", None)
    failed = rep_call is not None and rep_call.failed
    if failed:
        _save_failure_artifacts(page, context, request.node.name, tracing)
    elif tracing:
        context.tracing.stop()

    page.close()


def _save_failure_artifacts(page, context, test_name: str, tracing: bool) -> None:
    artifacts_dir = Path("test-results")
    artifacts_dir.mkdir(exist_ok=True)

    try:
        screenshot_path = artifacts_dir / f"{test_name}_failure.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
        allure.attach.file(
            str(screenshot_path),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG)
    except Exception:
        pass

    if tracing:
        trace_path = artifacts_dir / f"{test_name}_trace.zip"
        context.tracing.stop(path=str(trace_path))
        allure.attach.file(
            str(trace_path),
            name="playwright_trace",
            extension=".zip")


@pytest.fixture
def home_page(page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def catalog_page(page) -> CatalogPage:
    return CatalogPage(page)


@pytest.fixture
def cart_page(page) -> CartPage:
    return CartPage(page)


# ─────────────────────────────────────────────────────────────
# Hook для pytest-rerunfailures — сохраняем отчёт о ретрае
# ─────────────────────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # Логируем ретраи в Allure
    if rep.when == "call" and rep.failed and hasattr(rep, "rerun"):
        allure.attach(
            f"Тест упал, будет ретрай #{rep.rerun}",
            name="retry_info",
            attachment_type=allure.attachment_type.TEXT,
        )
