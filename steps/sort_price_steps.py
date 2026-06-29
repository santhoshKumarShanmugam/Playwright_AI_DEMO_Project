"""
Sort Price Step Definitions
Steps for verifying sort dropdown and price sorting functionality
"""
from pytest_bdd import given, when, then, parsers
from pages.products_page import ProductsPage
from utilities.logger import log


@then("The sort dropdown should be visible and accessible")
def sort_dropdown_visible(page):
    """Verify sort dropdown is visible on products page"""
    products_page = ProductsPage(page)
    assert products_page.is_sort_dropdown_visible(), "Sort dropdown should be visible"
    log.info("Sort dropdown is visible and accessible")


@then(parsers.parse('The sort dropdown should contain option "{label}" with value "{value}"'))
def sort_dropdown_contains_option(page, label, value):
    """Verify sort dropdown contains specific option"""
    products_page = ProductsPage(page)
    options = products_page.get_sort_dropdown_options()
    option_values = [opt["value"] for opt in options]
    option_labels = [opt["label"] for opt in options]
    assert value in option_values, f"Option value '{value}' not found. Available: {option_values}"
    assert label in option_labels, f"Option label '{label}' not found. Available: {option_labels}"
    log.info(f"Sort dropdown contains option '{label}' with value '{value}'")


@then("The sort dropdown should be enabled and clickable")
def sort_dropdown_enabled(page):
    """Verify sort dropdown is enabled"""
    products_page = ProductsPage(page)
    assert products_page.is_sort_dropdown_enabled(), "Sort dropdown should be enabled"
    log.info("Sort dropdown is enabled and clickable")


@then("The first product should have the lowest price")
def first_product_lowest_price(page):
    """Verify first product has the lowest price"""
    products_page = ProductsPage(page)
    prices = products_page.get_product_prices()
    assert len(prices) > 0, "No products found"
    assert prices[0] == min(prices), f"First price {prices[0]} is not the lowest. Min: {min(prices)}"
    log.info(f"First product has the lowest price: ${prices[0]}")


@then("The last product should have the highest price")
def last_product_highest_price(page):
    """Verify last product has the highest price"""
    products_page = ProductsPage(page)
    prices = products_page.get_product_prices()
    assert len(prices) > 0, "No products found"
    assert prices[-1] == max(prices), f"Last price {prices[-1]} is not the highest. Max: {max(prices)}"
    log.info(f"Last product has the highest price: ${prices[-1]}")


@when("User notes the total product count")
def user_notes_product_count(page, request):
    """Store current product count for later comparison"""
    products_page = ProductsPage(page)
    count = products_page.get_products_count()
    request.node.product_count_before = count
    log.info(f"Noted product count before sort: {count}")


@then("The total product count should remain the same")
def product_count_unchanged(page, request):
    """Verify product count hasn't changed after sorting"""
    products_page = ProductsPage(page)
    count_after = products_page.get_products_count()
    count_before = request.node.product_count_before
    assert count_after == count_before, f"Product count changed from {count_before} to {count_after}"
    log.info(f"Product count unchanged: {count_after}")


@then("Each product price should be less than or equal to the next product price")
def pairwise_price_check(page):
    """Verify each price <= next price (pairwise)"""
    products_page = ProductsPage(page)
    prices = products_page.get_product_prices()
    assert len(prices) > 1, "Need at least 2 products for pairwise check"
    for i in range(len(prices) - 1):
        assert prices[i] <= prices[i + 1], (
            f"Price at position {i} (${prices[i]}) > price at position {i+1} (${prices[i+1]})"
        )
    log.info("All prices are in ascending pairwise order")


@then("All prices should be extracted as numeric values without currency symbols")
def prices_are_numeric(page):
    """Verify prices are numeric (no currency symbols in extracted values)"""
    products_page = ProductsPage(page)
    raw_prices = products_page.get_raw_product_prices()
    for raw in raw_prices:
        assert "$" in raw, f"Expected currency symbol in raw price: {raw}"
    numeric_prices = products_page.get_product_prices()
    for price in numeric_prices:
        assert isinstance(price, float), f"Price {price} is not a float"
    log.info(f"All {len(numeric_prices)} prices extracted as numeric values")
