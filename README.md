# Playwright BDD Python Automation Framework

## Project Structure

```
PlaywrightBDD-Python/
├── features/                 # Gherkin feature files
│   ├── login.feature
│   ├── products.feature
│   └── checkout.feature
├── pages/                    # Page Object Model
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── products_page.py
│   └── checkout_page.py
├── steps/                    # Step definitions
│   ├── __init__.py
│   ├── login_steps.py
│   ├── product_steps.py
│   └── checkout_steps.py
├── utilities/                # Utility functions
│   ├── __init__.py
│   ├── config_reader.py
│   ├── common_actions.py
│   ├── wait_helper.py
│   └── logger.py
├── config/                   # Configuration files
│   ├── __init__.py
│   └── settings.py
├── reports/                  # Test reports
├── logs/                     # Log files
├── .github/
│   └── workflows/           # CI/CD Pipeline
│       └── automation.yml
├── conftest.py              # Pytest fixtures and hooks
├── pytest.ini               # Pytest configuration
├── requirements.txt         # Dependencies
├── .env                     # Environment variables
└── README.md                # Project documentation
```

## Installation

```bash
pip install -r requirements.txt
playwright install
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific feature file
pytest features/login.feature

# Run with specific marker
pytest -m smoke

# Run with parallel execution
pytest -n 4

# Generate HTML report
pytest --html=reports/report.html

# Generate Allure report
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## CI/CD Pipeline

Tests run automatically on:
- Push to main branch
- Pull requests

Reports are generated and available as artifacts.
