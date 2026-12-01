# make help   -- list the commands
# Local targets need Python 3.11+ (a virtual environment is created in .venv); docker-* targets need only Docker.
# OCR needs Tesseract locally: brew install tesseract tesseract-lang (macOS),
# sudo apt install tesseract-ocr tesseract-ocr-ukr (Ubuntu); without it the OCR test is skipped.
.DEFAULT_GOAL := help
.PHONY: help install test run docker-test docker-run clean

VENV = .venv
PY = $(VENV)/bin/python

help:  ## show this help
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-12s %s\n", $$1, $$2}'

$(VENV)/.installed: requirements-dev.txt
	python3 -m venv $(VENV)
	$(PY) -m pip install -q --upgrade pip
	$(PY) -m pip install -q -r requirements-dev.txt
	touch $@

install: $(VENV)/.installed  ## create .venv and install the dependencies

test: install  ## run the tests locally
	$(PY) -m pytest -v

run: install  ## run the demo locally
	$(PY) -m smart_docs samples/hello.png samples/notes.txt

docker-test:  ## run the tests in Docker (no Python needed)
	docker compose run --rm --build test

docker-run:  ## run the demo in Docker
	docker compose run --rm --build app

clean:  ## remove .venv, caches and containers
	rm -rf $(VENV) .pytest_cache cache.sqlite3
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
	docker compose down -v --remove-orphans
