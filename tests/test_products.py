"""
Test scenarios for Products feature
"""
from pytest_bdd import scenario
from steps.login_steps import *  # Import login steps
from steps.product_steps import *  # Import all step definitions


@scenario("../features/products.feature", "User should be able to view all products")
def test_view_all_products():
    """Test viewing products"""
    pass


@scenario("../features/products.feature", "User should be able to sort products by name")
def test_sort_products_by_name():
    """Test sorting products"""
    pass


@scenario("../features/products.feature", "User should be able to add product to cart")
def test_add_product_to_cart():
    """Test adding single product to cart"""
    pass


@scenario("../features/products.feature", "User should be able to add multiple products to cart")
def test_add_multiple_products_to_cart():
    """Test adding multiple products to cart"""
    pass


@scenario("../features/products.feature", "User should be able to remove product from inventory")
def test_remove_product_from_cart():
    """Test removing product from cart"""
    pass


# Link new scenario for price low to high
@scenario("../features/products.feature", "User should be able to sort products by price low to high")
def test_sort_products_by_price_low_to_high():
    """Test sorting products by price low to high"""
    pass
