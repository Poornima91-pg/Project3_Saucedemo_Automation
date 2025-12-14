
from selenium.webdriver.support.wait import WebDriverWait
import allure
import logging
from locators.locators import CartPageLocators
from pages.base_page import Base_Page

# Module-level logger
logger = logging.getLogger(__name__)

class Cart_Page(Base_Page):
    """
        Page Object Model for the Cart Page.

        This class handles:
        - Clicking cart icon
        - Reading product names & prices from cart
        - Returning cart product details in structured format
        """
    def __init__(self, driver):
        """
        Initializes Cart Page elements and WebDriverWait.
        """
        self.driver = driver
        # WebDriverWait to use throughout the class (default 30 sec)
        self.wait = WebDriverWait(self.driver, 30)
        # Call Base Class constructor
        super().__init__(driver)
        self.cart_item = CartPageLocators.CART_ITEM
        self.cart_name = CartPageLocators.CART_NAME
        self.cart_price = CartPageLocators.CART_PRICE
        self.cart_locator=CartPageLocators.CART_LOCATOR


    # GET ALL ITEMS FROM CART
    def get_cart_items(self):
        """
        Fetches all product names and prices from the cart page.
        :return: List of dictionaries with keys: name, price
        """
        with allure.step("Fetching all items from cart"):
            logger.info("Reading cart items")
            items = self.finds(self.cart_item)
            cart_products = []

            for item in items:
                name = item.find_element(*self.cart_name).text
                price = item.find_element(*self.cart_price).text.replace("$", "").strip()
                cart_products.append({
                    "name": name,
                    "price": float(price)
                })
                logger.info(f"Cart Item: {name} | Price: {price}")

            logger.info(f"Total cart items found: {len(cart_products)}")
            return cart_products

    # CLICK CART
    def click_cart_icon(self, value=None):
        """
        Clicks the cart icon to open the cart page.
        """
        with allure.step("Clicking cart icon"):
            logger.info("Clicking cart icon to open cart page")
            self.click(self.cart_locator)
