from keywords.keywords_login import LoginKeywords
from keywords.keywords_inventory import InventoryKeywords
from keywords.keywords_cart import CartKeywords
from keywords.keywords_checkout import CheckoutKeywords

class KeywordManager(LoginKeywords,InventoryKeywords,CartKeywords,CheckoutKeywords):
    """
        Central keyword manager class.

        This class inherits all keyword modules:
        - LoginKeywords       → Login related actions
        - InventoryKeywords   → Inventory product page actions
        - CartKeywords        → Cart page actions
        - CheckoutKeywords    → Checkout process actions

        Purpose:
        --------
        Instead of accessing individual keyword classes separately,
        the test can use ONE single object (KeywordManager) which
        contains all keyword functions.

        This makes StepRunner calls simple:
            keyword_method = getattr(keyword_obj, kw)

        And the correct keyword automatically executes.
        """

    def __init__(self, driver):
        """
        Initialize KeywordManager and all parent keyword classes.
        :param driver: WebDriver instance passed from test/fixture.
        """
        self.driver = driver

        # --------------------------------------------------------
        # Initialize parent keyword classes with the same driver.
        # Each keyword module receives the WebDriver instance
        # so they can perform Selenium operations.
        # --------------------------------------------------------
        LoginKeywords.__init__(self, driver)
        InventoryKeywords.__init__(self, driver)
        CartKeywords.__init__(self, driver)
        CheckoutKeywords.__init__(self, driver)

    pass