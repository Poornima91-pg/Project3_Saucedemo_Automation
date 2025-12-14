

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import InventoryPageLocators
from pages.base_page import Base_Page
import logging
import random
import allure

# Set up logger for this test module
logger = logging.getLogger(__name__)

class Inventory_Page(Base_Page):
    """
        Page Object Model for Inventory (Products) Page.

        Responsibilities:
        - Product listing & validation
        - Random product selection
        - Add to cart operations
        - Sorting validation support
        - Cart badge handling
        - Reset app state & logout
    """

    def __init__(self,driver):
        """
        Initialize Inventory Page elements and WebDriverWait.
        """
        self.driver = driver
        # WebDriverWait to use throughout the class (default 30 sec)
        self.wait = WebDriverWait(self.driver, 30)
        # Call Base Class constructor
        super().__init__(driver)

        # runtime storage
        self.selected_items = []

        # Page locators
        self.product_title = InventoryPageLocators.PRODUCT_TITLE
        self.problem_image =InventoryPageLocators.PROBLEM_IMAGE
        self.inventory_list = InventoryPageLocators.INVENTORY_LIST

        # Header / Menu
        self.burger_menu = InventoryPageLocators.BURGER_MENU
        self.logout_button = InventoryPageLocators.LOGOUT_BUTTON

        # Product related locators
        self.backpack_image = InventoryPageLocators.BACKPACK_IMAGE
        self.product_price = InventoryPageLocators.PRODUCT_PRICE
        self.product_card = InventoryPageLocators.PRODUCT_CARD
        self.product_name = InventoryPageLocators.PRODUCT_NAME
        self.add_to_cart = InventoryPageLocators.ADD_TO_CART

        # Cart
        self.cart_locator = InventoryPageLocators.CART_LOCATOR
        self.cart_badge = InventoryPageLocators.CART_BADGE

        # Sorting
        self.sort_dropdown = InventoryPageLocators.SORT_DROPDOWN

        # Reset
        self.reset_app_state = InventoryPageLocators.RESET_APP_STATE

    # BASIC PAGE VALIDATIONS

    # Page Title
    def get_page_title(self):
        """Returns inventory page title."""
        with allure.step("Get Inventory page title"):
            title = self.get_text(self.product_title)
            logger.info(f"Inventory page title → {title}")
            return title

    # Inventory list visibility
    def inventory_list_visible(self):
        """Checks if inventory list is visible."""
        with allure.step("Verify inventory list visibility"):
            return self.is_visible(self.inventory_list)

    # check login successful
    def is_login_successful(self):
        """Validates successful login by checking inventory title."""
        return self.is_visible(self.product_title)

    # ----------------------------------------------------------------------------------------
    # CART ICON
    # cart icon visibility
    def is_cart_icon_visible(self):
        """
            Verifies cart icon visibility and usability."""
        with allure.step("Verify cart icon visibility"):
            try:
                element = self.is_visible(self.cart_locator)
                visible = element.is_displayed() and element.is_enabled()
                logger.info(f"Cart icon visible → {visible}")
                return visible
            except Exception as e:
                logger.error(f"Cart icon check failed: {e}")
                return False

    # click cart
    def click_cart_icon(self):
        """Clicks cart icon."""
        with allure.step("Click Cart icon"):
            logger.info("Clicking Cart icon")
            self.click(self.cart_locator)

    # ----------------------------------------------------------------------------------------
    # PRODUCT HANDLING
    # get all products from inventory
    def get_all_products(self):
        """
            Fetches all products displayed on inventory page.

            :return: List of dicts with element, name, price
            """
        with allure.step("Fetch all products from inventory"):
            products = self.finds(self.product_card)
            all_products = []

            for p in products:
                name = p.find_element(*self.product_name).text
                price_text = p.find_element(*self.product_price).text
                price = float(price_text.replace("$", "").strip())

                all_products.append({
                    "element": p,
                    "name": name,
                    "price": price
                })
                logger.info(f"Product {name} | {price}")
            return all_products

    #  Pick random products
    def get_random_products(self, count=4):
        """
        Randomly selects given number of products.

        :param count: Number of products to select
        """
        with allure.step(f"Randomly select {count} products"):
            all_products = self.get_all_products()
            selected = random.sample(all_products, count)
            logger.info(f"Randomly selected {len(selected)} products")
            return selected


    # ADD TO CART BY PRODUCT NAME
    def add_to_cart_by_name(self, product_name):
        """
            Adds a product to cart by matching product name.
        """
        with allure.step(f"Add product to cart → {product_name}"):
            products = self.finds(self.product_card)

            for p in products:
                name = p.find_element(*self.product_name).text
                if name == product_name:
                    p.find_element(*self.add_to_cart).click()
                    logger.info(f"product added to cart {name}")
                    return True
            logger.warning(f"Product not found → {product_name}")
            return False

    # ----------------------------------------------------------------------------------------
    # CART COUNT
    def get_cart_count(self):
        """
        Returns number displayed on cart badge.
        """
        try:
            badge = self.is_visible(self.cart_badge)
            count = int(badge.text.strip())
            logger.info(f"Cart count → {count}")
            return count
        except:
            logger.info("Cart badge not visible → count = 0")
            return 0

    # ----------------------------------------------------------------------------------------
    # SORTING
    def select_sort_option(self, visible_text):
        """
        Selects sorting option from dropdown.
        Example values:
        - az
        - za
        - lohi
        - hilo
        """
        with allure.step(f"Select sorting option → {visible_text}"):
            logger.info(f"Selecting sort option → {visible_text}")
            dropdown = Select(self.driver.find_element(*self.sort_dropdown))
            dropdown.select_by_value(visible_text)

    def get_product_names(self):
        """Returns list of product names."""
        items = self.finds(self.product_name)
        return [i.text.strip() for i in items]

    def get_product_prices(self):
        """Returns list of product prices as float."""
        items = self.finds(self.product_price)
        return [float(i.text.replace("$", "").strip()) for i in items]

    # ----------------------------------------------------------------------------------------
    # Reset & Logout

    def click_reset_app(self):
        """Clicks Reset App State option."""
        with allure.step("Reset application state"):
            logger.info("Resetting app state")
            self.click(self.reset_app_state)

    def get_all_add_to_cart_buttons(self):
        """
        Returns all 'Add to cart' buttons.
        Used for reset validation.
        """
        return self.finds(self.add_to_cart)

    def click_menu_button(self):
        """Opens burger menu."""
        with allure.step("Open burger menu"):
            self.click(self.burger_menu)

    def click_logout(self):
        """Clicks logout option."""
        with allure.step("Click Logout"):
            logger.info("Logging out user")
            self.click(self.logout_button)

    def verify_logout_success(self):
        """Verifies logout by checking login URL."""
        assert "login" in self.driver.get_current_url.lower(), "Logout failed!"
        logger.info("Logout verified successfully")

    # ----------------------------------------------------------------------------------------
    def get_problem_image(self):
        """waits till problem image is visible and source url
         :return: Image src attribute (URL)"""
        with allure.step("Validate problem image and fetch image source"):
            logger.info("Waiting for problem image to be visible")
            img = self.is_visible(self.problem_image)
            return img.get_attribute("src")

    def get_price_issue(self):
        """
            Fetches product price text used for price validation issues.
            :return: Price text as string
        """
        with allure.step("Fetch product price for price issue validation"):
            logger.info("Fetching product price from inventory")
            price = self.is_present(self.product_price)
            return price.text

















