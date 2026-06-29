# Comprehensive Setup and Usage Guide

## Playwright BDD Python Automation Framework

A complete automation testing framework using Playwright, Pytest-BDD, and Page Object Model (POM) design pattern.

### Features
- ✅ Behavior Driven Development (BDD) with Gherkin syntax
- ✅ Page Object Model (POM) design pattern
- ✅ Playwright browser automation
- ✅ Pytest testing framework
- ✅ Parallel test execution
- ✅ HTML and Allure reports
- ✅ Screenshot on failure
- ✅ Comprehensive logging
- ✅ Docker support
- ✅ CI/CD ready (GitHub Actions)
- ✅ Cross-platform (Windows, Mac, Linux)

### Project Structure

```
PlaywrightBDD-Python/
├── features/                      # BDD Feature files
│   ├── login.feature
│   ├── products.feature
│   └── checkout.feature
├── pages/                         # Page Object Model classes
│   ├── base_page.py              # Base class for all pages
│   ├── login_page.py
│   ├── products_page.py
│   └── checkout_page.py
├── steps/                         # Step definitions
│   ├── login_steps.py
│   ├── product_steps.py
│   └── checkout_steps.py
├── utilities/                     # Helper utilities
│   ├── common_actions.py         # Common page actions
│   ├── wait_helper.py            # Wait mechanisms
│   └── logger.py                 # Logging configuration
├── config/                        # Configuration
│   └── settings.py               # Environment and config settings
├── conftest.py                    # Pytest fixtures and hooks
├── pytest.ini                     # Pytest configuration
├── requirements.txt               # Python dependencies
├── .env                          # Environment variables
├── Dockerfile                     # Docker configuration
├── docker-compose.yml            # Docker Compose configuration
├── run_tests.py                  # Test execution script
├── .github/
│   └── workflows/
│       └── automation.yml        # CI/CD pipeline
├── reports/                       # Test reports (generated)
├── logs/                         # Log files (generated)
└── README.md                     # Documentation
```

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Visual Studio Code (optional)
- Docker (optional, for containerized execution)

### Installation

#### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd PlaywrightBDD-Python
```

#### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
playwright install
```

#### Step 4: Configure Environment Variables
```bash
# Copy and update .env file
cp .env .env.local
# Edit .env.local with your settings
```

### Configuration

Update `.env` file with your settings:

```env
BASE_URL=https://www.saucedemo.com/
BROWSER=chromium              # chromium, firefox, webkit
HEADLESS=True               # True or False
TIMEOUT=30000                # Timeout in milliseconds
SLOW_MOTION=0                # Add delay between actions

# Credentials
USERNAME=standard_user
PASSWORD=secret_sauce

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/automation.log

# Screenshots
TAKE_SCREENSHOT_ON_FAILURE=True
SCREENSHOT_PATH=reports/screenshots

# Reports
REPORT_PATH=reports/html
ALLURE_REPORT_PATH=reports/allure-results
```

### Running Tests

#### Run All Tests
```bash
pytest features/ -v
```

#### Run Specific Feature
```bash
pytest features/login.feature -v
```

#### Run by Tag/Marker
```bash
pytest features/ -m smoke        # Smoke tests
pytest features/ -m regression   # Regression tests
pytest features/ -m login        # Login tests
```

#### Run in Parallel (4 workers)
```bash
pytest features/ -v -n 4
```

#### Run with Reports
```bash
# HTML Report
pytest features/ -v --html=reports/report.html --self-contained-html

# Allure Report
pytest features/ -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

#### Using Test Runner Script
```bash
python run_tests.py              # Run all tests
python run_tests.py smoke        # Run smoke tests
python run_tests.py regression   # Run regression tests
python run_tests.py parallel 4   # Run in parallel with 4 workers
```

### Docker Execution

#### Build Docker Image
```bash
docker build -t playwright-bdd-python .
```

#### Run Tests in Container
```bash
docker run -v $(pwd)/reports:/app/reports playwright-bdd-python
```

#### Using Docker Compose
```bash
docker-compose up
```

Access Allure reports at: `http://localhost:4040`

### CI/CD Pipeline

GitHub Actions workflow automatically runs on:
- Push to `main` or `develop` branches
- Pull requests
- Daily schedule (2 AM UTC)

The pipeline:
- Runs tests on multiple OS (Ubuntu, Windows, macOS)
- Tests on multiple Python versions (3.9, 3.10, 3.11)
- Generates HTML and Allure reports
- Uploads reports as artifacts
- Publishes reports to GitHub Pages

### Writing New Tests

#### 1. Create Feature File (BDD)
```gherkin
@smoke @login
Feature: New Login Scenario

  Scenario: New test
    Given User navigates to the Saucedemo login page
    When User enters username "standard_user"
    Then User should see products displayed
```

#### 2. Create Page Object
```python
# pages/new_page.py
from pages.base_page import BasePage

class NewPage(BasePage):
    ELEMENT_LOCATOR = "selector"
    
    def interact_with_element(self):
        self.actions.click(self.ELEMENT_LOCATOR)
```

#### 3. Implement Step Definition
```python
# steps/new_steps.py
from pytest_bdd import given, when, then

@when("User does something")
def user_does_something(page):
    # Implementation
    pass
```

### Logging

Logs are automatically created in `logs/automation.log`:

```
2024-01-15 10:30:45 | INFO     | Browser initialized
2024-01-15 10:30:50 | INFO     | Test started
2024-01-15 10:31:05 | ERROR    | Element not found
```

### Best Practices

1. **Use Page Object Model**: All page interactions through POM
2. **Meaningful Test Names**: Use descriptive BDD scenarios
3. **Explicit Waits**: Use WaitHelper for better reliability
4. **Screenshot on Failure**: Enabled by default
5. **Separate Test Data**: Use .env or data files
6. **Clear Logging**: Enable detailed logging for debugging
7. **Run Locally First**: Verify tests locally before pushing
8. **Use Markers**: Tag tests with appropriate markers

### Troubleshooting

#### Tests Not Running
```bash
# Check if Playwright browsers are installed
playwright install

# Verify Python environment
python --version
python -m pip list
```

#### Playwright Issues
```bash
# Reinstall Playwright
pip uninstall playwright
pip install playwright
playwright install
```

#### Port Already in Use
```bash
# Change port in docker-compose.yml
# Or kill process using port
lsof -ti:4040 | xargs kill -9  # Mac/Linux
netstat -ano | findstr :4040   # Windows
```

### Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-BDD Documentation](https://pytest-bdd.readthedocs.io/)
- [Gherkin Syntax](https://cucumber.io/docs/gherkin/)

### Support

For issues, questions, or contributions, please refer to project documentation or create an issue in the repository.

### License

This project is licensed under the MIT License.
