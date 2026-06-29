"""
Products/Inventory Page Object
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
from utilities.logger import log


class ProductsPage(BasePage):
    """Page Object for Products/Inventory Page"""
    
    # Locators
    PRODUCTS_CONTAINER = ".inventory_list"
    PRODUCT_ITEM = ".inventory_item"
    PRODUCT_NAME = ".inventory_item_name"
    PRODUCT_PRICE = ".inventory_item_price"
    PRODUCT_DESC = ".inventory_item_desc"
    ADD_TO_CART_BUTTON = "button[id^='add-to-cart']"
    REMOVE_BUTTON = "button[id^='remove']"
    CART_BADGE = ".shopping_cart_badge"
    SORT_DROPDOWN = "select.product_sort_container"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def is_products_page_displayed(self) -> bool:
        """Check if products page is displayed"""
        return self.actions.is_element_present(self.PRODUCTS_CONTAINER)
    
    def get_products_count(self) -> int:
        """Get count of products displayed"""
        count = self.actions.get_element_count(self.PRODUCT_ITEM)
        log.info(f"Products displayed: {count}")
        return count
    
    def get_product_names(self) -> list:
        """Get all product names"""
        try:
            products = self.page.query_selector_all(f"{self.PRODUCT_ITEM} {self.PRODUCT_NAME}")
            names = [p.text_content() for p in products]
            log.info(f"Product names: {names}")
            return names
        except Exception as e:
            log.error(f"Failed to get product names: {e}")
            return []

    def get_product_prices(self) -> list:
        """Get all product prices as floats"""
        try:
            products = self.page.query_selector_all(f"{self.PRODUCT_ITEM} {self.PRODUCT_PRICE}")
            prices = []
            for p in products:
                text = p.text_content()
                if text:
                    price = float(text.replace("$", "").strip())
                    prices.append(price)
            log.info(f"Product prices: {prices}")
            return prices
        except Exception as e:
            log.error(f"Failed to get product prices: {e}")
            return []
    
    def add_product_to_cart(self, product_name: str):
        """Add specific product to cart"""
        try:
            # Find the product and add to cart
            products = self.page.query_selector_all(self.PRODUCT_ITEM)
            for product in products:
                if product_name in product.text_content():
                    button = product.query_selector(self.ADD_TO_CART_BUTTON)
                    if button:
                        button.click()
                        log.info(f"Added '{product_name}' to cart")
                        return
            log.error(f"Product not found: {product_name}")
        except Exception as e:
            log.error(f"Failed to add product to cart: {e}")
            raise
    
    def remove_product_from_cart(self, product_name: str):
        """Remove specific product from cart"""
        try:
            products = self.page.query_selector_all(self.PRODUCT_ITEM)
            for product in products:
                if product_name in product.text_content():
                    button = product.query_selector(self.REMOVE_BUTTON)
                    if button:
                        button.click()
                        log.info(f"Removed '{product_name}' from cart")
                        return
            log.error(f"Product not found: {product_name}")
        except Exception as e:
            log.error(f"Failed to remove product from cart: {e}")
            raise
    
    def get_cart_count(self) -> int:
        """Get cart item count"""
        try:
            if self.actions.is_element_visible(self.CART_BADGE):
                count = int(self.actions.get_text(self.CART_BADGE))
                log.info(f"Cart count: {count}")
                return count
            return 0
        except Exception as e:
            log.error(f"Failed to get cart count: {e}")
            return 0
    
    def sort_products(self, sort_option: str):
        """Sort products by option"""
        try:
            self.actions.select_dropdown(self.SORT_DROPDOWN, sort_option)
            log.info(f"Sorted products by: {sort_option}")
        except Exception as e:
            log.error(f"Failed to sort products: {e}")
            raise

    def is_sort_dropdown_visible(self) -> bool:
        """Check if sort dropdown is visible"""
        return self.actions.is_element_visible(self.SORT_DROPDOWN)

    def is_sort_dropdown_enabled(self) -> bool:
        """Check if sort dropdown is enabled"""
        try:
            element = self.page.query_selector(self.SORT_DROPDOWN)
            return element is not None and element.is_enabled()
        except Exception as e:
            log.error(f"Failed to check sort dropdown enabled state: {e}")
            return False

    def get_sort_dropdown_options(self) -> list:
        """Get all sort dropdown options with label and value"""
        try:
            options = self.page.query_selector_all(f"{self.SORT_DROPDOWN} option")
            result = []
            for opt in options:
                result.append({
                    "label": opt.text_content().strip(),
                    "value": opt.get_attribute("value")
                })
            log.info(f"Sort dropdown options: {result}")
            return result
        except Exception as e:
            log.error(f"Failed to get sort dropdown options: {e}")
            return []

    def get_raw_product_prices(self) -> list:
        """Get all product prices as raw text strings (with $ symbol)"""
        try:
            elements = self.page.query_selector_all(f"{self.PRODUCT_ITEM} {self.PRODUCT_PRICE}")
            raw = [el.text_content().strip() for el in elements if el.text_content()]
            log.info(f"Raw product prices: {raw}")
            return raw
        except Exception as e:
            log.error(f"Failed to get raw product prices: {e}")
            return []

    def open_menu(self):
        """Open sidebar menu"""
        self.actions.click(self.MENU_BUTTON)
        log.info("Menu opened")
    
    def logout(self):
        """Logout from application"""
        self.open_menu()
        self.actions.click(self.LOGOUT_LINK)
        log.info("Logged out")
