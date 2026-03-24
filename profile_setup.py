"""
GitHub profile setup - configures profile name and billing address
Adds realism to application
"""

from logger import ghs_logger
from faker import Faker
import asyncio


class ProfileSetup:
    def __init__(self, page):
        self.page = page
        self.fake = Faker('en_US')
    
    async def scrape_github_profile_name(self):
        """
        Scrape actual GitHub username and profile name from logged-in account
        Returns: (username, profile_name)
        """
        ghs_logger.info("[GHS] [2/7] Scraping GitHub profile...")
        
        try:
            # Navigate to profile page
            await self.page.goto('https://github.com/settings/profile', timeout=20000)
            await asyncio.sleep(2)
            
            # Try to get profile name from visible text
            profile_name_selector = "input[name='user[profile_name]']"
            
            if await self.page.query_selector(profile_name_selector):
                profile_name = await self.page.input_value(profile_name_selector)
                ghs_logger.info(f"[GHS] [2/7] Found profile name: {profile_name}")
                return profile_name
            else:
                ghs_logger.warning("[GHS] [2/7] Could not scrape profile name, using GitHub username")
                # Get username from URL or settings
                username = await self.page.evaluate("document.querySelector('[data-test-selector=\"profile-username\"]')?.textContent")
                return username or "Student Developer"
        
        except Exception as e:
            ghs_logger.warning(f"[GHS] [2/7] Profile scraping failed: {str(e)}, using fallback")
            return "Student Developer"
    
    async def set_billing_address(self):
        """
        Set realistic USA billing address for profile
        """
        ghs_logger.info("[GHS] [3/7] Setting billing address...")
        
        try:
            # Navigate to billing settings
            await self.page.goto('https://github.com/settings/billing/summary', timeout=20000)
            await asyncio.sleep(2)
            
            # Generate USA address
            fake = Faker('en_US')
            street_address = fake.street_address()
            city = fake.city()
            state = fake.state()
            zipcode = fake.postcode()
            country = "United States"
            
            ghs_logger.info(f"[GHS] [3/7] Generated USA address: {street_address}, {city}, {state}")
            
            # Try to fill billing address form
            address_selectors = {
                'street': ['input[name="billing_address"]', 'input[placeholder*="Street"]'],
                'city': ['input[name="billing_city"]', 'input[placeholder*="City"]'],
                'state': ['input[name="billing_state"]', 'input[placeholder*="State"]'],
                'zip': ['input[name="billing_zip"]', 'input[placeholder*="ZIP"]'],
            }
            
            # Try to fill each field
            for field_type, selectors in address_selectors.items():
                value = {'street': street_address, 'city': city, 'state': state, 'zip': zipcode}[field_type]
                
                for selector in selectors:
                    try:
                        if await self.page.query_selector(selector):
                            await self.page.fill(selector, value)
                            ghs_logger.info(f"[GHS] [3/7] Filled {field_type}: {value[:30]}...")
                            break
                    except:
                        continue
            
            ghs_logger.info("[GHS] [3/7] Billing address setup complete")
            
        except Exception as e:
            ghs_logger.warning(f"[GHS] [3/7] Billing address setup failed (non-critical): {str(e)}")
    
    async def setup_complete(self):
        """Complete profile setup"""
        profile_name = await self.scrape_github_profile_name()
        await self.set_billing_address()
        
        return profile_name
