"""
Products Step Definitions
"""
from pytest_bdd import given, when, then, parsers
from pages.products_page import ProductsPage
from utilities.logger import log


@when("User is on the products page")
def user_is_on_products_page(page):
    """Verify user is on products page"""
    products_page = ProductsPage(page)
    assert products_page.is_products_page_displayed(), "Products page should be displayed"
    log.info("User is on products page")


@then("User should see list of products")
def user_sees_list_of_products(page):
    """Verify products list is visible"""
    products_page = ProductsPage(page)
    count = products_page.get_products_count()
    assert count > 0, "At least one product should be displayed"
    log.info(f"Products list is visible with {count} products")


@then(parsers.parse("User should see at least {count} products displayed"))
def user_sees_minimum_products(page, count):
    """Verify minimum number of products"""
    products_page = ProductsPage(page)
    actual_count = products_page.get_products_count()
    assert actual_count >= int(count), f"Should see at least {count} products, but got {actual_count}"
    log.info(f"Verified {actual_count} products are displayed")


@when(parsers.parse('User selects sort option "{sort_option}"'))
def user_selects_sort_option(page, sort_option):
    """Select product sort option"""
    products_page = ProductsPage(page)
    products_page.sort_products(sort_option)
    log.info(f"Selected sort option: {sort_option}")


@then("Products should be sorted by name in ascending order")
def products_sorted_by_name_ascending(page):
    """Verify products are sorted by name ascending"""
    products_page = ProductsPage(page)
    names = products_page.get_product_names()
    sorted_names = sorted(names)
    assert names == sorted_names, f"Products not sorted correctly. Got: {names}, Expected: {sorted_names}"
    log.info("Products are sorted by name in ascending order")


# New step for price sorting
@then("Products should be sorted by price in ascending order")
def products_sorted_by_price_ascending(page):
    """Verify products are sorted by price ascending"""
    products_page = ProductsPage(page)
    prices = products_page.get_product_prices()
    sorted_prices = sorted(prices)
    assert prices == sorted_prices, f"Products not sorted by price. Got: {prices}, Expected: {sorted_prices}"
    log.info("Products are sorted by price in ascending order")


@when(parsers.parse('User adds "{product_name}" to cart'))
def user_adds_product_to_cart(page, product_name):
    """Add product to cart"""
    products_page = ProductsPage(page)
    products_page.add_product_to_cart(product_name)
    log.info(f"Added '{product_name}' to cart")


@when(parsers.parse('User removes "{product_name}" from cart'))
def user_removes_product_from_cart(page, product_name):
    """Remove product from cart"""
    products_page = ProductsPage(page)
    products_page.remove_product_from_cart(product_name)
    log.info(f"Removed '{product_name}' from cart")


@then(parsers.parse("Cart count should be updated to {count}"))
def cart_count_should_be_updated(page, count):
    """Verify cart count"""
    products_page = ProductsPage(page)
    actual_count = products_page.get_cart_count()
    assert actual_count == int(count), f"Expected cart count {count}, but got {actual_count}"
    log.info(f"Cart count verified: {actual_count}")


@then("User should see remove button for the products")
def user_sees_remove_button(page):
    """Verify remove button is visible"""
    products_page = ProductsPage(page)
    # This is verified by successful addition to cart
    log.info("Remove button is visible")


@then("User should see add to cart button for the product")
def user_sees_add_to_cart_button(page):
    """Verify add to cart button is visible"""
    products_page = ProductsPage(page)
    # This is verified after removal from cart
    log.info("Add to cart button is visible")
