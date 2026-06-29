"""
Configuration settings for the automation framework
"""
import os
from dotenv import load_dotenv

load_dotenv(override=True)


class Config:
    """Configuration class for all environment variables"""
    
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    BROWSER = os.getenv("BROWSER", "chromium")
    HEADLESS = os.getenv("HEADLESS", "True").lower() == "true"
    TIMEOUT = int(os.getenv("TIMEOUT", 30000))
    SLOW_MOTION = int(os.getenv("SLOW_MOTION", 0))
    
    # Credentials
    USERNAME = os.getenv("APP_USERNAME", "standard_user")
    PASSWORD = os.getenv("APP_PASSWORD", "secret_sauce")
    
    # Log Configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "logs/automation.log")
    
    # Screenshot Configuration
    TAKE_SCREENSHOT_ON_FAILURE = os.getenv("TAKE_SCREENSHOT_ON_FAILURE", "True").lower() == "true"
    SCREENSHOT_PATH = os.getenv("SCREENSHOT_PATH", "reports/screenshots")
    
    # Report Configuration
    REPORT_PATH = os.getenv("REPORT_PATH", "reports/html")
    ALLURE_REPORT_PATH = os.getenv("ALLURE_REPORT_PATH", "reports/allure-results")
    
    # Ensure directories exist
    @staticmethod
    def ensure_directories():
        """Create necessary directories if they don't exist"""
        directories = [
            Config.SCREENSHOT_PATH,
            Config.REPORT_PATH,
            Config.ALLURE_REPORT_PATH,
            "logs"
        ]
        for directory in directories:
            os.makedirs(directory, exist_ok=True)

Config.ensure_directories()
