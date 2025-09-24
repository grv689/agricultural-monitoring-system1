# Agricultural Monitoring Pipeline - Makefile

.PHONY: help install test test-unit test-integration test-coverage lint format clean docker-build docker-run docker-test generate-data run-pipeline full-pipeline

# Default target
help:
	@echo "Agricultural Monitoring Pipeline - Available Commands:"
	@echo ""
	@echo "Setup:"
	@echo "  install          Install dependencies"
	@echo "  clean            Clean up generated files"
	@echo ""
	@echo "Testing:"
	@echo "  test             Run all tests"
	@echo "  test-unit        Run unit tests only"
	@echo "  test-integration Run integration tests only"
	@echo "  test-coverage    Run tests with coverage report"
	@echo ""
	@echo "Code Quality:"
	@echo "  lint             Run code linting"
	@echo "  format           Format code"
	@echo ""
	@echo "Data Pipeline:"
	@echo "  generate-data    Generate sample data"
	@echo "  run-pipeline     Run the data pipeline"
	@echo "  full-pipeline    Generate data and run pipeline"
	@echo ""
	@echo "Docker:"
	@echo "  docker-build     Build Docker image"
	@echo "  docker-run       Run Docker container"
	@echo "  docker-test      Run tests in Docker"

# Setup
install:
	pip install -r requirements.txt

clean:
	rm -rf data/raw/*.parquet
	rm -rf data/processed/*
	rm -rf data/reports/*
	rm -rf __pycache__/
	rm -rf src/__pycache__/
	rm -rf tests/__pycache__/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete

# Testing
test:
	python run_tests.py

test-unit:
	pytest tests/test_transformation.py tests/test_validation.py tests/test_data_generator.py -v

test-integration:
	pytest tests/test_pipeline_integration.py -v

test-coverage:
	pytest tests/ --cov=src --cov-report=html --cov-report=term-missing

# Code Quality
lint:
	flake8 src/ tests/ --max-line-length=100
	pylint src/ tests/

format:
	black src/ tests/ main.py
	isort src/ tests/ main.py

# Data Pipeline
generate-data:
	python main.py generate --days 3

run-pipeline:
	python main.py run

full-pipeline:
	python main.py full --days 3

# Docker
docker-build:
	docker build -t agricultural-pipeline .

docker-run:
	docker run -v $(PWD)/data:/app/data agricultural-pipeline

docker-test:
	docker run -v $(PWD):/app agricultural-pipeline python run_tests.py

# Development
dev-setup: install
	mkdir -p data/raw data/processed data/reports
	python main.py generate --days 1

# Quick test for development
quick-test:
	python main.py generate --days 1
	python main.py run --partition-strategy none
