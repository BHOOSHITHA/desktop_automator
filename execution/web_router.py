from playwright.sync_api import sync_playwright
from core.schemas import ActionEntities
from utils.logger import get_logger
import time

logger = get_logger("WebRouter")

class WebRouter:
    def execute(self, entities: ActionEntities) -> bool:
        action = entities.action
        target_url = entities.target_url
        logger.info(f"Executing Web action: {action} on {target_url}")
        
        try:
            with sync_playwright() as p:
                # Keep UI visible for automation, use MS Edge to avoid default Chromium bot fingerprinting
                browser = p.chromium.launch(
                    headless=False,
                    channel="msedge",
                    args=["--disable-blink-features=AutomationControlled"]
                )
                page = browser.new_page()
                
                if target_url:
                    if not target_url.startswith("http"):
                         target_url = "https://" + target_url
                    page.goto(target_url)
                
                if action == "search":
                    value = entities.value
                    if not target_url:
                         # Default to google if no URL provided for search
                         page.goto("https://www.google.com")
                    if value:
                        try:
                            # Try standard Google search box
                            page.fill("textarea[name='q']", value)
                            page.press("textarea[name='q']", "Enter")
                        except Exception:
                            # Fallback generic search input
                            page.fill("input[type='search'], input[type='text']", value)
                            page.press("input[type='search'], input[type='text']", "Enter")
                        logger.info(f"Searched for: {value}")
                        
                elif action == "navigate":
                    logger.info(f"Navigated to: {target_url}")
                
                elif action == "click":
                     value = entities.value
                     if value:
                         # Very basic element clicking by text
                         page.click(f"text='{value}'")
                         logger.info(f"Clicked on: {value}")
                
                # Keep the browser open for a few seconds to verify visual execution
                time.sleep(5)
                browser.close()
                return True
                
        except Exception as e:
            logger.error(f"Failed to execute Web action: {e}")
            return False
