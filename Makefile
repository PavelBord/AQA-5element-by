.PHONY: test test-fast test-smoke test-catalog test-cart install help \
        test-parallel test-headed test-debug test-report test-html \
        install-deps clean lint

help:
	@echo "Доступные команды:"
	@echo ""
	@echo "  Установка и настройка:"
	@echo "    make install       - создать venv и установить зависимости"
	@echo "    make install-deps  - только установить/обновить зависимости"
	@echo "    make clean         - удалить venv, кэши и артефакты"
	@echo ""
	@echo "  Запуск тестов:"
	@echo "    make test          - все тесты (headless, параллельно)"
	@echo "    make test-fast     - все тесты быстро (headless, без slow_mo)"
	@echo "    make test-headed   - все тесты с видимым браузером (для отладки)"
	@echo "    make test-parallel - явный запуск в 4 потока"
	@echo "    make test-debug    - запуск с PWDEBUG=1 (Playwright Inspector)"
	@echo ""
	@echo "  Запуск по меткам:"
	@echo "    make test-smoke    - только smoke тесты"
	@echo "    make test-catalog  - только catalog тесты"
	@echo "    make test-cart     - только cart тесты"
	@echo ""
	@echo "  Отчёты:"
	@echo "    make test-report   - открыть Allure отчёт (требует allure install)"
	@echo "    make test-html     - открыть HTML отчёт"
	@echo ""
	@echo "  Качество кода:"
	@echo "    make lint          - запустить ruff + mypy (если установлены)"

# ─────────────────────────────────────────────────────────────
# Установка
# ─────────────────────────────────────────────────────────────
install:
	python3 -m venv venv
	venv/bin/pip install --upgrade pip
	venv/bin/pip install -r requirements.txt
	venv/bin/playwright install chromium

install-deps:
	venv/bin/pip install --upgrade pip
	venv/bin/pip install -r requirements.txt
	venv/bin/playwright install chromium

clean:
	rm -rf venv .pytest_cache .mypy_cache .ruff_cache __pycache__ */__pycache__ */*/__pycache__
	rm -rf test-results allure-report .allure
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete

# ─────────────────────────────────────────────────────────────
# Запуск тестов (читают настройки из .env / config.py)
# ─────────────────────────────────────────────────────────────
test:
	venv/bin/python -m pytest

test-fast:
	HEADLESS=true SLOW_MO=0 venv/bin/python -m pytest

test-headed:
	HEADLESS=false SLOW_MO=500 venv/bin/python -m pytest

test-parallel:
	venv/bin/python -m pytest -n 4 --dist=load

test-debug:
	HEADLESS=false SLOW_MO=2000 PWDEBUG=1 venv/bin/python -m pytest

# ─────────────────────────────────────────────────────────────
# Запуск по меткам
# ─────────────────────────────────────────────────────────────
test-smoke:
	venv/bin/python -m pytest -m smoke

test-catalog:
	venv/bin/python -m pytest -m catalog

test-cart:
	venv/bin/python -m pytest -m cart

# ─────────────────────────────────────────────────────────────
# Отчёты
# ─────────────────────────────────────────────────────────────
test-report:
	allure serve test-results/allure

test-html:
	@if [ -f test-results/report.html ]; then \
		open test-results/report.html 2>/dev/null || xdg-open test-results/report.html 2>/dev/null || echo "Откройте test-results/report.html в браузере"; \
	else \
		echo "HTML отчёт не найден. Запустите тесты сначала: make test"; \
	fi

# ─────────────────────────────────────────────────────────────
# Линтинг (опционально, если установлены ruff/mypy)
# ─────────────────────────────────────────────────────────────
lint:
	@if [ -x venv/bin/ruff ]; then venv/bin/ruff check .; else echo "ruff не установлен (venv/bin/pip install ruff)"; fi
	@if [ -x venv/bin/mypy ]; then venv/bin/mypy .; else echo "mypy не установлен (venv/bin/pip install mypy)"; fi
