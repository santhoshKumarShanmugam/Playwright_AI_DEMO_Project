"""
Login Step Definitions
"""
from pytest_bdd import given, when, then, scenario, parsers
from pages.login_page import LoginPage
from config.settings import Config
from utilities.logger import log


@given("User navigates to the Saucedemo login page")
def user_navigates_to_login_page(page):
    """Navigate to login page"""
    login_page = LoginPage(page)
    login_page.navigate_to(Config.BASE_URL)
    assert login_page.is_login_page_displayed(), "Login page should be displayed"
    log.info("User navigated to login page")


@when(parsers.parse('User enters username "{username}"'))
def user_enters_username(page, username):
    """Enter username"""
    login_page = LoginPage(page)
    login_page.enter_username(username)


@when(parsers.parse('User enters password "{password}"'))
def user_enters_password(page, password):
    """Enter password"""
    login_page = LoginPage(page)
    login_page.enter_password(password)


@when("User clicks the Login button")
def user_clicks_login_button(page):
    """Click login button"""
    login_page = LoginPage(page)
    login_page.click_login_button()


@then("User should be redirected to the inventory page")
def user_redirected_to_inventory(page):
    """Verify user is on inventory page"""
    assert "inventory" in page.url, "User should be on inventory page"
    log.info("User is on inventory page")


@then("User should see products displayed")
def user_sees_products(page):
    """Verify products are displayed"""
    from pages.products_page import ProductsPage
    products_page = ProductsPage(page)
    assert products_page.is_products_page_displayed(), "Products should be displayed"
    log.info("Products are displayed")


@then(parsers.parse('User should see error message "{error_message}"'))
def user_sees_error_message(page, error_message):
    """Verify error message is displayed"""
    login_page = LoginPage(page)
    actual_error = login_page.get_error_message()
    assert error_message in actual_error, f"Expected error '{error_message}' not found. Got: '{actual_error}'"
    log.info(f"Error message verified: {error_message}")


@when("User logs in with valid credentials")
def user_logs_in_with_valid_credentials(page):
    """Login with valid credentials"""
    login_page = LoginPage(page)
    login_page.login(Config.USERNAME, Config.PASSWORD)
