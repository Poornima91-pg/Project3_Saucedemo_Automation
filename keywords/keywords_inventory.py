import allure
from pages.cart_page import Cart_Page
from pages.inventory_page import Inventory_Page
from pages.login_page import Login_Page
from pages.base_page import Base_Page
from testdata import config
import logging
from utility.csvreportlogger import CSVReporter

# Create a logger for this module
logger = logging.getLogger(__name__)

class InventoryKeywords:

        def __init__(self, driver):
            """
            Initialize all Page Objects and BasePage utilities.
            """
            self.driver = driver
            self.inventory_page = Inventory_Page(driver)
            self.login_page = Login_Page(driver)
            self.base_page=Base_Page(driver)
            self.cart_page =Cart_Page(driver)

        # CLICK MENU
        @allure.step("Clicking on Hamburger Menu")
        def click_menu(self,_):
            """
            Click the hamburger (burger) menu button.
            """
            logger.info("Clicking menu button")
            self.inventory_page.click_menu_button()

        # ----------------------------------------------------------------------------------------

        # CLICK LOGOUT
        @allure.step("Click Logout option")
        def click_logout(self,_):
            """
            Click the logout option inside the hamburger menu.
            """
            logger.info("Clicking Logout")
            self.inventory_page.click_logout()

        # ----------------------------------------------------------------------------------------

        # VERIFY LOGOUT
        @allure.step("Verify logout successful")
        def verify_logout(self,_):
            """
            Validate that the user is successfully logged out by checking the URL.
            """
            CSVReporter.start_testcase("TC_03_Validating_logout")
            try:
                logger.info("Verifying logout URL")
                self.base_page.attach_save_screenshot("TC03_verify_logout.png")

                # validate url for logout
                assert config.base_url == self.base_page.get_current_url(), "Logout failed"

                CSVReporter.log("TC03", "verify_logout", "logout",
                            "config.base_url", self.base_page.get_current_url(), "PASS", "logout validated")
                logger.info("Logout verified successfully")

            except AssertionError as e:
                # Screenshot on FAIL
                self.base_page.attach_save_screenshot("TC03_logout_fail.png")
                logger.error(f"Logout validation FAILED: {str(e)}")
                raise e

        # ----------------------------------------------------------------------------------------

        # VERIFY CART ICON
        @allure.step("Verify cart icon visibility and navigation")
        def verify_cart_icon(self,_):
            """
            Verify visibility of the cart icon and correct navigation when clicked.
            """
            CSVReporter.start_testcase("TC_04_Validating_cart_icon")
            logger.info("Verifying cart icon after login")
            try:
                # Check visibility
                result = self.inventory_page.is_cart_icon_visible()

                assert result, "Cart icon is NOT visible after login!"
                self.base_page.attach_save_screenshot("TC04_cart_icon.png")

                # Click cart icon and verify navigation
                self.inventory_page.click_cart_icon()
                assert self.base_page.get_current_url()== config.cart_page_url,"URL mismatch after clicking cart icon!"

                CSVReporter.log("TC04", "verify_cart_icon", "cart_icon",
                            "config.cart_page_url", self.base_page.get_current_url(), "PASS", "logout validated")
                logger.info("Cart icon validated successfully.")
                self.driver.back()

            except Exception as e:
                self.base_page.attach_save_screenshot("TC04_cart_icon_EXCEPTION.png")
                logger.error(f"Unexpected error in verify_cart_icon: {str(e)}")
                raise e

        # ----------------------------------------------------------------------------------------

        # RANDOM SELECT PRODUCTS
        @allure.step("Select random products")
        def random_select_products(self,value,**kwargs):
            """
            Select a set of random products from the inventory and store them.
            """
            CSVReporter.start_testcase("TC_05_select_random_products")
            logger.info("Selecting 4 random products")

            try:
                # Select items
                selected_items = self.inventory_page.get_random_products(count=4)

                logger.info("\n Randomly Selected Products")
                self.inventory_page.selected_items=selected_items
                self.base_page.attach_save_screenshot("TC05_random_select_products.png")

                for item in selected_items:

                    logger.info(f"Product: {item['name']} | Price: {item['price']}")

                    # Log to CSVReporter
                    CSVReporter.log(
                        testcase='TC05',
                        keyword="random_select_products",
                        item=item["name"],
                        expected="selected product",
                        actual=f"price {item['price']}",
                        status="PASS",
                        message="Random selection successful"
                    )

                # ASSERTIONS
                assert len(selected_items) == 4, "Should select exactly 4 items"
                assert all("name" in i for i in selected_items)
                assert all("price" in i for i in selected_items)

                logger.info("Random selection test passed successfully.")

            except AssertionError as e:
                # FAIL Screenshot
                self.base_page.attach_save_screenshot("TC05_random_select_products_FAIL.png")
                logger.error(f"Random product selection FAILED: {str(e)}")
                raise e

        # ----------------------------------------------------------------------------------------

        # ADD SELECTED PRODUCTS TO CART
        @allure.step("Add selected products to cart")
        def add_selected_to_cart(self,value=None):
            """
            Add all previously selected random products to the cart.
            """
            CSVReporter.start_testcase("TC_06_add_to_cart_random_products")
            logger.info("Adding selected products to cart")

            for item in self.inventory_page.selected_items:
                added=self.inventory_page.add_to_cart_by_name(item["name"])
                self.base_page.attach_save_screenshot("TC06_add_to_cart_selected_products.png")
                if not added:
                    logger.error(f"Failed to add: {item['name']}")
                else:
                    logger.info(f"Added to cart: {item['name']}")

                CSVReporter.log(
                    testcase="TC06",
                    keyword="verify_cart_count",
                    item=item["name"],
                    expected="Add to cart",
                    actual="added to cart",
                    status="PASS",
                    message="Add to Cart validation executed"
                )

        # ----------------------------------------------------------------------------------------

        # VERIFY CART COUNT
        @allure.step("Verify cart count -> expected: {expected_count}")
        def verify_cart_count(self, expected_count, **kwargs):
            """
            Validate the cart badge count against expected value.
            """
            CSVReporter.start_testcase("TC06_verify_cart_count")

            try:
                # Actual badge count
                badge_count = self.inventory_page.get_cart_count()
                logger.info(f"Cart badge displayed count = {badge_count}")

                # Convert expected count
                expected_count = int(expected_count)

                self.base_page.attach_save_screenshot("TC06_verify_cart_count.png")
                status = "PASS" if badge_count == expected_count else "FAIL"

                # Log results
                CSVReporter.log(
                    testcase="TC06",
                    keyword="verify_cart_count",
                    item="Cart Count",
                    expected=str(expected_count),
                    actual=str(badge_count),
                    status=status,
                    message="Cart count validation executed"
                )

                assert badge_count == expected_count, (
                f"Cart count mismatch! Expected {expected_count}, got {badge_count}"
                )
                logger.info(f"Cart count verified -> {badge_count}")

            except Exception as e:
                # Unexpected error screenshot
                self.base_page.attach_save_screenshot("TC06_verify_cart_count_EXCEPTION.png")
                logger.error(f"Unexpected exception during cart count validation: {str(e)}")
                raise e

        # ----------------------------------------------------------------------------------------

        # SELECT SORT OPTION
        @allure.step("Select sorting option: {value}")
        def select_sort_option(self, value):
            """
            Select a sorting option in the Sort Dropdown.

            Args:
            value (str): Sorting option (e.g., 'atoz', 'ztoa', 'lohi', 'hilo').
            """
            try:
                self.inventory_page.select_sort_option(value)
                logger.info(f"Successfully selected sort option: {value}")
                self.base_page.attach_save_screenshot(f"TC09_sorting.png")
            except Exception as e:
                self.base_page.attach_save_screenshot(f"TC09_sorting_fail.png")
                logger.error(f"Sort option failed: {value} - {str(e)}")
                raise

        # ----------------------------------------------------------------------------------------

        # VERIFY SORTING
        @allure.step("Verify sorting → option: {option}")
        def verify_sorting(self, option):
            """
            Verify sorting behavior based on selected sorting option.
            """
            CSVReporter.start_testcase("TC_09_sorting")

            names = self.inventory_page.get_product_names()
            prices = self.inventory_page.get_product_prices()

            try:
                if option == "atoz":
                    expected = sorted(names)
                    actual = names
                    assert actual == expected, "Sorting A->Z failed"
                    status = "PASS"
                    self.base_page.attach_save_screenshot(f"TC09_sorting_{option}.png")
                    message = "Sorting A->Z verified"

                elif option == "ztoa":
                    expected = sorted(names, reverse=True)
                    actual = names
                    assert actual == expected, "Sorting Z->A failed"
                    status = "PASS"
                    self.base_page.attach_save_screenshot(f"TC09_sorting_{option}.png")
                    message = "Sorting Z->A verified"

                elif option == "lohi":
                    expected = sorted(prices)
                    actual = prices
                    assert actual == expected, "Sorting Low->High failed"
                    status = "PASS"
                    self.base_page.attach_save_screenshot(f"TC09_sorting_{option}.png")
                    message = "Sorting Low->High verified"

                elif option == "hilo":
                    expected = sorted(prices, reverse=True)
                    actual = prices
                    assert actual == expected, "Sorting High->Low failed"
                    status = "PASS"
                    self.base_page.attach_save_screenshot(f"TC09_sorting_{option}.png")
                    message = "Sorting High->Low verified"

                else:
                    self.base_page.attach_save_screenshot(f"TC09_sorting_{option}_fail.png")
                    raise ValueError(f"Unknown sorting option: {option}")

                logger.info(f"Sorting verified successfully → {option}")

            except AssertionError as e:
                raise

            # CSV Log for PASS
            CSVReporter.log(
                testcase="TC09",
                keyword="verify_sorting",
                item=option,
                expected=str(expected),
                actual=str(actual),
                status=status,
                message=message
            )
            logger.info(message)

        # ----------------------------------------------------------------------------------------

        # RESET APP
        @allure.step("Click -> Reset App State")
        def reset_app_state(self, value=None):
            """
            Reset the application state using sidebar option.
            """
            self.inventory_page.click_reset_app()
            logger.info("Reset App State clicked")

        # ----------------------------------------------------------------------------------------

        # VERIFY CART EMPTY
        @allure.step("Verify cart is empty after reset")
        def verify_cart_empty(self, value=None):
            """
            Validate that cart becomes empty after resetting the app.
            """
            CSVReporter.start_testcase("TC_10_Reset_App")

            try:
                # Get cart count
                cart_count = self.inventory_page.get_cart_count()
                self.base_page.attach_save_screenshot(f"TC10_Reset_App.png")
                assert cart_count == 0, f"Cart not empty! Found {cart_count}"

                CSVReporter.log(
                    testcase="TC10",
                    keyword="verify_cart_empty",
                    item="cart_count",
                    expected="0",
                    actual=str(cart_count),
                    status="PASS",
                    message="Cart is empty after Reset App State"
                )
                logger.info("Cart empty verification passed")

            except AssertionError as e:
                # FAIL screenshot
                self.base_page.attach_save_screenshot("TC10_Reset_App_FAIL.png")
                logger.error(f"Cart empty verification failed: {str(e)}")
                raise e

        # ----------------------------------------------------------------------------------------

        # VERIFY PRODUCTS RESET
        @allure.step("Verify product buttons reset back to 'Add to cart'")
        def verify_products_reset(self, value=None):
            """
                Ensure that all product action buttons return to default 'Add to cart'
                after performing a reset.
            """
            self.driver.refresh()
            all_buttons = self.inventory_page.get_all_add_to_cart_buttons()
            assert all(button.text == "Add to cart" for button in all_buttons), \
                "Some products are still in 'Remove' state!"
            logger.info("All products reset to default state")