.PHONY: test test-fast test-smoke test-catalog test-cart install help

help:
	@echo "Доступные команды:"
	@echo "  make test         - все тесты (браузер видно)"
	@echo "  make test-fast    - все тесты быстро, без окна браузера"
	@echo "  make test-smoke   - только метка smoke"
	@echo "  make test-catalog - только метка catalog"
	@echo "  make test-cart    - только метка cart"
	@echo "  make install      - создать venv и поставить зависимости"

test:
	venv/bin/pytest

test-fast:
	HEADLESS=1 SLOW_MO=0 venv/bin/pytest

test-smoke:
	venv/bin/pytest -m smoke

test-catalog:
	venv/bin/pytest -m catalog

test-cart:
	venv/bin/pytest -m cart

install:
	python3 -m venv venv
	venv/bin/pip install -r requirements.txt
	venv/bin/playwright install chromium
