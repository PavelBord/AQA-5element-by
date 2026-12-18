# UI-автотесты интернет-магазина 5element.by

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![pytest](https://img.shields.io/badge/pytest-8.4.2-green)
![Playwright](https://img.shields.io/badge/Playwright-1.60.0-orange)
![Tests](https://img.shields.io/badge/tests-15%20passed-brightgreen)
[![UI Tests](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml/badge.svg)](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml)

Автотесты браузерного интерфейса сайта [5element.by](https://5element.by) на Python + pytest + Playwright. Архитектура построена по **Page Object Model**.

## Что покрыто

| Группа | Кол-во | Сценарии |
|---|---|---|
| `smoke` | 6 | заголовок главной, кнопка «Каталог», элементы шапки, ввод поискового запроса, принятие и отклонение cookie-баннера |
| `catalog` | 5 | открытие меню каталога, переход в категорию с главной, вложенный переход из меню каталога, карточки и цены товаров, сверка `data-product` с карточками |
| `cart` | 4 | добавление товара (название, цена, итог, кнопка заказа), увеличение количества и пересчёт суммы, полная очистка корзины, пустая корзина |

## Стек

- **Python** 3.9+ (в CI — 3.12)
- **pytest 8.4.2** — запуск тестов, метки, xdist, rerunfailures
- **Playwright 1.60.0** — управление Chromium, web-first assertions (`expect`)
- **Allure** — отчётность и артефакты падений (скриншот + Playwright trace)
- **ruff / mypy** — линтер и статическая типизация
- **Page Object Model** — локаторы и действия вынесены в классы страниц

## Структура проекта

```text
AQA-5element.by/
├── .env.example           # пример переменных окружения (скопировать в .env)
├── .github/
│   ├── dependabot.yml     # еженедельные PR-обновления pip- и actions-зависимостей
│   └── workflows/
│       └── tests.yml      # CI: lint + тесты, Allure-отчёт, артефакты, комментарий в PR
├── config.py              # Config: base_url, headless, slow_mo, timeout, tracing, trackers, browser
├── conftest.py            # фикстуры: browser, context, page, home_page, catalog_page, cart_page
├── pytest.ini             # testpaths, addopts, метки, распределение по воркерам
├── pyproject.toml         # настройки ruff и mypy
├── Makefile               # короткие команды запуска
├── requirements.txt       # зафиксированные версии зависимостей
├── requirements-dev.txt   # зависимости + ruff и mypy
├── pages/
│   ├── base_page.py       # общее для всех страниц: open, title, url, корзина
│   ├── home_page.py       # главная: шапка, меню каталога, cookie
│   ├── catalog_page.py    # каталог: карточки товаров, подкатегории, цены, кнопки «В корзину»
│   └── cart_page.py       # корзина: товары, количество, счётчик, «Итого», «Заказать», очистка
└── tests/
    ├── test_smoke.py      # 6 тестов
    ├── test_catalog.py    # 5 тестов
    └── test_cart.py       # 4 теста
```

## Быстрый старт

```bash
git clone https://github.com/PavelBord/AQA-5element-by.git
cd AQA-5element-by
cp .env.example .env   # опционально: настройки под себя
make install-dev       # venv, зависимости, Chromium + ruff/mypy
make test-fast
```

`make install` ставит только тестовые зависимости, `make install-dev` дополнительно устанавливает `ruff` и `mypy`.

## Запуск тестов

| Команда | Описание |
|---|---|
| `make test` | все тесты (headless, параллельно в 4 воркера) |
| `make test-fast` | все тесты быстро: headless, без `slow_mo` |
| `make test-headed` | все тесты с видимым браузером (для отладки) |
| `make test-parallel` | явный запуск в 4 воркера с `--dist=load` |
| `make test-debug` | видимый браузер + `PWDEBUG=1` (Playwright Inspector) |
| `make test-smoke` | только метка `smoke` |
| `make test-catalog` | только метка `catalog` |
| `make test-cart` | только метка `cart` |
| `make test-report` | открыть Allure отчёт (нужен [Allure CLI](https://allurereport.org/docs/install/)) |
| `make test-html` | открыть HTML отчёт `test-results/report.html` |
| `make lint` | запустить `ruff check .` и `mypy .` |
| `make install-deps` | переустановить зависимости и Chromium |
| `make clean` | удалить `venv`, кэши и артефакты |
| `make help` | список команд |

Можно запускать и через pytest напрямую:

```bash
source venv/bin/activate
pytest -m smoke
pytest -m "smoke or catalog"
pytest --collect-only -m cart
```

Настройки `pytest.ini` уже включают `-v`, `testpaths = tests`, `-n 4` и `--dist=load`, поэтому достаточно просто `pytest`. В CI дополнительно включены ретраи `--reruns 2 --reruns-delay 2` — локально падения видны сразу.

## Настройки

Параметры читаются из окружения/файла `.env` через `config.py` (`python-dotenv`):

| Переменная | По умолчанию | Описание |
|---|---|---|
| `BASE_URL` | `https://5element.by` | базовый URL тестируемого стенда (завершающий `/` обрезается) |
| `HEADLESS` | `true` | `true` — headless (быстро), `false` — видимое окно |
| `SLOW_MO` | `0` | замедление действий Playwright, мс (для отладки) |
| `TIMEOUT` | `30000` | таймаут действий и ожиданий, мс |
| `TRACING` | `true` | писать Playwright trace (при падении прикрепляется в Allure) |
| `BLOCK_TRACKERS` | `true` | блокировать запросы к аналитике/трекерам |
| `VIEWPORT_WIDTH` | `1920` | ширина viewport браузера |
| `VIEWPORT_HEIGHT` | `1080` | высота viewport браузера |
| `LOCALE` | `ru-RU` | локаль браузера |
| `TIMEZONE` | `Europe/Moscow` | таймзона браузера |

Булевы значения принимают `true/false`, `1/0`, `yes/no`, `on/off`; на невалидном значении выбрасывается понятная `ValueError`. Пример полного `.env` — в [`.env.example`](.env.example).

Количество воркеров (`-n 4`, `--dist=load`) задаётся в `pytest.ini`; ретраи — только в CI.

## Page Object Model

Каждая страница описана классом: локаторы хранятся в атрибутах/`@property`, действия — в методах. Тест оперирует понятными действиями, а ассерты — авто-ретрайными `expect(...)` из Playwright:

```python
@pytest.mark.cart
def test_add_product_to_cart(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    expected_name = catalog_page.product_name().strip()
    expected_price = _price_line(catalog_page.product_price())

    catalog_page.add_first_product_to_cart()

    expect(catalog_page.cart_counter).to_have_text("1")

    cart = catalog_page.open_cart()
    expect(cart.count).to_have_text("1")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_NAME_SELECTOR)
    ).to_have_text(expected_name)
    expect(cart.total).to_contain_text(expected_price)
    expect(cart.order_button).to_be_visible()
```

Если изменится вёрстка, правка делается в одном классе страницы, а не в десятках тестов.

## Ожидания и стабильность

- **Web-first assertions** `expect(locator)` автоматически опрашивают DOM до выполнения условия — меньше случайных падений на анимациях и асинхронных обновлениях.
- **Явные ожидания** в Page Object'ах: `wait_for_page_load()`, `wait_for_heading()`, `wait_for_products()`, `wait_for_cookie_banner()`, `wait_for_cart_counter()`. Никаких `sleep`.
- **Учёт гидратации Vue**: каталог ждёт активную кнопку «В корзину» (без класса `skeleton`), меню каталога открывается с повтором клика, пока не появится признак открытого меню.
- **Многоуровневые категории**: из меню каталога можно перейти в группу категорий, затем в подкатегорию и дойти до списка товаров.
- **Изоляция**: на каждый тест — новый `BrowserContext` (чистые cookie/корзина), viewport, локаль и таймзона из `Config`.
- **Блокировка трекеров**: запросы к аналитике и внешним сервисам (googletagmanager, yandex, facebook, tiktok, diginetica, sentry, matomo и др.) обрываются до отправки — тесты быстрее и стабильнее.

## Качество кода

```bash
make lint
```

- `ruff check .` — линтер (правила `E`, `F`, `I`, `W`, `B`, `target-version = py39`, длина строки 100).
- `mypy .` — строгая проверка типов для `config.py`, `conftest.py`, `pages/` и `tests/`.

Настройки находятся в `pyproject.toml`. В CI линтер и mypy запускаются отдельной джобой `lint`.

## Отчёты и артефакты

- `test-results/allure/` — сырые результаты Allure (`--alluredir`).
- `test-results/report.html` — самодостаточный HTML-отчёт (`pytest-html`).
- При падении теста сохраняются `test-results/<test>_failure.png` (full page) и `test-results/<test>_trace.zip` (Playwright trace) и прикрепляются к Allure-отчёту. Если тест запускался с ретраями, к имени добавляется `_rerunN`.

## CI

Workflow [`.github/workflows/tests.yml`](.github/workflows/tests.yml) запускается при `push` и `pull_request` в `main`/`develop`, а также вручную (`workflow_dispatch`).

1. джоба `lint` на `ubuntu-24.04` с Python 3.12 запускает `ruff` и `mypy`;
2. джоба `test` на `ubuntu-24.04` (Playwright 1.60 не поддерживает Ubuntu 26.04, который сейчас отдаётся под `ubuntu-latest`) с Python 3.12 кэширует pip-зависимости и браузеры Playwright, ставит зависимости из `requirements.txt` и Chromium (`playwright install --with-deps chromium`);
3. тесты запускаются в headless-режиме с ретраями `--reruns 2 --reruns-delay 2`;
4. загружаются артефакты: `allure-results`, `html-report`, при падении — скриншоты и трейсы;
5. отдельная джоба генерирует `allure-report` через официальный Allure CLI 2.46.2 (Java 17) и также загружает его артефактом;
6. в PR публикуется/обновляется комментарий со ссылками на отчёты.

Best practices в workflow: все действия запинены на commit SHA (актуальные major-версии с поддержкой Node 24), минимальные `permissions`, `concurrency` с отменой устаревших прогонов, `timeout-minutes` на джобы. [Dependabot](.github/dependabot.yml) еженедельно проверяет обновления pip-зависимостей и GitHub Actions.

Статус последнего прогона отображается бейджем в шапке README.

> Тесты обращаются к реальному сайту, поэтому результат зависит от его доступности и сети.

## Автор

PavelBord — [GitHub](https://github.com/PavelBord)
