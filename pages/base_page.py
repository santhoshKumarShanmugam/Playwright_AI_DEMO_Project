"""
Base Page Object for all pages
"""
from playwright.sync_api import Page
from utilities.common_actions import CommonActions
from utilities.wait_helper import WaitHelper
from utilities.logger import log


class BasePage:
    """Base page class with common functionality for all pages"""
    
    def __init__(self, page: Page):
        self.page = page
        self.actions = CommonActions(page)
        self.wait = WaitHelper(page)
    
    def navigate_to(self, url: str):
        """Navigate to URL"""
        try:
            self.page.goto(url)
            log.info(f"Navigated to: {url}")
        except Exception as e:
            log.error(f"Failed to navigate to {url}: {e}")
            raise
    
    def get_page_title(self) -> str:
        """Get page title"""
        try:
            title = self.page.title()
            log.info(f"Page title: {title}")
            return title
        except Exception as e:
            log.error(f"Failed to get page title: {e}")
            raise
    
    def get_page_url(self) -> str:
        """Get current page URL"""
        try:
            url = self.page.url
            log.info(f"Current URL: {url}")
            return url
        except Exception as e:
            log.error(f"Failed to get page URL: {e}")
            raise
    
    def refresh_page(self):
        """Refresh current page"""
        try:
            self.page.reload()
            log.info("Page refreshed")
        except Exception as e:
            log.error(f"Failed to refresh page: {e}")
            raise
    
    def go_back(self):
        """Navigate back"""
        try:
            self.page.go_back()
            log.info("Navigated back")
        except Exception as e:
            log.error(f"Failed to go back: {e}")
            raise
    
    def go_forward(self):
        """Navigate forward"""
        try:
            self.page.go_forward()
            log.info("Navigated forward")
        except Exception as e:
            log.error(f"Failed to go forward: {e}")
            raise
