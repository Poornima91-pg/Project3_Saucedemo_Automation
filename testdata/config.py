"""
Configuration file for Saucedemo Automation Framework.

This file stores:
- Application URLs
- Browser settings
- Expected UI text, images, and values
- Test data paths (JSON + CSV keyword files)
- User details for checkout

These constants are reused across Page Objects, Keywords, and Test Suites.
"""

# Browser Configuration
browser = "chrome"          # Default browser (chrome / firefox / edge)

# Application URLs
base_url = "https://www.saucedemo.com/"                     # Base login page URL
product_page_url="https://www.saucedemo.com/inventory.html" # Inventory page URL
cart_page_url="https://www.saucedemo.com/cart.html"         # Cart page URL

# Expected UI Text / Titles
title="Products"

# Expected Images (for Problem User Validation)
correct_backpack_image="https://www.saucedemo.com/static/media/sauce-backpack-1200x1500.0a0b85a385945026062b.jpg"
incorrect_image="https://www.saucedemo.com/static/media/sl-404.168b1cce10384b857a6f.jpg"

# Expected Prices (for Visual Testing)
correct_backpack_price="29.99"

# Error Messages
locked_user_error="Epic sadface: Sorry, this user has been locked out."

# Checkout User Information
firstname="test"
lastname="user"
zip="530216"

# Reporting Path
reports="Reports/Execution_log_Report.csv"              # CSV Execution report file path

# Test Data: JSON & CSV Keyword Files
json_path="D:/Poornima/Ofc/Automation_class/Code/Project3_Saucedemo_Automation/testdata/login_data.json"
valid_login_csv_path="D:/Poornima/Ofc/Automation_class/Code/Project3_Saucedemo_Automation/testdata/keywords_login_valid.csv"
invalid_login_csv_path="D:/Poornima/Ofc/Automation_class/Code/Project3_Saucedemo_Automation/testdata/keywords_login_invalid.csv"
all_testcase_csv_path = "D:/Poornima/Ofc/Automation_class/Code/Project3_Saucedemo_Automation/testdata/keywords_all_tc03_to_tc10.csv"