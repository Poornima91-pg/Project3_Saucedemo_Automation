
from selenium.webdriver.support.wait import WebDriverWait
import allure
import logging
from locators.locators import LoginPageLocators
from pages.base_page import Base_Page
from testdata import config

# Module level logger
logger = logging.getLogger(__name__)

class Login_Page(Base_Page):
    """
        Page Object Model for the Login Page.

        This class wraps:
        - Opening login page URL
        - Entering username/password
        - Clicking login button
        - Reading login error messages
        """

    def __init__(self,driver):
        """
            Initializes Login Page elements and inherits Base_Page utilities.
        """
        self.driver = driver
        # WebDriverWait to use throughout the class (default 30 sec)
        self.wait = WebDriverWait(self.driver, 30)
        # Call Base Class constructor
        super().__init__(driver)

        # Locators
        self.username_input =LoginPageLocators.USERNAME_INPUT
        self.password_input = LoginPageLocators.PASSWORD_INPUT
        self.login_button = LoginPageLocators.LOGIN_BUTTON
        self.error_message= LoginPageLocators.ERROR_MESSAGE

    # PAGE ACTIONS

    def open_url(self,url):
        """
            Opens the login page URL
        """
        target_url = url or config.base_url

        with allure.step(f"Opening login page → {target_url}"):
            logger.info(f"Navigating to URL: {target_url}")
            self.open(config.base_url)
            self.wait_for_url(config.base_url)

    def enter_username(self, username):
        """
        Enters text into username input.
        """
        with allure.step(f"Entering username: {username}"):
            logger.info(f"Typing username: {username}")
            self.enter_text(self.username_input, username)

    def enter_password(self, password):
        """
            Enters text into password input.
        """
        with allure.step(f"Entering password:{'*' * len(password)}"):
            logger.info("Typing password")
            self.enter_text(self.password_input, password)

    def click_login(self):
        """
        Clicks the login button.
        """
        with allure.step("Clicking Login Button"):
            logger.info("Clicking Login button")
            self.click(self.login_button)

    # VALIDATIONS
    def get_error_message(self):
        """
            Returns the login error message if visible.
            Otherwise returns an empty string.
            """
        with allure.step("Fetching login error message"):
            if self.is_visible(self.error_message):
                logger.info(f"Error message displayed → {self.error_message}")
                return self.get_text(self.error_message)
            logger.info("No error message displayed")
            return ""

