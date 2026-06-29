"""
Logger utility for the framework
"""
import os
from loguru import logger
from config.settings import Config


def setup_logger():
    """Configure loguru logger"""
    
    # Remove default handler
    logger.remove()
    
    # Create logs directory if it doesn't exist
    os.makedirs(os.path.dirname(Config.LOG_FILE), exist_ok=True)
    
    # Add console handler
    logger.add(
        lambda msg: print(msg, end=""),
        format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=Config.LOG_LEVEL
    )
    
    # Add file handler
    logger.add(
        Config.LOG_FILE,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=Config.LOG_LEVEL,
        rotation="500 MB",
        retention="10 days"
    )
    
    return logger


# Initialize logger
log = setup_logger()
