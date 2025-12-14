import allure
from pages.cart_page import Cart_Page
from pages.checkout_page import Checkout_Page
from pages.inventory_page import Inventory_Page
from pages.login_page import Login_Page
from pages.base_page import Base_Page
from testdata import config
import logging
from utility.csvreportlogger import CSVReporter

# Create a logger for this module
logger = logging.getLogger(__name__)

class CheckoutKeywords:
    """
        Keyword Layer for all Checkout Page actions within the Keyword-Driven Framework.

        This class handles checkout-specific steps including
        ------------------------------------------------------------------
        - Filling checkout customer information
        - Validating overview page details
        - Validating order summary and price details
        - Completing checkout
        - Validating order confirmation message
        - Navigating back to home page after order completion
    """
    def __init__(self, driver):
        """
        Initialize all Page Objects and BasePage utilities.
        """
        self.checkout_page=Checkout_Page(driver)
        self.driver = driver
        self.cart_page = Cart_Page(driver)
        self.login_page = Login_Page(driver)
        self.inventory_page = Inventory_Page(driver)
        self.base_page=Base_Page(driver)

    # ----------------------------------------------------------------------------------------

    @allure.step("Checkout Step One - Enter customer info & continue")
    def checkout_step_one(self, value=None):
        """
            Fill out customer information in the checkout form (Step One) and proceed
        """
        try:
            logger.info("Starting checkout step one")
            self.checkout_page.click_checkout()
            self.checkout_page.enter_first_name(config.firstname)
            self.checkout_page.enter_last_name(config.lastname)
            self.checkout_page.enter_postal_code(config.zip)
            self.checkout_page.click_continue()

            logger.info("Checkout step one completed successfully")

        except Exception as e:
            logger.error(f"Checkout step one failed: {str(e)}")
            raise e

    # ----------------------------------------------------------------------------------------

    @allure.step("Validate Overview Page - Compare selected items vs checkout overview")
    def validate_overview_page(self, value=None):
        """
            Validate the overview page by comparing items selected in the inventory
            against items displayed in the checkout overview page.

            Validations Performed:
            ----------------------
            - Validate item count
            - Validate product names
            - Validate product prices
             - Validate order summary data
            - Capture success/failure screenshots
            - Log results in CSV + Logger + Allure
            """
        CSVReporter.start_testcase("TC_08_validate_overview_page")
        try:
            logger.info("Fetching items from overview page")
            overview_items = self.checkout_page.get_overview_items()
            selected_items = self.inventory_page.selected_items

            logger.info("\n VALIDATING OVERVIEW PAGE ITEMS ")

            # log overview items
            logger.info("\nOverview Page Items:")
            for item in overview_items:
                logger.info(f"  ->{item['name']} | {item['price']}")

            # Validate count
            if len(overview_items) != len(selected_items):
                assert False, f"Item count mismatch! Cart={len(selected_items)}, Overview={len(overview_items)}"

            # Compare each selected, overview
            for i in range(len(selected_items)):
                s = selected_items[i]
                o = overview_items[i]

                logger.info(f"\nComparing item {i + 1}:")
                logger.info(f"Selected : {s['name']} | {s['price']}")
                logger.info(f"Overview : {o['name']} | {o['price']}")

                # Validate Name
                name_status = "PASS" if o["name"] == s["name"] else "FAIL"
                name_msg = "" if name_status == "PASS" else f"Name mismatch: {o['name']} != {s['name']}"

                CSVReporter.log(
                    testcase="TC08",
                    keyword="validate_overview_page",
                    item=s["name"],
                    expected=s["name"],
                    actual=o["name"],
                    status=name_status,
                    message=name_msg
                )

                if name_status == "FAIL":
                    assert False, name_msg

                # Validate Price
                try:
                    s_price = float(str(s["price"]).replace("$", "").strip())
                    o_price = float(str(o["price"]).replace("$", "").strip())
                except:
                    s_price = s["price"]
                    o_price = o["price"]

                price_status = "PASS" if s_price == o_price else "FAIL"
                price_msg = "" if price_status == "PASS" else f"Price mismatch: {o['price']} != {s['price']}"

                CSVReporter.log(
                    testcase="TC08",
                    keyword="validate_overview_page",
                    item=s["name"],
                    expected=s["price"],
                    actual=o["price"],
                    status=price_status,
                    message=price_msg
                )

                if price_status == "FAIL":
                    assert False, price_msg

            # Screenshot
            screenshot=self.base_page.attach_save_screenshot("TC08_order_summary.png")

            logger.info(f"Order summary validated and screenshot saved at screenshot location:{screenshot}")

            summary = self.checkout_page.get_order_summary()

            if summary["total"] == "":
                assert False, "Order summary missing!"

            # Log final step success
            CSVReporter.log(
                testcase="TC08",
                keyword="validate_overview_page",
                item="OrderSummary",
                expected="Valid Overview Page",
                actual="Validated",
                status="PASS",
                message="Overview validated successfully"
            )

            logger.info("Overview page validated successfully")
            return summary

        except Exception as e:
            self.base_page.attach_save_screenshot("TC08_overview_page_FAIL.png")
            logger.error(f"Overview validation failed: {str(e)}")
            raise e

    # ----------------------------------------------------------------------------------------
    @allure.step("Finish Checkout")
    def finish_checkout(self, value=None):
        """
        Click the FINISH button to complete the order.
        """
        self.checkout_page.click_finish()
        self.base_page.attach_save_screenshot("TC08_finish_checkout.png")
        logger.info("Checkout finished successfully")

    # ----------------------------------------------------------------------------------------
    @allure.step("Validate Order Confirmation Message")
    def validate_order_confirmation(self, value=None):
        """
           Validate the final order confirmation message displayed after placing an order.
        """
        msg = self.checkout_page.get_confirmation_message()

        assert "THANK YOU" in msg.upper(), \
            f"Order confirmation not displayed! Instead got: {msg}"

        logger.info("Order successfully placed and confirmation validated.")
        CSVReporter.log("TC08", "validate_order_confirmation'", "confirmation_message",
                        "THANK YOU", msg, "PASS", "Order confirmation validated")

    # ----------------------------------------------------------------------------------------

    @allure.step("Navigate back to Home Page")
    def back_home(self, value=None):
        """
        Navigate back to the Home (Products) page after completing order.
        """
        logger.info("Navigating back to home page")
        self.checkout_page.click_back_home()