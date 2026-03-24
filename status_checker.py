"""
Status checker - checks real-time GitHub Education application status
Possible statuses: Pending Review, Awaiting Benefits, Benefits Active
"""

from logger import ghs_logger
import asyncio


class StatusChecker:
    def __init__(self, page):
        self.page = page
        self.status_url = "https://education.github.com/students/benefits"
    
    async def check_status(self):
        """
        Check current application status
        Returns: (status, full_message)
        Possible statuses:
        - "Pending Review"
        - "Awaiting Benefits"
        - "Benefits Active"
        - "Application Received"
        """
        ghs_logger.info("[GHS] [7/7] Checking application status...")
        
        try:
            # Navigate to benefits page
            await self.page.goto(self.status_url, timeout=20000)
            await asyncio.sleep(2)
            
            # Try to find status message
            status_indicators = [
                # Possible status text locations
                {"selector": "[class*='status']", "desc": "Status element"},
                {"selector": "h2:has-text('Pending')", "desc": "Pending Review"},
                {"selector": "h2:has-text('Awaiting')", "desc": "Awaiting Benefits"},
                {"selector": "h2:has-text('Active')", "desc": "Benefits Active"},
                {"selector": "[role='alert']", "desc": "Alert message"},
                {"selector": ".flash", "desc": "Flash message"},
            ]
            
            # Try each selector
            for indicator in status_indicators:
                try:
                    element = await self.page.query_selector(indicator['selector'])
                    if element:
                        text = await element.text_content()
                        if text:
                            ghs_logger.info(f"[GHS] [7/7] Status found: {text.strip()[:100]}")
                            return {
                                'status': self._parse_status(text),
                                'message': text.strip(),
                                'timestamp': self._get_timestamp()
                            }
                except:
                    continue
            
            # Fallback: Check for specific text in page
            page_text = await self.page.text_content()
            
            if "Awaiting Benefits" in page_text or "awaiting" in page_text.lower():
                status = "Awaiting Benefits"
            elif "Active" in page_text and "benefits" in page_text.lower():
                status = "Benefits Active"
            elif "Pending" in page_text or "review" in page_text.lower():
                status = "Pending Review"
            elif "received" in page_text.lower():
                status = "Application Received"
            else:
                status = "Status Unknown"
            
            ghs_logger.info(f"[GHS] [7/7] Current status: {status}")
            
            return {
                'status': status,
                'message': status,
                'timestamp': self._get_timestamp()
            }
        
        except Exception as e:
            ghs_logger.error(f"[GHS] [7/7] Status check failed: {str(e)}")
            return {
                'status': 'Error',
                'message': str(e),
                'timestamp': self._get_timestamp()
            }
    
    async def poll_status(self, interval=30, max_attempts=10):
        """
        Poll status repeatedly until it changes or max attempts reached
        Useful for waiting for GitHub's decision
        """
        ghs_logger.info(f"[GHS] Polling status every {interval}s (max {max_attempts} attempts)...")
        
        for attempt in range(max_attempts):
            status_result = await self.check_status()
            
            if status_result['status'] != "Pending Review" and status_result['status'] != "Application Received":
                ghs_logger.info(f"[GHS] Status changed! Result: {status_result['status']}")
                return status_result
            
            if attempt < max_attempts - 1:
                await asyncio.sleep(interval)
        
        ghs_logger.info("[GHS] Max polling attempts reached")
        return status_result
    
    def _parse_status(self, text):
        """Parse status from text"""
        text_lower = text.lower()
        
        if "awaiting" in text_lower:
            return "Awaiting Benefits"
        elif "benefits" in text_lower and "active" in text_lower:
            return "Benefits Active"
        elif "pending" in text_lower or "review" in text_lower:
            return "Pending Review"
        elif "received" in text_lower:
            return "Application Received"
        else:
            return "Unknown"
    
    def _get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
