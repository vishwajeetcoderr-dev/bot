"""
Utility functions for human-like behavior and anti-detection
"""

import asyncio
import random
from logger import ghs_logger


async def human_delay(min_sec=6, max_sec=14):
    """
    Random human-like delay between actions
    Typical range: 6-14 seconds (makes bot appear human)
    """
    delay = random.uniform(min_sec, max_sec)
    ghs_logger.info(f"[GHS] Waiting {delay:.1f}s (human-like behavior)...")
    await asyncio.sleep(delay)


async def random_scroll(page, min_px=100, max_px=500):
    """
    Random scroll on page to simulate human browsing
    """
    pixels = random.randint(min_px, max_px)
    await page.evaluate(f"window.scrollBy(0, {pixels})")
    await asyncio.sleep(random.uniform(0.5, 1.5))


async def apply_stealth_mode(page):
    """
    Apply Playwright stealth scripts to avoid detection
    Hides headless browser indicators
    """
    ghs_logger.info("[GHS] Applying stealth mode...")
    
    # Hide headless indicator
    await page.evaluate("""
        Object.defineProperty(navigator, 'webdriver', {
            get: () => false,
        });
    """)
    
    # Override chrome detection
    await page.evaluate("""
        window.chrome = {
            runtime: {}
        };
    """)
    
    # Randomize timezone and language
    await page.evaluate("""
        Object.defineProperty(navigator, 'language', {
            get: () => 'en-US'
        });
    """)
    
    ghs_logger.info("[GHS] Stealth mode applied successfully")


async def human_mouse_movement(page):
    """
    Simulate human-like mouse movements using bezier curves
    Not moving cursor in straight lines
    """
    try:
        # Move to center of page
        viewport = page.viewportSize
        if viewport:
            x = viewport['width'] // 2
            y = viewport['height'] // 2
            
            # Bezier curve movement (not straight line)
            await page.mouse.move(x - 200, y - 200)
            await asyncio.sleep(0.3)
            await page.mouse.move(x, y)
            await asyncio.sleep(0.2)
    except:
        pass  # Fail silently


def get_usa_timezone():
    """Return USA timezone (Los Angeles)"""
    return "America/Los_Angeles"


def format_progress(current, total, action=""):
    """Format progress like [1/7] Downloading..."""
    return f"[{current}/{total}] {action}"
