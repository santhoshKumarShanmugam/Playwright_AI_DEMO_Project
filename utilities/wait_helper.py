"""
Wait helper utility for handling waits in Playwright
"""
from playwright.sync_api import Page, expect
from utilities.logger import log
from config.settings import Config


class WaitHelper:
    """Helper class for wait operations"""
    
    def __init__(self, page: Page):
        self.page = page
        self.timeout = Config.TIMEOUT
    
    def wait_for_element(self, selector: str):
        """Wait for element to be visible"""
        try:
            self.page.wait_for_selector(selector, timeout=self.timeout)
            log.info(f"Element found: {selector}")
        except Exception as e:
            log.error(f"Element not found within timeout: {selector}")
            raise
    
    def wait_for_text(self, text: str):
        """Wait for specific text to appear on page"""
        try:
            self.page.wait_for_function(
                f"document.body.innerText.includes('{text}')",
                timeout=self.timeout
            )
            log.info(f"Text found: {text}")
        except Exception as e:
            log.error(f"Text not found within timeout: {text}")
            raise
    
    def wait_for_navigation(self):
        """Wait for navigation to complete"""
        try:
            self.page.wait_for_load_state("networkidle")
            log.info("Navigation completed")
        except Exception as e:
            log.error(f"Navigation timeout: {e}")
            raise
    
    def wait_for_value(self, selector: str, value: str):
        """Wait for element to have specific value"""
        try:
            expect(self.page.locator(selector)).to_have_value(value, timeout=self.timeout)
            log.info(f"Element {selector} has value: {value}")
        except Exception as e:
            log.error(f"Element value not set: {selector}")
            raise
