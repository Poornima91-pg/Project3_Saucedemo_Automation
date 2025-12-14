import pytest
import allure
from keywords.keyword_manager import KeywordManager
from keywords.keyword_step_runner import StepRunner
from testdata import config
from utility.json_csv_reader import read_csv,read_invalid_users,read_valid_users
import logging

# Create a logger for this module
logger = logging.getLogger(__name__)

# Load user test data
json_path=config.json_path
users_valid = read_valid_users(json_path)
users_invalid=read_invalid_users(json_path)

# Only the first valid user used from TC03 - TC10 flow tests
first_user = [users_valid[0]]

@pytest.mark.usefixtures("setup")
class Test_login:
    """
        Test suite for validating login, products, sorting, cart,
        checkout, reset, and logout using a Keyword-Driven Framework.
        Each test loads CSV steps and executes them through KeywordManager.
    """

    # ----------------------------------TC01-----------------------------------------------
    @allure.title("TC01 - Validate Login for Valid Users")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.parametrize("user", users_valid)
    def test_tc01_login_valid_keyword_ddt(self,setup,user):
        """
        TC01 – Validate Login for all valid users using keyword-driven steps.
        """
        with allure.step(f"Initialize WebDriver & Keyword Engine for {user['username']}"):
            driver=setup
            keyword = KeywordManager(driver)
            runner = StepRunner()
            csv_path = config.valid_login_csv_path

        with allure.step("Load test steps from CSV file"):
            steps = read_csv(csv_path)

        logger.info(f" Running Test For User: {user['username']}")

        with allure.step("Execute keyword steps"):
            runner.run_steps(keyword, steps, user)

    # --------------------------------------TC02---------------------------------------------------------
    @allure.title("TC02 - Validate Login for Invalid Users")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.parametrize("user", users_invalid)
    def test_tc02_login_invalid_keyword_ddt(self, setup, user):
        """
            TC02 – Validate login failure scenarios using keyword-driven steps.
        """

        with allure.step(f"Initialize WebDriver & Keyword Engine for invalid user {user['username']}"):
            driver = setup
            keyword = KeywordManager(driver)
            runner = StepRunner()
            csv_path = config.invalid_login_csv_path

        with allure.step("Load test steps from CSV file"):
            steps = read_csv(csv_path)

        logger.info(f" Running Test For User: {user['username']}")

        with allure.step("Execute keyword steps"):
            runner.run_steps(keyword, steps, user)

    # ------------------TC03,TC04,TC05,TC06,TC07,TC08,TC09,TC10---------------------------------------

    @allure.title("TC03–TC10 - Full Products, Cart, Sorting, Reset & Logout Flow")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.parametrize("user", first_user)
    def test_tc03_to_tc10_products_cart_checkout_sorting_reset_logout_keyword_ddt(self, setup, user):
        """
            TC03–TC10 – Full flow test for:
            - cart visibility
            - Product Listing
            - Add/Remove Cart Items
            - cart products
            - Checkout
            - Sorting Options
            - Reset App State
            - Logout
        """
        with allure.step(f"Initialize WebDriver & Keyword Engine for user {user['username']}"):
            driver = setup
            keyword = KeywordManager(driver)
            runner = StepRunner()
            csv_path = config.all_testcase_csv_path

        with allure.step("Load all test flow steps from CSV file"):
            steps = read_csv(csv_path)

        logger.info(f" Running TC03–TC10 Flow Test For User: {user['username']}")

        with allure.step("Execute end-to-end flow using keyword steps"):
            runner.run_steps(keyword, steps, user)

