"""
Custom logger for exact ghs_runner style formatting
Format: YYYY-MM-DD HH:MM:SS,mmm - ghs_runner - INFO - [GHS] [step/total] message
"""

import logging
import sys
from datetime import datetime


class GHSFormatter(logging.Formatter):
    """Custom formatter for GitHub Education Suite style logs"""
    
    def format(self, record):
        # Custom format: 2026-03-24 21:27:38,132 - ghs_runner - INFO - [GHS] message
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S,%f')[:-3]
        logger_name = "ghs_runner"
        level_name = record.levelname
        msg = record.getMessage()
        
        # Ensure [GHS] prefix is in the message
        if not msg.startswith('[GHS]'):
            msg = f"[GHS] {msg}"
        
        return f"{timestamp} - {logger_name} - {level_name} - {msg}"


def setup_logger(name="ghs_runner"):
    """Setup and return configured logger"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Remove existing handlers
    logger.handlers.clear()
    
    # Console handler with custom formatter
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(GHSFormatter())
    
    logger.addHandler(console_handler)
    
    return logger


# Global logger instance
ghs_logger = setup_logger()
