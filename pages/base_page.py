from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure
import logging

# Set up logger for this test module
logger = logging.getLogger(__name__)


class Base_Page:
    """
    Base Page class that provides common Selenium utilities
    used across all Page Objects.

    Includes:
    - Safe click with waits
    - Text entry
    - Visibility & presence checks
    - URL handling
    - Get element attributes
    - Screenshot attachments to Allure
    - Logging + Allure steps for all key actions
        """

    def __init__(self, driver):
        """
            Initialize driver and WebDriverWait.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    # CLICK ACTION
    def click(self, locator):
        """
        Clicks on an element once it becomes clickable.
        """
        with allure.step(f"Clicking element"):
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            logger.info("Click successful")

    # TEXT ENTRY
    def enter_text(self, locator, text):
        """
        Clears and enters text into an input field.
        """
        with allure.step(f"Entering text"):
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            logger.info("Text entry successful")

    # OPEN URL
    def open(self, url):
        """
            Opens the given URL."""
        with allure.step(f"Opening URL → {url}"):
            logger.info(f"Navigating to URL: {url}")
            self.driver.get(url)

    # TEXT FETCH
    def get_text(self, locator):
        """
                Returns text content of element."""
        with allure.step(f"Getting text from element"):
            return self.wait.until(EC.visibility_of_element_located(locator)).text

    # VISIBILITY CHECK
    def is_visible(self, locator):
        """
                Checks if an element is visible on the page."""
        try:
            element=self.wait.until(EC.visibility_of_element_located(locator))
            return element
        except:
            return None

    # GET CURRENT TITLE
    def get_page_title(self):
        """Returns current page title."""
        logger.info("Fetching page title")
        return self.driver.title

    # WAIT FOR SPECIFIC URL
    def wait_for_url(self, expected_url):
        """
        Waits until the URL matches the expected URL.
        """
        with allure.step(f"Waiting for URL -->{expected_url}"):
            logger.info(f"Waiting for URL to be: {expected_url}")
            try:
                self.wait.until(EC.url_to_be(expected_url))
            except TimeoutException:
                raise AssertionError(f"Timed out waiting for URL {expected_url}")

    # GET CURRENT URL
    def get_current_url(self):
        """Returns the current page URL."""
        logger.info("Fetching current URL")
        return self.driver.current_url

    # GET ATTRIBUTE
    def get_attribute(self, locator, attr_name):
        """
        Returns the given attribute from an element.
        """
        element = self.is_visible(locator)
        return element.get_attribute(attr_name) if element is not None else None

    # ELEMENT PRESENCE CHECK
    def is_present(self,locator):
        """
        Checks if an element is present in DOM.
        """
        logger.info(f"Checking presence of element: {locator}")
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            return None

    # FIND SINGLE ELEMENT
    def find(self, locator):
        """
            Shorthand for driver.find_element()"""
        return self.driver.find_element(locator)

    # FIND MULTIPLE ELEMENTS
    def finds(self, locator):
        """Same logic as find(), but returns multiple elements"""
        by, value = locator
        return self.driver.find_elements(by, value)


    # ALLURE SCREENSHOT ATTACHMENT
    def attach_save_screenshot(self, name='screenshot'):
        """
        Takes screenshot and attaches it to Allure Report and saves copy in screenshots folder
        """
        logger.info(f"Capturing screenshot → {name}")
        try:
            file_path = f"screenshots/{name}.png"
            self.driver.save_screenshot(file_path)
            png = self.driver.get_screenshot_as_png()
            allure.attach(png, name=name, attachment_type=allure.attachment_type.PNG)
        except:
            logger.error(f"Screenshot capture failed:")
            pass





