"""
Login Page Object
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
from utilities.logger import log


class LoginPage(BasePage):
    """Page Object for Login Page"""
    
    # Locators
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = ".error-message-container"
    ACCEPTED_USERNAMES = ".accepted_usernames"
    PASSWORD_INFO = ".login_password"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def enter_username(self, username: str):
        """Enter username"""
        log.info(f"Entering username: {username}")
        self.actions.fill_text(self.USERNAME_INPUT, username)
    
    def enter_password(self, password: str):
        """Enter password"""
        log.info(f"Entering password")
        self.actions.fill_text(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        """Click login button"""
        log.info("Clicking login button")
        self.actions.click(self.LOGIN_BUTTON)
        self.wait.wait_for_navigation()
    
    def get_error_message(self) -> str:
        """Get error message"""
        if self.actions.is_element_visible(self.ERROR_MESSAGE):
            error = self.actions.get_text(self.ERROR_MESSAGE)
            log.info(f"Error message: {error}")
            return error
        return ""
    
    def is_login_page_displayed(self) -> bool:
        """Check if login page is displayed"""
        return self.actions.is_element_present(self.LOGIN_BUTTON)
    
    def login(self, username: str, password: str):
        """Perform complete login"""
        log.info(f"Logging in with username: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def clear_username(self):
        """Clear username field"""
        self.actions.fill_text(self.USERNAME_INPUT, "")
    
    def clear_password(self):
        """Clear password field"""
        self.actions.fill_text(self.PASSWORD_INPUT, "")
