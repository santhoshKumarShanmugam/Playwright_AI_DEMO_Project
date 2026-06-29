"""
Pytest configuration and fixtures
"""
import pytest
from playwright.sync_api import sync_playwright
from config.settings import Config
from utilities.logger import log

# Import step definitions to register them with pytest-bdd
from steps import login_steps, product_steps, checkout_steps, sort_price_steps


@pytest.fixture(scope="function")
def playwright_instance():
    """Create Playwright instance"""
    playwright = sync_playwright().start()
    yield playwright
    playwright.stop()


@pytest.fixture(scope="function")
def page(playwright_instance):
    """Create and yield a browser page"""
    log.info(f"Initializing browser: {Config.BROWSER}")
    
    # Get browser type
    if Config.BROWSER == "firefox":
        browser = playwright_instance.firefox.launch(headless=Config.HEADLESS)
    elif Config.BROWSER == "webkit":
        browser = playwright_instance.webkit.launch(headless=Config.HEADLESS)
    else:  # chromium
        browser = playwright_instance.chromium.launch(headless=Config.HEADLESS)
    
    # Create context and page
    context = browser.new_context()
    page = context.new_page()
    
    # Set viewport and timeout
    page.set_viewport_size({"width": 1280, "height": 720})
    page.set_default_timeout(Config.TIMEOUT)
    
    log.info(f"Browser started - {Config.BROWSER} (headless: {Config.HEADLESS})")
    
    yield page
    
    # Cleanup
    context.close()
    browser.close()
    log.info("Browser closed")


@pytest.fixture(scope="function", autouse=True)
def reset_context(page):
    """Reset context before each test"""
    yield
    
    # This runs after each test
    if Config.TAKE_SCREENSHOT_ON_FAILURE:
        pass  # Screenshots are taken in step definitions if needed


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture screenshots on test failure"""
    outcome = yield
    report = outcome.get_result()
    
    if report.failed:
        log.error(f"Test failed: {item.name}")


def pytest_configure(config):
    """Pytest configuration hook"""
    log.info("=" * 80)
    log.info("AUTOMATION TEST EXECUTION STARTED")
    log.info(f"Browser: {Config.BROWSER}")
    log.info(f"Headless: {Config.HEADLESS}")
    log.info(f"Base URL: {Config.BASE_URL}")
    log.info("=" * 80)


def pytest_unconfigure(config):
    """Pytest unconfiguration hook"""
    log.info("=" * 80)
    log.info("AUTOMATION TEST EXECUTION COMPLETED")
    log.info("=" * 80)
