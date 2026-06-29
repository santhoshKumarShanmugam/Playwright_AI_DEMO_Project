"""
Checkout Step Definitions
"""
from pytest_bdd import when, then, parsers
from pages.checkout_page import CheckoutPage
from utilities.logger import log


@when("User clicks on the cart")
def user_clicks_on_cart(page):
    """Click on cart"""
    checkout_page = CheckoutPage(page)
    checkout_page.click_cart()


@then("User should be redirected to cart page")
def user_redirected_to_cart_page(page):
    """Verify user is on cart page"""
    checkout_page = CheckoutPage(page)
    assert checkout_page.is_cart_page_displayed(), "User should be on cart page"
    log.info("User is on cart page")


@when("User clicks on the checkout button")
def user_clicks_checkout_button(page):
    """Click checkout button"""
    checkout_page = CheckoutPage(page)
    checkout_page.click_checkout()


@then("User should be redirected to checkout information page")
def user_redirected_to_checkout_info_page(page):
    """Verify user is on checkout info page"""
    checkout_page = CheckoutPage(page)
    assert checkout_page.is_checkout_info_page_displayed(), "User should be on checkout info page"
    log.info("User is on checkout info page")


@when(parsers.parse('User enters first name "{first_name}"'))
def user_enters_first_name(page, first_name):
    """Enter first name"""
    checkout_page = CheckoutPage(page)
    checkout_page.enter_first_name(first_name)


@when(parsers.parse('User enters last name "{last_name}"'))
def user_enters_last_name(page, last_name):
    """Enter last name"""
    checkout_page = CheckoutPage(page)
    checkout_page.enter_last_name(last_name)


@when(parsers.parse('User enters postal code "{postal_code}"'))
def user_enters_postal_code(page, postal_code):
    """Enter postal code"""
    checkout_page = CheckoutPage(page)
    checkout_page.enter_postal_code(postal_code)


@when("User enters checkout information")
def user_enters_checkout_information(page, datatable):
    """Enter checkout information from data table"""
    checkout_page = CheckoutPage(page)
    data = datatable.rows_as_dicts[0]
    checkout_page.enter_checkout_info(
        data.get('firstName'),
        data.get('lastName'),
        data.get('postalCode')
    )


@when("User clicks on the continue button")
def user_clicks_continue_button(page):
    """Click continue button"""
    checkout_page = CheckoutPage(page)
    checkout_page.click_continue()


@then("User should be redirected to checkout overview page")
def user_redirected_to_checkout_overview_page(page):
    """Verify user is on checkout overview page"""
    checkout_page = CheckoutPage(page)
    assert checkout_page.is_checkout_overview_page_displayed(), "User should be on checkout overview page"
    log.info("User is on checkout overview page")


@when("User clicks on the finish button")
def user_clicks_finish_button(page):
    """Click finish button"""
    checkout_page = CheckoutPage(page)
    checkout_page.click_finish()


@then("User should see order confirmation")
def user_sees_order_confirmation(page):
    """Verify order confirmation"""
    checkout_page = CheckoutPage(page)
    assert checkout_page.is_checkout_complete_page_displayed(), "User should see order confirmation"
    message = checkout_page.get_confirmation_message()
    assert "Thank you" in message or "complete" in message.lower(), "Confirmation message should contain thank you"
    log.info("Order confirmation verified")


@then('User should see error message "{error_message}"')
def user_sees_checkout_error_message(page, error_message):
    """Verify error message on checkout page"""
    checkout_page = CheckoutPage(page)
    actual_error = checkout_page.get_error_message()
    assert error_message in actual_error, f"Expected error '{error_message}' not found. Got: '{actual_error}'"
    log.info(f"Error message verified: {error_message}")
