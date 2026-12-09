# UI-автотесты интернет-магазина 5element.by

![Python](https://img.shields.io/badge/Python-3.9-blue)
![pytest](https://img.shields.io/badge/pytest-8.4.2-green)
![Playwright](https://img.shields.io/badge/Playwright-1.60.0-orange)
![Tests](https://img.shields.io/badge/tests-10%20passed-brightgreen)
[![UI tests](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml/badge.svg)](https://github.com/PavelBord/AQA-5element-by/actions/workflows/tests.yml)

Автотесты браузерного интерфейса сайта [5element.by](https://5element.by) на Python + pytest + Playwright. Архитектура построена по **Page Object Model**.

## Что покрыто

| Группа | Сценарии |
|---|---|
| `smoke` | заголовок главной страницы, кнопка «Каталог», элементы шапки, cookie-баннер |
| `catalog` | открытие меню каталога, переход в категорию, карточки и цены товаров |
| `cart` | добавление товара в корзину, счётчик, пустая корзина |

## Стек

- **Python 3.9**
- **pytest 8.4.2** — запуск тестов и метки
- **Playwright 1.60.0** — управление браузером Chromium
- **Page Object Model** — локаторы и действия вынесены в классы страниц

## Структура проекта

```text
AQA-5element.by/
├── config.py              # BASE_URL, HEADLESS, SLOW_MO
├── conftest.py            # фикстуры: browser, page, home_page, catalog_page, cart_page
├── pytest.ini             # testpaths, addopts, метки
├── Makefile               # короткие команды запуска
├── requirements.txt       # версии зависимостей
├── pages/
│   ├── base_page.py       # общее для всех страниц: open, title, url, cart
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
make install
make test-fast
```

`make install` создаст виртуальное окружение, установит зависимости из `requirements.txt` и скачает браузер Chromium.

## Запуск тестов

| Команда | Описание |
|---|---|
| `make test` | все тесты, браузер видно |
| `make test-fast` | все тесты, без окна браузера (быстро) |
| `make test-smoke` | только метка `smoke` |
| `make test-catalog` | только метка `catalog` |
| `make test-cart` | только метка `cart` |
| `make help` | список команд |

Можно запускать и через pytest напрямую:

```bash
source venv/bin/activate
pytest -m smoke
pytest -m "smoke or catalog"
pytest --collect-only -m cart
```

Настройки `pytest.ini` уже включают `-v` и `testpaths = tests`, поэтому достаточно просто `pytest`.

## Настройки

Все меняемые параметры лежат в `config.py`:

```python
BASE_URL = "https://5element.by"
HEADLESS = os.getenv("HEADLESS", "0") == "1"
SLOW_MO = int(os.getenv("SLOW_MO", "500"))
```

По умолчанию браузер виден и действия замедлены на 0.5 с — удобно наблюдать за тестом в процессе обучения. Для быстрого скрытого прогона:

```bash
HEADLESS=1 SLOW_MO=0 pytest
```

## Page Object Model

Каждая страница описана классом: локаторы хранятся в `@property`, действия — в методах. Тест оперирует понятными действиями, а не деталями вёрстки:

```python
@pytest.mark.cart
def test_add_product_to_cart(catalog_page):
    catalog_page.open()
    expected_name = catalog_page.product_name()

    catalog_page.add_first_product_to_cart()

    assert catalog_page.cart_counter.inner_text() == "1"

    cart = catalog_page.open_cart()
    assert cart.product_name() == expected_name
    assert cart.order_button.is_visible()
```

Если изменится вёрстка, правка делается в одном классе страницы, а не в десятках тестов.

## Явные ожидания

Сайт активно использует JavaScript и внешние сервисы, поэтому элементы появляются с задержкой. Вместо фиксированных `sleep` в Page Object'ах есть методы ожидания: `wait_for_products()`, `wait_for_cookie_banner()`, `wait_for_cart_counter()`. Это убирает состояние гонки и делает тесты стабильными.

## Полезное при отладке

- `make test` — наблюдать за действиями в окне браузера;
- `SLOW_MO=2000 pytest` — замедлить действия;
- `home_page.page.pause()` — остановить тест и открыть Playwright Inspector (требует `headless=False`);
- `home_page.screenshot("artifacts/bug.png")` — сохранить скриншот.

## CI

При каждом `push` и `pull_request` в ветку `main` [GitHub Actions](https://github.com/PavelBord/AQA-5element-by/actions) запускает все тесты в headless-режиме. Workflow описан в `.github/workflows/tests.yml`:

1. используется раннер `ubuntu-22.04` (на `ubuntu-latest` образ Python 3.9 отсутствует);
2. устанавливается Python 3.9;
3. ставятся зависимости из `requirements.txt`;
4. устанавливается Chromium вместе с системными библиотеками (`playwright install --with-deps chromium`);
5. выполняется `python -m pytest` с `HEADLESS=1 SLOW_MO=0`.

Статус последнего прогона отображается бейджем в шапке README.

> Тесты обращаются к реальному сайту, поэтому результат зависит от его доступности и сети.

## Автор

PavelBord — [GitHub](https://github.com/PavelBord)
