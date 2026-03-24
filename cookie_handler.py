"""
Cookie handler - parses full cookie string and injects into Playwright context
Expects: Network tab copy from GitHub benefits page request
"""

from logger import ghs_logger
import json


def parse_cookie_string(cookie_str):
    """
    Parse full cookie string from Network tab
    Format: cookie1=value1; cookie2=value2; ...
    Returns dict of cookies
    """
    ghs_logger.info("[1/7] Parsing cookies...")
    
    cookies = {}
    try:
        for item in cookie_str.split(';'):
            item = item.strip()
            if '=' in item:
                key, value = item.split('=', 1)
                cookies[key.strip()] = value.strip()
        
        if not cookies:
            raise ValueError("No valid cookies found in string")
        
        ghs_logger.info(f"[1/7] Successfully parsed {len(cookies)} cookies")
        return cookies
    
    except Exception as e:
        ghs_logger.error(f"[1/7] Cookie parsing failed: {str(e)}")
        raise


def inject_cookies_to_context(context, cookies_dict):
    """
    Inject parsed cookies into Playwright browser context
    This allows reusing real GitHub session
    """
    ghs_logger.info("[1/7] Injecting cookies to browser context...")
    
    try:
        # Convert to Playwright cookie format
        playwright_cookies = []
        for name, value in cookies_dict.items():
            playwright_cookies.append({
                "name": name,
                "value": value,
                "domain": ".github.com",
                "path": "/",
                "httpOnly": True,
                "secure": True,
                "sameSite": "Lax"
            })
        
        context.add_cookies(playwright_cookies)
        ghs_logger.info(f"[1/7] Injected {len(playwright_cookies)} cookies successfully")
        
    except Exception as e:
        ghs_logger.error(f"[1/7] Cookie injection failed: {str(e)}")
        raise


def validate_cookie_format(cookie_str):
    """Validate if string looks like valid cookie format"""
    required_parts = ['_gh_sess', 'user_session', 'logged_in']
    
    # Check if at least some GitHub cookies are present
    has_github_cookies = any(part in cookie_str for part in required_parts)
    
    if not has_github_cookies:
        ghs_logger.warning("[0/7] Warning: Cookie string may be invalid. Expected GitHub session cookies.")
    
    return len(cookie_str) > 100  # Cookies are usually long strings
