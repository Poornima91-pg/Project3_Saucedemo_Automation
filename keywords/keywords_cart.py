import allure
from pages.cart_page import Cart_Page
from pages.inventory_page import Inventory_Page
from pages.login_page import Login_Page
from pages.base_page import Base_Page
import logging
from utility.csvreportlogger import CSVReporter

# Create a logger for this module
logger = logging.getLogger(__name__)

class CartKeywords:
    """
        Keyword Layer for Cart Page operations used in Keyword-Driven Framework.

        This class acts as a bridge between:
        - StepRunner (keyword executor)
        - Page Objects (InventoryPage, CartPage, LoginPage, BasePage)

        Responsibilities:
        -----------------
        - Open Cart page
        - Validate cart items
        - Take screenshots
        - Add Allure steps
        - Log results
        - Write CSV execution results

        Used in Test Scenarios:
            - TC07 Validate Cart Items
            - Checkout flows
        """

    def __init__(self, driver):
        """
        Initialize all Page Objects and BasePage utilities.
        """
        self.cart_page = Cart_Page(driver)
        self.driver = driver
        self.login_page = Login_Page(driver)
        self.inventory_page = Inventory_Page(driver)
        self.base_page=Base_Page(driver)

    # ----------------------------------------------------------------------------------------

    # GO TO CART PAGE
    @allure.step("Open cart page")
    def open_cart_page(self,value=None):
        """Open the CART PAGE"""
        self.cart_page.click_cart_icon()
        logger.info("Opened cart page")

    # ----------------------------------------------------------------------------------------

    # VALIDATE ITEMS IN CART
    @allure.step("Validate items present in cart match selected items")
    def validate_cart_items(self,value=None,**kwargs):
        """
            Validate that the items displayed in the Cart Page match the products
            previously selected from the Inventory Page.
        """
        CSVReporter.start_testcase("TC_07_Validate_Cart_Items")

        try:
            logger.info("Validating cart items against selected products")

            # Get selected items from the inventory page
            selected = self.inventory_page.selected_items
            cart_items = self.cart_page.get_cart_items()

            # Log all cart items
            for item in cart_items:
                logger.info(f"Product: {item['name']} | Price: {item['price']}")

            self.base_page.attach_save_screenshot("TC07_validate_cart_items.png")

            # Count validation
            assert len(cart_items) == len(selected), (
                "Cart items count mismatch!"
            )

            # Compare product names
            selected_names = sorted([i["name"] for i in selected])
            cart_names = sorted([i["name"] for i in cart_items])

            status = "PASS" if selected_names == cart_names else "FAIL"

            # CSV Log for result
            CSVReporter.log(
                testcase="TC07",
                keyword="validate_cart_items",
                item="Cart Item Names Match",
                expected=str(selected_names),
                actual=str(cart_names),
                status=status,
                message="Validating selected vs cart item names"
            )

            # Assert names match
            assert selected_names == cart_names, "Cart items do not match selected items!"

            logger.info("Cart items validated successfully")

        except Exception as e:
            # Screenshot for unexpected exception
            self.base_page.attach_save_screenshot("TC07_validate_cart_items_Failed.png")
            logger.error(f"Unexpected error during cart validation: {str(e)}")
            raise e

