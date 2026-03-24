"""
Playwright automation flow - core automation logic
Handles: navigation, form fill, document upload, submission, screenshot, status check
"""

from logger import ghs_logger
from cookie_handler import parse_cookie_string, inject_cookies_to_context, validate_cookie_format
from document_generator import DocumentGenerator
from profile_setup import ProfileSetup
from status_checker import StatusChecker
from utils import human_delay, apply_stealth_mode, human_mouse_movement
import asyncio
import os
from datetime import datetime


class PlaywrightFlow:
    def __init__(self, cookies_str, school_name, profile_name="Student Developer"):
        self.cookies_str = cookies_str
        self.school_name = school_name
        self.profile_name = profile_name
        self.page = None
        self.context = None
        self.browser = None
        self.screenshot_path = None
    
    async def start_browser(self, browser_obj):
        """Initialize browser context with cookies"""
        ghs_logger.info("[GHS] [0/7] Initializing session...")
        
        self.browser = browser_obj
        
        try:
            # Validate cookies
            if not validate_cookie_format(self.cookies_str):
                ghs_logger.warning("[GHS] [0/7] Cookie validation warning - may not be valid")
            
            # Create context
            ghs_logger.info("[GHS] [0/7] Creating browser context...")
            self.context = await self.browser.new_context(
                locale='en-US',
                timezone_id='America/Los_Angeles',
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            )
            
            # Parse and inject cookies
            cookies_dict = parse_cookie_string(self.cookies_str)
            inject_cookies_to_context(self.context, cookies_dict)
            
            # Create page
            self.page = await self.context.new_page()
            
            # Apply stealth
            await apply_stealth_mode(self.page)
            
            ghs_logger.info("[GHS] [0/7] Session initialized successfully")
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [0/7] Initialization failed: {str(e)}")
            raise
    
    async def navigate_to_benefits(self):
        """Navigate to GitHub Education Benefits page"""
        ghs_logger.info("[GHS] [1/7] Navigating to Education Benefits...")
        
        try:
            benefits_url = "https://education.github.com/students/benefits"
            await self.page.goto(benefits_url, timeout=30000, wait_until='networkidle')
            await human_delay(3, 5)
            
            ghs_logger.info("[GHS] [1/7] Successfully navigated to benefits page")
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [1/7] Navigation failed: {str(e)}")
            raise
    
    async def click_start_application(self):
        """Click 'Start an application' button"""
        ghs_logger.info("[GHS] [2/7] Clicking 'Start an application'...")
        
        try:
            # Wait for button to be visible
            button_selectors = [
                "button:has-text('Start an application')",
                "a:has-text('Start an application')",
                "[class*='apply']:has-text('Start')",
                "button[class*='primary']",
            ]
            
            clicked = False
            for selector in button_selectors:
                try:
                    element = await self.page.query_selector(selector)
                    if element:
                        await element.click()
                        await human_delay(2, 4)
                        clicked = True
                        ghs_logger.info("[GHS] [2/7] Application button clicked")
                        break
                except:
                    continue
            
            if not clicked:
                ghs_logger.warning("[GHS] [2/7] Could not find start button, attempting alternative method")
                await self.page.evaluate("document.querySelector('button').click()")
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [2/7] Button click failed: {str(e)}")
            raise
    
    async def fill_application_form(self):
        """Fill education benefits application form"""
        ghs_logger.info("[GHS] [3/7] Filling application form...")
        
        try:
            # Wait for form to load
            await asyncio.sleep(3)
            
            # Fill school name
            school_selectors = [
                "input[placeholder*='school']",
                "input[placeholder*='School']",
                "input[placeholder*='institution']",
                "input[type='text']",
            ]
            
            for selector in school_selectors:
                try:
                    if await self.page.query_selector(selector):
                        await self.page.fill(selector, self.school_name)
                        await human_delay(1, 2)
                        ghs_logger.info(f"[GHS] [3/7] Filled school: {self.school_name}")
                        break
                except:
                    continue
            
            # Try to find and set graduation year (future year)
            year_selectors = [
                "input[name*='graduation']",
                "select[name*='year']",
                "input[placeholder*='20']",
            ]
            
            for selector in year_selectors:
                try:
                    if await self.page.query_selector(selector):
                        await self.page.fill(selector, "2025")
                        ghs_logger.info("[GHS] [3/7] Set graduation year: 2025")
                        break
                except:
                    continue
            
            ghs_logger.info("[GHS] [3/7] Form filling complete")
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [3/7] Form filling failed: {str(e)}")
            raise
    
    async def upload_documents(self, doc_paths):
        """Upload student documents (JPG files)"""
        ghs_logger.info("[GHS] [4/7] Uploading documents...")
        
        try:
            # Find file input elements
            file_inputs = await self.page.query_selector_all("input[type='file']")
            ghs_logger.info(f"[GHS] [4/7] Found {len(file_inputs)} file upload fields")
            
            for i, file_input in enumerate(file_inputs[:3]):  # Max 3 documents
                if i < len(doc_paths):
                    doc_path = doc_paths[i]
                    ghs_logger.info(f"[GHS] [4/7] Uploading {os.path.basename(doc_path)}...")
                    
                    # Set file path
                    await file_input.set_input_files(doc_path)
                    await human_delay(1, 3)
                    ghs_logger.info(f"[GHS] [4/7] Document {i+1}/3 uploaded")
            
            ghs_logger.info("[GHS] [4/7] Document upload complete")
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [4/7] Document upload failed: {str(e)}")
            raise
    
    async def submit_application(self):
        """Submit the application"""
        ghs_logger.info("[GHS] [5/7] Submitting application...")
        
        try:
            # Find and click submit button
            submit_selectors = [
                "button:has-text('Submit')",
                "button[type='submit']",
                "button[class*='submit']",
                "button[class*='primary']",
            ]
            
            for selector in submit_selectors:
                try:
                    element = await self.page.query_selector(selector)
                    if element:
                        await element.click()
                        await human_delay(2, 4)
                        ghs_logger.info("[GHS] [5/7] Application submitted successfully!")
                        return True
                except:
                    continue
            
            ghs_logger.warning("[GHS] [5/7] Could not find submit button")
            return False
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [5/7] Submission failed: {str(e)}")
            return False
    
    async def take_screenshot(self):
        """Take screenshot of current page"""
        ghs_logger.info("[GHS] [6/7] Taking screenshot...")
        
        try:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.screenshot_path = f"screenshots/application_{timestamp}.png"
            
            await self.page.screenshot(path=self.screenshot_path)
            ghs_logger.info(f"[GHS] [6/7] Screenshot saved: {self.screenshot_path}")
            
            return self.screenshot_path
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [6/7] Screenshot failed: {str(e)}")
            return None
    
    async def check_final_status(self):
        """Check final application status"""
        ghs_logger.info("[GHS] [7/7] Waiting for GitHub decision...")
        
        try:
            status_checker = StatusChecker(self.page)
            result = await status_checker.check_status()
            
            ghs_logger.info(f"[GHS] [7/7] Final Status: {result['status']}")
            return result
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [7/7] Status check failed: {str(e)}")
            return {'status': 'Error', 'message': str(e)}
    
    async def run_full_flow(self, browser):
        """Execute complete automation flow"""
        try:
            # Initialize
            await self.start_browser(browser)
            
            # Navigate and apply
            await self.navigate_to_benefits()
            await self.click_start_application()
            
            # Fill form and upload documents
            await self.fill_application_form()
            
            # Generate documents
            ghs_logger.info("[GHS] Generating documents...")
            doc_gen = DocumentGenerator(self.profile_name, self.school_name)
            docs = doc_gen.generate_all_documents()
            doc_paths = [docs['student_id'], docs['transcript'], docs['enrollment_letter']]
            
            # Upload and submit
            await self.upload_documents(doc_paths)
            submitted = await self.submit_application()
            
            # Screenshot and status
            await self.take_screenshot()
            status = await self.check_final_status()
            
            ghs_logger.info("[GHS] [7/7] Automation complete!")
            
            return {
                'success': submitted,
                'screenshot': self.screenshot_path,
                'status': status,
                'school': self.school_name,
                'profile_name': self.profile_name
            }
        
        finally:
            if self.context:
                await self.context.close()
