from selenium.webdriver.support.wait import WebDriverWait
import allure
import logging
from locators.locators import CheckoutPageLocators
from pages.base_page import Base_Page

# Module-level logger
logger = logging.getLogger(__name__)

class Checkout_Page(Base_Page):
    """
        Page Object Model for the Checkout flow.

        Responsibilities:
        - Initiate checkout
        - Enter user checkout details
        - Read overview page product data
        - Validate order summary
        - Finish checkout & return home
    """
    def __init__(self, driver):
        """
        Initializes Checkout Page locators and WebDriverWait.
        """
        self.driver = driver
        # WebDriverWait to use throughout the class (default 30 sec)
        self.wait = WebDriverWait(self.driver, 30)
        # Call Base Class constructor
        super().__init__(driver)

        # Checkout Step One locators
        self.checkout_button=CheckoutPageLocators.CHECKOUT_BUTTON
        self.first_name_input=CheckoutPageLocators.FIRST_NAME_INPUT
        self.last_name_input=CheckoutPageLocators.LAST_NAME_INPUT
        self.zip_input=CheckoutPageLocators.ZIP_INPUT
        self.continue_button=CheckoutPageLocators.CONTINUE_BUTTON

        # Checkout Overview locators
        self.overview_item = CheckoutPageLocators.OVERVIEW_ITEM
        self.product_name = CheckoutPageLocators.PRODUCT_NAME
        self.product_price = CheckoutPageLocators.PRODUCT_PRICE
        self.item_total = CheckoutPageLocators.ITEM_TOTAL
        self.tax=CheckoutPageLocators.TAX
        self.total = CheckoutPageLocators.TOTAL

        # Final step locators
        self.finish_button=CheckoutPageLocators.FINISH_BUTTON
        self.order_confirmation=CheckoutPageLocators.ORDER_CONFIRMATION
        self.back_to_home=CheckoutPageLocators.BACK_HOME_BUTTON

    # CHECKOUT FLOW ACTIONS

    def click_checkout(self):
        """Clicks the Checkout button from cart page."""
        with allure.step("Click Checkout button"):
            logger.info("Clicking Checkout button")
            self.click(self.checkout_button)

    def enter_first_name(self, value):
        """Enters first name on checkout form."""
        with allure.step(f"Entering first name: {value}"):
            logger.info(f"Entering first name → {value}")
            self.enter_text(self.first_name_input, value)

    def enter_last_name(self, value):
        """Enters last name on checkout form."""
        with allure.step(f"Entering last name: {value}"):
            logger.info(f"Entering last name → {value}")
            self.enter_text(self.last_name_input, value)

    def enter_postal_code(self, value):
        """Enters postal/zip code on checkout form."""
        with allure.step(f"Entering postal code: {value}"):
            logger.info(f"Entering postal code → {value}")
            self.enter_text(self.zip_input, value)

    def click_continue(self):
        """Clicks Continue button to proceed to overview page."""
        with allure.step("Click Continue button"):
            logger.info("Clicking Continue button")
            self.click(self.continue_button)

    # OVERVIEW PAGE DATA
    def get_overview_items(self):
        """
        Reads all product names and prices from the Overview page.

        :return: List of dictionaries [{name, price}, ...]
        """
        with allure.step("Fetching overview page items"):
            logger.info("Reading overview page products")

            items = self.finds(self.overview_item)
            overview_items = []

            for item in items:
                name = item.find_element(*self.product_name).text.strip()
                price_text= item.find_element(*self.product_price).text.strip()
                # Convert $29.99 → 29.99
                price = float(price_text.replace("$", "").strip())

                overview_items.append({
                    "name": name,
                    "price": price
                })
                logger.info(f"Overview Item {name} | Price: {price}")

            logger.info(f"Total overview items found: {len(overview_items)}")
            return overview_items

    # Get Product summary
    def get_summary_products(self):
        """
               Returns summary products shown on checkout overview.

               :return: List of dicts with name & price (string format)
               """
        with allure.step("Fetching summary product details"):
            logger.info("Fetching summary product list")
            items = self.finds(self.product_name)
            prices = self.finds(self.product_price)

            summary = []
            for n, p in zip(items, prices):
                summary.append({
                    "name": n.text.strip(),
                    "price": p.text.strip()
                })
            return summary

    # get order summary
    def get_order_summary(self):
        """
            Returns order total details.
            :return: Dictionary with item_total and total
        """
        with allure.step("Fetching order summary totals"):
            logger.info("Fetching order summary values")

            return {
                "item_total": self.get_text(self.item_total),
                "tax": self.get_text(self.tax),
                "total": self.get_text(self.total)
            }

    # click finish button
    def click_finish(self):
        """Clicks Finish button to complete the order."""
        with allure.step("Click Finish button"):
            logger.info("Clicking Finish button")
            self.click(self.finish_button)

    # Get confirmation message
    def get_confirmation_message(self):
        """
        Returns order confirmation message after successful checkout.
        """
        with allure.step("Fetching order confirmation message"):
            message = self.get_text(self.order_confirmation)
            logger.info(f"Order confirmation message → {message}")
            return message

    # click back home
    def click_back_home(self):
        """Clicks Back Home button after checkout completion."""
        with allure.step("Click Back Home button"):
            logger.info("Clicking Back Home button")
            self.click(self.back_to_home)


