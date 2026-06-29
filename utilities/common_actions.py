"""
Common actions utility for Playwright
"""
from playwright.sync_api import Page, expect
from utilities.logger import log
from utilities.wait_helper import WaitHelper


class CommonActions:
    """Common actions for Playwright operations"""
    
    def __init__(self, page: Page):
        self.page = page
        self.wait = WaitHelper(page)
    
    def click(self, selector: str):
        """Click on element"""
        try:
            self.wait.wait_for_element(selector)
            self.page.click(selector)
            log.info(f"Clicked on element: {selector}")
        except Exception as e:
            log.error(f"Failed to click on element: {selector}")
            raise
    
    def fill_text(self, selector: str, text: str):
        """Fill text in input field"""
        try:
            self.wait.wait_for_element(selector)
            self.page.fill(selector, text)
            log.info(f"Entered text in {selector}: {text}")
        except Exception as e:
            log.error(f"Failed to fill text in element: {selector}")
            raise
    
    def get_text(self, selector: str) -> str:
        """Get text content from element"""
        try:
            self.wait.wait_for_element(selector)
            text = self.page.text_content(selector)
            log.info(f"Retrieved text from {selector}: {text}")
            return text
        except Exception as e:
            log.error(f"Failed to get text from element: {selector}")
            raise
    
    def get_attribute(self, selector: str, attribute: str) -> str:
        """Get attribute value from element"""
        try:
            self.wait.wait_for_element(selector)
            value = self.page.get_attribute(selector, attribute)
            log.info(f"Retrieved attribute {attribute} from {selector}: {value}")
            return value
        except Exception as e:
            log.error(f"Failed to get attribute: {attribute}")
            raise
    
    def is_element_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        try:
            return self.page.is_visible(selector)
        except Exception as e:
            log.warn(f"Element not visible: {selector}")
            return False
    
    def is_element_present(self, selector: str) -> bool:
        """Check if element is present in DOM"""
        try:
            return self.page.query_selector(selector) is not None
        except Exception as e:
            log.warn(f"Element not present: {selector}")
            return False
    
    def select_dropdown(self, selector: str, value: str):
        """Select dropdown option"""
        try:
            self.wait.wait_for_element(selector)
            self.page.select_option(selector, value)
            log.info(f"Selected value '{value}' from dropdown: {selector}")
        except Exception as e:
            log.error(f"Failed to select dropdown value: {value}")
            raise
    
    def hover(self, selector: str):
        """Hover over element"""
        try:
            self.wait.wait_for_element(selector)
            self.page.hover(selector)
            log.info(f"Hovered on element: {selector}")
        except Exception as e:
            log.error(f"Failed to hover on element: {selector}")
            raise
    
    def get_element_count(self, selector: str) -> int:
        """Get count of elements matching selector"""
        try:
            count = len(self.page.query_selector_all(selector))
            log.info(f"Element count for {selector}: {count}")
            return count
        except Exception as e:
            log.error(f"Failed to get element count: {selector}")
            return 0
    
    def take_screenshot(self, file_name: str):
        """Take screenshot"""
        try:
            from config.settings import Config
            screenshot_path = f"{Config.SCREENSHOT_PATH}/{file_name}.png"
            self.page.screenshot(path=screenshot_path)
            log.info(f"Screenshot captured: {screenshot_path}")
        except Exception as e:
            log.error(f"Failed to capture screenshot: {e}")
    
    def press_key(self, key: str):
        """Press keyboard key"""
        try:
            self.page.keyboard.press(key)
            log.info(f"Pressed key: {key}")
        except Exception as e:
            log.error(f"Failed to press key: {key}")
            raise
    
    def verify_element_text(self, selector: str, expected_text: str):
        """Verify element contains expected text"""
        try:
            actual_text = self.page.text_content(selector)
            assert expected_text in actual_text, f"Expected '{expected_text}' not found in '{actual_text}'"
            log.info(f"Text verification passed for {selector}")
        except AssertionError as e:
            log.error(f"Text verification failed: {e}")
            raise
