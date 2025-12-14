from datetime import datetime
from pages.inventory_page import Inventory_Page
from pages.login_page import Login_Page
from pages.base_page import Base_Page
from testdata import config
import time
import logging
import allure

from utility.csvreportlogger import CSVReporter

# Create a logger for this module
logger = logging.getLogger(__name__)

class LoginKeywords:

    def __init__(self, driver):
        """
        Initialize all Page Objects and BasePage utilities.
        """
        self.driver = driver
        self.login_page = Login_Page(driver)
        self.inventory_page = Inventory_Page(driver)
        self.base_page=Base_Page(driver)

    # ---------------------- BASIC LOGIN ACTIONS----------------------------------------

    @allure.step("Open URL: {url}")
    def open_url(self,url):
        """Open the application URL."""
        self.login_page.open_url(url)
        logger.info("Navigated to webpage")

    # ----------------------------------------------------------------------------------------

    @allure.step("Enter Username")
    def enter_username(self, value):
        """Enter username."""
        self.login_page.enter_username(value)
        logger.info(f"Entered username: {value}")

    # ----------------------------------------------------------------------------------------

    @allure.step("Enter Password")
    def enter_password(self, value):
        """Enter password."""
        self.login_page.enter_password(value)
        logger.info("Entered password")

    # ----------------------------------------------------------------------------------------

    @allure.step("Click Login Button")
    def click_login(self,_):
        """Click login."""
        self.login_page.click_login()
        logger.info("Clicked login button")

    # -------------------------------  VALID LOGIN VALIDATION-----------------------------
    @allure.step("Verify Valid Login -> Expected: {expected}")
    def verify_login_valid(self, expected):
        """
        Validate login scenarios for all *valid* user types.

        Supports the following expected values:
            - 'success'         : Standard user / error user validation
            - 'locked_out'      : Locked user error message validation
            - 'problem_image'   : Problem user image validation
            - 'slow_login'      : Performance glitch user validation
            - 'value_mismatch'  : Visual error user (image + price mismatch)
        """
        CSVReporter.start_testcase("TC_01_Validating_standard_user")

        try:
            # STANDARD_USER/ERROR_USER
            if expected == "success":
                self.base_page.wait_for_url(config.product_page_url)
                self.base_page.attach_save_screenshot("TC01_Success_standard/error_user.png")

                # validating page title and URL for success
                assert self.inventory_page.get_page_title() == config.title,"incorrect title"
                logger.info(f"page title validated for success {self.login_page.get_page_title()},got{config.title}")
                assert config.product_page_url == self.base_page.get_current_url(), "Login failed for valid user"
                logger.info("page url validated for success")

                # log report
                CSVReporter.log("TC01", "verify_login_valid", "page_url",
                                config.title, self.inventory_page.get_page_title(), "PASS", "success user validated")
                return

            # LOCKED OUT USER
            elif expected == "locked_out":
                msg = self.login_page.get_error_message()
                self.base_page.attach_save_screenshot("TC01_locked_user.png")

                # validating error message
                assert msg is not None, "Error message not displayed"
                assert config.locked_user_error == msg ,"Error message mismatch"

                logger.info("Locked out user message validated")
                # log report
                CSVReporter.log("TC01", "verify_login_valid", "locked_out_message",
                                config.locked_user_error, msg, "PASS", "Locked out validated")
                return

            # PROBLEM USER
            elif expected == "problem_image":
                src=self.inventory_page.get_problem_image()
                self.base_page.attach_save_screenshot("TC01_problem_user.png")

                # validating problem image
                assert config.incorrect_image == src, f"Expected broken image for problem user, got: {src}"

                logger.info("Problem user image validated")

                CSVReporter.log("TC01", "verify_login_valid", "problem_image",
                                config.incorrect_image, src, "PASS", "Problem image validated")
                return

            # performance glitch user
            elif expected == "slow_login":
                start = time.monotonic()
                self.base_page.wait_for_url(config.product_page_url)
                self.inventory_page.inventory_list_visible()
                end = time.monotonic()

                load_time = end - start
                logger.info(f"Page Load Time:{load_time}")

                self.base_page.attach_save_screenshot("TC01_performance_user.png")

                # Performance glitch user is slow . validating load time
                assert load_time > 0.02, "Performance glitch user should load slower than normal"
                assert config.product_page_url == self.base_page.get_current_url(), "Login failed for valid user"

                CSVReporter.log("TC01", "verify_login_valid", "load_time",
                                ">0.02", load_time, "PASS", "Slow login validated")

                return

            # visual error user
            elif expected == "value_mismatch":
                self.base_page.wait_for_url(config.product_page_url)
                price= self.inventory_page.get_price_issue()
                src = self.inventory_page.get_problem_image()

                # validate incorrect value and image
                self.base_page.attach_save_screenshot("TC01_visual_user.png")
                assert config.incorrect_image == src, f"Expected broken image for problem user, got: {src}"
                assert config.correct_backpack_price != price,"price matched,validation failed"

                logger.info("Value mismatch validated")

                CSVReporter.log("TC01", "verify_login_valid", "value_mismatch",
                                "price!=correct", price, "PASS", "Value mismatch validated")

                return

            else:
                raise ValueError(f"Unknown expected value: {expected}")


        except AssertionError as e:
            self.base_page.attach_save_screenshot(f"TC01_FAIL_valid_user.png")
            logger.info(f"valid login validation failed: {str(e)}")
            raise e

    # ---------------------  INVALID LOGIN VALIDATION ---------------------------------

    @allure.step("Verify Invalid Login -> Expected Error: {expected}")
    def verify_login_invalid(self, expected):
        """
           Validate login failure for invalid users.
        """
        CSVReporter.start_testcase("TC_02_Validating_non_standard_user")
        actual = self.login_page.get_error_message()
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.base_page.attach_save_screenshot(f"TC02_non_standard_user_{timestamp}.png")

            # validating error message
            assert expected == actual, f"Expected error '{expected}' but got '{actual}'"
            logger.info(f"Invalid username validated successfully")

            # log result
            CSVReporter.log("TC02", "verify_login_invalid", "error_message",
                            expected, actual, "PASS", "Invalid login validated")

        except AssertionError as e:
            self.base_page.attach_save_screenshot(f"TC02_FAIL_invalid_user.png")
            logger.info(f"Invalid login validation failed: {str(e)}")
            raise e

