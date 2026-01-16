"""
Playwright Browser Manager Module
This module provides browser initialization and management for Playwright automation.
Uses sync API for better compatibility with pytest-bdd step execution.
"""
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.exceptions.user_defined_exceptions import BrowserException
from settings import Settings

logger = LoggerFactory.get_logger()


class PlaywrightBrowser:
    """
    PlaywrightBrowser class manages Playwright browser instances using sync API.
    Supports chromium, firefox, and webkit browsers in both headless and headed modes.
    """

    @classmethod
    def get_page(cls, setting=None):
        """
        Initialize and return Playwright browser, context, and page objects.
        
        Args:
            setting (dict): Configuration dictionary with keys:
                - browser: 'chromium', 'firefox', or 'webkit' (default: 'chromium')
                - environment: 'local' or 'remote' (default: 'local')
                - headless: 'true' or 'false' (default: 'false')
                
        Returns:
            dict: Dictionary containing:
                - playwright: Playwright instance
                - browser: Browser instance
                - context: BrowserContext instance
                - page: Page instance
        """
        if setting is None:
            setting = {"browser": "chromium", "environment": "local", "headless": "false"}
        
        if setting.get("environment", "local") == "local":
            return cls.get_local_browser_instance(setting)
        elif setting.get("environment") == "remote":
            return cls.get_remote_browser_instance(setting)
        else:
            logger.error("Invalid environment passed")
            raise BrowserException("Invalid environment passed")

    @classmethod
    def get_local_browser_instance(cls, setting):
        """
        Create a local Playwright browser instance.
        
        Args:
            setting (dict): Browser configuration settings
            
        Returns:
            dict: Dictionary with playwright, browser, context, and page objects
        """
        logger.info(f"Initializing Playwright browser (sync): {setting.get('browser', 'chromium')}")
        
        playwright = sync_playwright().start()
        browser_type = setting.get("browser", "chromium").lower()
        headless = setting.get("headless", "false") == "true"
        slow_mo = int(setting.get("slow_mo", "0"))
        
        # Launch options
        launch_options = {
            "headless": headless,
            "slow_mo": slow_mo,
        }
        
        # Add additional options for non-headless mode
        if not headless:
            launch_options["args"] = ["--start-maximized"]
            
        try:
            # Select browser type
            if browser_type == "chromium" or browser_type == "chrome":
                browser = playwright.chromium.launch(**launch_options)
            elif browser_type == "firefox":
                browser = playwright.firefox.launch(**launch_options)
            elif browser_type == "webkit":
                browser = playwright.webkit.launch(**launch_options)
            else:
                playwright.stop()
                logger.error(f"Invalid browser type: {browser_type}")
                raise BrowserException(f"Invalid browser type: {browser_type}")
            
            # Create context with viewport settings
            context_options = {}
            if not headless:
                context_options["viewport"] = None  # Use full window size
                context_options["no_viewport"] = True
                
            context = browser.new_context(**context_options)
            page = context.new_page()
            
            logger.info("Playwright browser initialized successfully")
            
            return {
                "playwright": playwright,
                "browser": browser,
                "context": context,
                "page": page
            }
            
        except Exception as e:
            playwright.stop()
            logger.error(f"Error initializing Playwright browser: {e}", exc_info=True)
            raise BrowserException(f"Error initializing Playwright browser: {e}")

    @classmethod
    def get_remote_browser_instance(cls, setting):
        """
        Create a remote Playwright browser instance.
        Note: Remote browser connection requires additional setup.
        
        Args:
            setting (dict): Browser configuration settings
            
        Returns:
            dict: Dictionary with playwright, browser, context, and page objects
        """
        logger.info("Initializing remote Playwright browser")
        
        # Remote connection would require playwright server setup
        # This is a placeholder for future implementation
        playwright = sync_playwright().start()
        
        try:
            # Connect to remote browser (requires playwright server)
            remote_url = getattr(Settings, 'COLLAB_PLAYWRIGHT_REMOTE_URL', 'ws://localhost:3000')
            browser = playwright.chromium.connect(remote_url)
            
            context = browser.new_context()
            page = context.new_page()
            
            logger.info("Remote Playwright browser initialized successfully")
            
            return {
                "playwright": playwright,
                "browser": browser,
                "context": context,
                "page": page
            }
            
        except Exception as e:
            playwright.stop()
            logger.error(f"Error connecting to remote Playwright browser: {e}", exc_info=True)
            raise BrowserException(f"Error connecting to remote Playwright browser: {e}")

    @staticmethod
    def close_browser(browser_context):
        """
        Close browser, context, and playwright instance.
        
        Args:
            browser_context (dict): Dictionary containing browser objects
        """
        try:
            if "page" in browser_context and browser_context["page"]:
                browser_context["page"].close()
                logger.info("Page closed")
            
            if "context" in browser_context and browser_context["context"]:
                browser_context["context"].close()
                logger.info("Browser context closed")
            
            if "browser" in browser_context and browser_context["browser"]:
                browser_context["browser"].close()
                logger.info("Browser closed")
            
            if "playwright" in browser_context and browser_context["playwright"]:
                browser_context["playwright"].stop()
                logger.info("Playwright stopped")
                
        except Exception as e:
            logger.error(f"Error closing browser: {e}", exc_info=True)
