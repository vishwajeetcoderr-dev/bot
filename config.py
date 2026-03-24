"""
Configuration file for GitHub Education Bot
Store sensitive data here
"""

# Telegram Bot Token (get from @BotFather)
TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"

# Optional: Proxy list (for future rotation)
PROXY_LIST = [
    # "http://proxy1:port",
    # "http://proxy2:port",
]

# USA Timezone
TIMEZONE = "America/Los_Angeles"

# Document generation settings
DOCUMENT_WIDTH = 1024
DOCUMENT_HEIGHT = 768
JPG_QUALITY = 95

# Playwright settings
HEADLESS = True  # Set to False for debugging
TIMEOUT = 30000  # 30 seconds
