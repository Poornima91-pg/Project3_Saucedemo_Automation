from selenium.webdriver.common.by import By

# LOGIN PAGE LOCATORS
class LoginPageLocators:
    """
        Contains all element locators used on the Login Page of SauceDemo.

        These locators are used by Login_Page (Page Object) to perform:
        - Enter username
        - Enter password
        - Click login button
        - Validate login errors
        """
    # Input fields
    USERNAME_INPUT = (By.ID, "user-name")               # Username textbox
    PASSWORD_INPUT = (By.ID, "password")                # Password textbox

    # Buttons
    LOGIN_BUTTON = (By.ID, "login-button")              # Login button

    # Error section
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")      # Login error message

# INVENTORY PAGE LOCATORS
class InventoryPageLocators:
    """
        Contains all element locators for the Inventory (Product Listing) Page.

        This includes:
        - Product listing
        - Sorting dropdown
        - Add to cart buttons
        - Cart icon & badge
        - Menu options like Logout & Reset App State
        """
    PRODUCT_TITLE = (By.CLASS_NAME, "title")                        # Page header title
    PROBLEM_IMAGE = (By.CSS_SELECTOR, ".inventory_item_img img")    # Product image locator
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")              # Container for all product cards

    # Sidebar menu actions (post login)
    BURGER_MENU = (By.ID, "react-burger-menu-btn")                  # Menu button (top-left)
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")                  # Logout link in sidebar
    RESET_APP_STATE = (By.ID, "reset_sidebar_link")                 # Reset App State option

    # Product specific locators
    BACKPACK_IMAGE = (By.XPATH, "//img[@alt='Sauce Labs Backpack']")    # Backpack product
    PRODUCT_CARD = (By.CSS_SELECTOR, ".inventory_item")                 # Each product card
    PRODUCT_NAME =(By.CSS_SELECTOR, "div.inventory_item_name")          # Product name inside card
    PRODUCT_PRICE =(By.CSS_SELECTOR, "div.inventory_item_price")        # Product price inside card
    ADD_TO_CART = (By.CSS_SELECTOR, "button.btn_inventory")             # Add-to-cart button

    # Cart
    CART_LOCATOR = (By.CLASS_NAME, "shopping_cart_link")                # Cart icon top-right
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")              # Cart count badge

    # Sorting dropdown
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")        # Price/Name sorting dropdown


# CART PAGE LOCATORS
class CartPageLocators:
    """
       Contains element locators for the Cart Page.

       Used for:
       - Validating selected products
       - Fetching cart items
       - Reading product name & price
       """
    CART_ITEM = (By.CSS_SELECTOR, ".cart_item")                     # Entire cart item row
    CART_NAME = (By.CSS_SELECTOR, ".inventory_item_name")           # Cart product name
    CART_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")         # Cart product price
    CART_LOCATOR= (By.CSS_SELECTOR, ".shopping_cart_badge")         # Cart badge showing item count

# CHECKOUT PAGE LOCATORS
class CheckoutPageLocators:
    """
        Contains locators for Checkout Step-1, Overview Page, and Order Confirmation.

        Covers:
        - Customer information form
        - Overview page product validation
        - Summary totals (item total, tax, grand total)
        - Finish order button
        - Confirmation message
        """
    # Step One fields
    CHECKOUT_BUTTON = (By.ID, "checkout")                       # Checkout button on cart page
    FIRST_NAME_INPUT = (By.ID, "first-name")                    # First name field
    LAST_NAME_INPUT = (By.ID, "last-name")                      # Last name field
    ZIP_INPUT = (By.ID, "postal-code")                          # Postal code field
    CONTINUE_BUTTON = (By.ID, "continue")                       # Continue to step two

    # Overview page items
    OVERVIEW_ITEM = (By.CSS_SELECTOR, ".cart_item")             # Items in overview page
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")    # Product name in overview
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")  # Product price in overview

    # Summary details
    ITEM_TOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")   # Items subtotal
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")               # Tax total
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")           # Final total

    # Finish order
    FINISH_BUTTON = (By.ID, "finish")                           # Complete purchase button

    # Confirmation page
    ORDER_CONFIRMATION = (By.CLASS_NAME, "complete-header")     # "THANK YOU" message
    BACK_HOME_BUTTON=(By.XPATH,"//button[text()='Back Home']")  # Back Home button



