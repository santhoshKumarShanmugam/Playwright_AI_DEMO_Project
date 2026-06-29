"""
Checkout Page Object
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
from utilities.logger import log


class CheckoutPage(BasePage):
    """Page Object for Checkout Pages"""
    
    # Cart Page Locators
    CART_BUTTON = ".shopping_cart_link"
    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"
    REMOVE_BTN = "button[id^='remove']"
    
    # Checkout Info Page Locators
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    POSTAL_CODE_INPUT = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    CANCEL_BUTTON = "#cancel"
    ERROR_INFO = "[data-test='error']"
    
    # Checkout Overview Page Locators
    FINISH_BUTTON = "#finish"
    CHECKOUT_SUM_INFO = ".summary_info"
    
    # Checkout Complete Page Locators
    CONFIRMATION_MESSAGE = ".complete-header"
    ORDER_DETAILS = ".complete-text"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    # Cart Page Methods
    def click_cart(self):
        """Click on cart"""
        self.actions.click(self.CART_BUTTON)
        self.wait.wait_for_navigation()
        log.info("Clicked on cart")
    
    def is_cart_page_displayed(self) -> bool:
        """Check if cart page is displayed"""
        return "cart" in self.page.url
    
    def click_checkout(self):
        """Click checkout button"""
        self.actions.click(self.CHECKOUT_BUTTON)
        self.wait.wait_for_navigation()
        log.info("Clicked checkout button")
    
    def click_continue_shopping(self):
        """Click continue shopping button"""
        self.actions.click(self.CONTINUE_SHOPPING_BUTTON)
        log.info("Clicked continue shopping")
    
    # Checkout Info Page Methods
    def is_checkout_info_page_displayed(self) -> bool:
        """Check if checkout info page is displayed"""
        return self.actions.is_element_present(self.FIRST_NAME_INPUT)
    
    def enter_first_name(self, first_name: str):
        """Enter first name"""
        self.actions.fill_text(self.FIRST_NAME_INPUT, first_name)
        log.info(f"Entered first name: {first_name}")
    
    def enter_last_name(self, last_name: str):
        """Enter last name"""
        self.actions.fill_text(self.LAST_NAME_INPUT, last_name)
        log.info(f"Entered last name: {last_name}")
    
    def enter_postal_code(self, postal_code: str):
        """Enter postal code"""
        self.actions.fill_text(self.POSTAL_CODE_INPUT, postal_code)
        log.info(f"Entered postal code: {postal_code}")
    
    def click_continue(self):
        """Click continue button"""
        self.actions.click(self.CONTINUE_BUTTON)
        self.wait.wait_for_navigation()
        log.info("Clicked continue button")
    
    def click_cancel(self):
        """Click cancel button"""
        self.actions.click(self.CANCEL_BUTTON)
        log.info("Clicked cancel button")
    
    def get_error_message(self) -> str:
        """Get error message from checkout"""
        if self.actions.is_element_visible(self.ERROR_INFO):
            error = self.actions.get_text(self.ERROR_INFO)
            log.info(f"Error message: {error}")
            return error
        return ""
    
    def enter_checkout_info(self, first_name: str, last_name: str, postal_code: str):
        """Enter all checkout information"""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
    
    # Checkout Overview Page Methods
    def is_checkout_overview_page_displayed(self) -> bool:
        """Check if checkout overview page is displayed"""
        return self.actions.is_element_present(self.FINISH_BUTTON)
    
    def click_finish(self):
        """Click finish button"""
        self.actions.click(self.FINISH_BUTTON)
        self.wait.wait_for_navigation()
        log.info("Clicked finish button")
    
    # Checkout Complete Page Methods
    def is_checkout_complete_page_displayed(self) -> bool:
        """Check if checkout complete page is displayed"""
        return self.actions.is_element_present(self.CONFIRMATION_MESSAGE)
    
    def get_confirmation_message(self) -> str:
        """Get order confirmation message"""
        message = self.actions.get_text(self.CONFIRMATION_MESSAGE)
        log.info(f"Confirmation message: {message}")
        return message
    
    def get_order_details(self) -> str:
        """Get order details"""
        details = self.actions.get_text(self.ORDER_DETAILS)
        log.info(f"Order details: {details}")
        return details
