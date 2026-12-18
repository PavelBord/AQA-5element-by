# UI-автотесты интернет-магазина 5element.by

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![pytest](https://img.shields.io/badge/pytest-8.4.2-green)
![Playwright](https://img.shields.io/badge/Playwright-1.60.0-orange)
![Tests](https://img.shields.io/badge/tests-10%20passed-brightgreen)
[![UI Tests](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml/badge.svg)](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml)

Автотесты браузерного интерфейса сайта [5element.by](https://5element.by) на Python + pytest + Playwright. Архитектура построена по **Page Object Model**.

## Что покрыто

| Группа | Сценарии |
|---|---|
| `smoke` | заголовок главной страницы, кнопка «Каталог», элементы шапки, cookie-баннер |
| `catalog` | открытие меню каталога, переход в категорию, карточки и цены товаров |
| `cart` | добавление товара в корзину, счётчик, пустая корзина |

## Стек

- **Python** 3.9+ (в CI — 3.12)
- **pytest 8.4.2** — запуск тестов, метки, xdist, rerunfailures
- **Playwright 1.60.0** — управление Chromium, web-first assertions (`expect`)
- **Allure** — отчётность и артефакты падений (скриншот + Playwright trace)
- **Page Object Model** — локаторы и действия вынесены в классы страниц

## Структура проекта

```text
AQA-5element.by/
├── .env.example           # пример переменных окружения (скопировать в .env)
├── .github/workflows/
│   └── tests.yml          # CI: тесты, Allure-отчёт, артефакты, комментарий в PR
├── config.py              # Config: base_url, headless, slow_mo, timeout, tracing, block_trackers
├── conftest.py            # фикстуры: browser, context, page, home_page, catalog_page, cart_page
├── pytest.ini             # testpaths, addopts, метки, распределение по воркерам
├── Makefile               # короткие команды запуска
├── requirements.txt       # зафиксированные версии зависимостей
├── pages/
│   ├── base_page.py       # общее для всех страниц: open, title, url, корзина
│   ├── home_page.py       # главная: шапка, меню каталога, cookie
│   ├── catalog_page.py    # каталог: карточки товаров, цены, кнопки «В корзину»
│   └── cart_page.py       # корзина: товары, счётчик, «Итого», «Заказать»
└── tests/
    ├── test_smoke.py      # 4 теста
    ├── test_catalog.py    # 4 теста
    └── test_cart.py       # 2 теста
```

## Быстрый старт

```bash
git clone https://github.com/PavelBord/AQA-5element-by.git
cd AQA-5element-by
cp .env.example .env   # опционально: настройки под себя
make install
make test-fast
```

`make install` создаст виртуальное окружение, установит зависимости из `requirements.txt` и скачает Chromium.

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
| `BASE_URL` | `https://5element.by` | базовый URL тестируемого стенда |
| `HEADLESS` | `true` | `true` — headless (быстро), `false` — видимое окно |
| `SLOW_MO` | `0` | замедление действий Playwright, мс (для отладки) |
| `TIMEOUT` | `30000` | таймаут действий и ожиданий, мс |
| `TRACING` | `true` | писать Playwright trace (при падении прикрепляется в Allure) |
| `BLOCK_TRACKERS` | `true` | блокировать запросы к аналитике/трекерам |

Булевы значения принимают `true/false`, `1/0`, `yes/no`, `on/off`. Пример полного `.env` — в [`.env.example`](.env.example).

Количество воркеров (`-n 4`, `--dist=load`) задаётся в `pytest.ini`; ретраи — только в CI.

## Page Object Model

Каждая страница описана классом: локаторы хранятся в атрибутах/`@property`, действия — в методах. Тест оперирует понятными действиями, а ассерты — авто-ретрайными `expect(...)` из Playwright:

```python
@pytest.mark.cart
def test_add_product_to_cart(catalog_page):
    catalog_page.open()
    expected_name = catalog_page.product_name().strip()

    catalog_page.add_first_product_to_cart()

    expect(catalog_page.cart_counter).to_have_text("1")

    cart = catalog_page.open_cart()
    expect(cart.count).to_have_text("1")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_NAME_SELECTOR)
    ).to_have_text(expected_name)
    expect(cart.order_button).to_be_visible()
```

Если изменится вёрстка, правка делается в одном классе страницы, а не в десятках тестов.

## Ожидания и стабильность

- **Web-first assertions** `expect(locator)` автоматически опрашивают DOM до выполнения условия — меньше случайных падений на анимациях и асинхронных обновлениях.
- **Явные ожидания** в Page Object'ах: `wait_for_page_load()`, `wait_for_products()`, `wait_for_cookie_banner()`, `wait_for_cart_counter()`. Никаких `sleep`.
- **Учёт гидратации Vue**: каталог ждёт активную кнопку «В корзину» (без класса `skeleton`), меню каталога открывается с повтором клика, пока не появится признак открытого меню.
- **Изоляция**: на каждый тест — новый `BrowserContext` (чистые cookie/корзина), viewport 1920×1080, `ru-RU`, `Europe/Moscow`.
- **Блокировка трекеров**: запросы к аналитике и внешним сервисам (googletagmanager, yandex, facebook, tiktok, diginetica, sentry, matomo и др.) обрываются до отправки — тесты быстрее и стабильнее.

## Отчёты и артефакты

- `test-results/allure/` — сырые результаты Allure (`--alluredir`).
- `test-results/report.html` — самодостаточный HTML-отчёт (`pytest-html`).
- При падении теста сохраняются `test-results/<test>_failure.png` (full page) и `test-results/<test>_trace.zip` (Playwright trace) и прикрепляются к Allure-отчёту.

## CI

Workflow [`.github/workflows/tests.yml`](.github/workflows/tests.yml) запускается при `push` и `pull_request` в `main`/`develop`, а также вручную (`workflow_dispatch`).

1. раннер `ubuntu-24.04` (Playwright 1.60 не поддерживает Ubuntu 26.04, который сейчас отдаётся под `ubuntu-latest`), Python 3.12;
2. кэшируются pip-зависимости и браузеры Playwright;
3. ставятся зависимости из `requirements.txt` и Chromium (`playwright install --with-deps chromium`);
4. тесты запускаются в headless-режиме с ретраями `--reruns 2 --reruns-delay 2`;
5. загружаются артефакты: `allure-results`, `html-report`, при падении — скриншоты и трейсы;
6. отдельная джоба генерирует `allure-report` через официальный Allure CLI 2.46.2 (Java 17) и также загружает его артефактом;
7. в PR публикуется/обновляется комментарий со ссылками на отчёты.

Best practices в workflow: все действия запинены на commit SHA, минимальные `permissions`, `concurrency` с отменой устаревших прогонов, `timeout-minutes` на джобы.

Статус последнего прогона отображается бейджем в шапке README.

> Тесты обращаются к реальному сайту, поэтому результат зависит от его доступности и сети.

## Автор

PavelBord — [GitHub](https://github.com/PavelBord)
