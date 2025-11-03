# Makefile for Django Blog Project

.PHONY: help install migrate run test clean superuser

help:
	@echo "Available commands:"
	@echo "  make install      - Install dependencies"
	@echo "  make migrate      - Run database migrations"
	@echo "  make run          - Run development server"
	@echo "  make test         - Run tests"
	@echo "  make superuser    - Create superuser"
	@echo "  make clean        - Remove Python cache files"
	@echo "  make format       - Format code with black"
	@echo "  make lint         - Run flake8 linter"

install:
	pip install -r requirements.txt

migrate:
	python manage.py makemigrations
	python manage.py migrate

run:
	python manage.py runserver

test:
	pytest

superuser:
	python manage.py createsuperuser

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

format:
	black .

lint:
	flake8 .

collectstatic:
	python manage.py collectstatic --noinput

shell:
	python manage.py shell
