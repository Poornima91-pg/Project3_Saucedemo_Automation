# **Automation Testing of SauceDemo Web Application**

## **Project Title**

Keyword-Driven & Data-Driven Automation Testing of SauceDemo Web Application: https://www.saucedemo.com

## **Project Objective**

The objective of this project is to automate the testing of the SauceDemo e-commerce web application using a 
**Keyword-Driven Framework** combined with **Data-Driven Testing (JSON)**.

The framework simulates real user workflows such as login, product selection, cart validation, checkout, sorting,
reset app and logout.
Test execution is controlled externally using CSV keyword files, while test data (users, inputs) is maintained 
in JSON, ensuring high reusability, scalability, and minimal code changes.

## **Table of Contents:**
* Scope of the Project
* Test Suite Overview
* Framework Approach
* Tools & Technologies Used
* Page Object Model (POM)
* Project Structure
* Setup and Installation
* Running Tests
* Reports & Logs
* Conclusion

## **Scope of the Project**
* Automated end-to-end workflows:
  - Login & Logout
  - Product listing validation
  - Random product selection 
  - Add to cart & cart count validation
  - Checkout process
  - Order confirmation
  - Sorting validation (A→Z, Z→A, Price Low→High, High→Low)
  - Reset app
* **Keyword-Driven Execution using CSV**
* **Data-Driven Testing using JSON** and config files
* Selenium + Pytest based framework
* Page Object Model (POM)
* Explicit waits for synchronization
* Logging using Python logging
* Reporting using Allure,html and CSV Execution Report
* Cross-browser testing compactible
* Runs test through pytest

## **Framework Approach**
## **Keyword-Driven Testing**
* Test steps are defined in CSV files
* Each step contains:
  - Testcase name
  - Step number
  - Keyword
  - Value / Parameter
* Keywords are mapped dynamically to Python methods via KeywordManager

## **Data-Driven Testing (DDT)**
* User credentials and input variations are stored in JSON
* JSON data is injected into keyword execution at runtime
* Supports:
  - Valid users
  - Locked users
  - Performance glitch users
  - Negative scenarios etc

## **Test Suite Overview**

Below are the detailed test cases automated in this project.
      - Test_Saucedemo_validation.py

### **Test_Saucedemo_validation.py**
**Covered Scenarios**

  - **test_tc01_login_valid_keyword_ddt**
        *   Login validation using multiple valid users (JSON-driven)
    
  - **test_tc02_login_invalid_keyword_ddt**
        *   Login validation using multiple invalid users (JSON-driven)
    
  - **test_tc03_to_tc10_products_cart_checkout_sorting_reset_logout_keyword_ddt** 
           (Testcase 3 to Testcase 10 is covered in the scenario)
    
        *   Cart icon visibility
    
        *   Product sorting validations
    
        *   Reset app validation
    
        *   Select random products
    
        *   Add selected products to cart and Cart count verification
    
        *   Cart page validation
    
        *   Overview page product & price validation
    
        *   Order completion
    
        *   Logout validation

**Test Case 1 – Validate Login Using Multiple Valid Credentials**

**Scenario:** Validate standard login functionality using multiple valid username and password combinations 
              through Data-Driven Testing (JSON).
**Steps:**
* Load user credentials from JSON file.
* Attempt login for each set.
* Validate respective behaviour
  
**Expected Result:**
* Valid credentials → Login successful -> Login behavior matches expected outcome
* Invalid credentials → Appropriate error message displayed.
* Login status validated.

**Test Case 2 – Validate Login Using Multiple Invalid Credentials**

**Scenario:** Validate standard login functionality using multiple invalid username and password combinations 
              through Data-Driven Testing (JSON).
**Steps:**
* Load user credentials from JSON file.
* Attempt login for each set.
  
**Expected Result:**
* Invalid credentials → Appropriate error message displayed.

**Test Case 3 – Validate Entire Flow And Process Of The Application**

**Scenario**: Verify login to logout with all the flows of ordering and basic functionalities of the app.

**Steps:**
* Load user 1st credentials from JSON file.
* Attempt login.
* Verify cart icon visibility.
* Select sorting option (A–Z, Z–A, Price Low–High, High–Low).
* Add to cart and reset app.
* Select random products.
* Add random products to the cart.
* verify count and correct products added in cart page
* checkout process and confiramtion message
* Logout of the app

**Expected Result:**
* Inventory page loads successfully.
* Product list and cart icon are visible.
* Products sorted correctly based on selected option.
* selected products should be removed from cart after clicking Reset App
* Random products are selected successfully and Selected product details are captured.
* Products added to cart successfully and Cart count matches number of selected products.
* Cart page should display correct Products, Product names and prices match inventory page.
* Checkout page overviews should displays correct products.
* logout successfully


## **Sample Keyword CSV**

**Testcase,Step,Keyword,Value**
TC01,1,open_url,config.base_url
TC01,2,enter_username,{username}
TC01,3,enter_password,{password}
TC01,4,click_login,
TC01,5,verify_login_success,
TC01,6,logout,

**Sample JSON Test Data**
{

  "valid_users": [
  
    {
      "username": "standard_user",
      
      "password": "secret_sauce"
      
    }
    
  ],
  
  "invalid_users": [
  
    {
    
      "username": "abcd",
      
      "password": "secret_sauce"
      
    }
    
  ]
  
}


## Tools & Technologies Used

**Programming Language:** Python 

**Testing Framework:** Pytest

**Automation Tool:** Selenium WebDriver

**Framework Type:** Keyword-Driven + Data-Driven

**Data Source:** CSV (keywords), JSON (test data)

**Design Pattern:** Page Object Model (POM)

**Logging:** Python Logging

**Reporting:** Allure, HTML and CSV Execution Reports

**Browsers Tested:** Chrome, Edge, Firefox

## **Page Object Model (POM) – Pages & Page Classes**
Each application page is represented as a Page Object containing:
* Locators
* Page-specific actions
* Reusable functions for interaction
* No assertions (assertions handled in keywords)

### **Pages Included in the Project:**
**1. Login Page (login_page.py)**
Contains methods for:
* Entering username
* Entering password
* Clicking login button
* Fetch error messages

**2. Inventory Page (inventory_page.py)**
Methods include:
* Product listing
* Random product selection
* Add to cart
* Cart badge validation
* Sorting actions
* Reset app
* logout actions

**3. Cart Page (cart_page.py)**
Handles:
* Cart item validation
* Proceed to checkout

**4. Checkout Page (checkout_page.py)**
Contains actions for:
* Enter checkout details
* Overview validation
* Finish order
* Confirmation message

**5. Base Page (base_page.py)**
Handles:
* Explicit waits
* Click & input actions
* Common utilities


## **Project Structure:**

Project3_Saucedemo_Automation/     

│
├── .venv/                                            
│   ← Python virtual environment (isolates project dependencies)

│
├── keywords/                                         
│   ← Keyword-driven layer: maps test steps to executable actions
│

│   ├── keyword_manager.py                            
│   │   ← Central controller that invokes keyword actions based on CSV steps
│

│   ├── keyword_step_runner.py                        
│   │   ← Executes keyword steps sequentially from CSV files
│

│   ├── keyword_login.py                              
│   │   ← Keyword implementations related to Login functionality
│

│   ├── keyword_inventory.py                          
│   │   ← Keyword implementations for Inventory page actions
│
│   ├── keyword_cart.py                               
│   │   ← Keyword implementations for Cart-related actions
│

│   ├── keyword_checkout.py                           
│   │   ← Keyword implementations for Checkout and order completion
│

├── locators/                                         
│   ← Centralized storage for all web element locators
│

│   └── locators.py                                   
│       ← Contains XPaths, CSS selectors, and IDs for all application pages
│

├── pages/                                            
│   ← Page Object Model (POM) layer for UI interactions
│

│   ├── base_page.py                                  
│   │   ← Common reusable Selenium utilities (clicks, waits, inputs, screenshots)
│

│   ├── login_page.py                                 
│   │   ← Login page interactions (username, password, login, error handling)
│

│   ├── inventory_page.py                             
│   │   ← Inventory page actions (products, sorting, cart icon, logout)
│

│   ├── cart_page.py                                  
│   │   ← Cart page validations (items, price, cart navigation)
│

│   ├── checkout_page.py                              
│   │   ← Checkout workflow (user info, overview, finish, confirmation)
│

├── Reports/                                          
│   ← Stores execution reports generated after test runs
│

│   ├── html/                                         
│   │   ← Pytest HTML execution reports
│

│   ├── allure/                                       
│   │   ← Allure results and generated reports
│

│   └── csv/                                          
│       ← CSV execution reports for keyword-level logging
│
├── screenshots/                                      
│   ← Stores screenshots captured during test execution (pass/fail)
│

├── testdata/                                         
│   ← External test data for Data-Driven Testing (DDT)
│

│   ├── login_data.json                               
│   │   ← User credentials for valid and invalid login scenarios
│

│   ├── config.py                                     
│   │   ← Application configuration (URLs, paths, browser settings)
│

│   ├── keywords_login_valid.csv                      
│   │   ← Keyword-driven steps for valid login scenarios
│

│   ├── keywords_login_invalid.csv                    
│   │   ← Keyword-driven steps for invalid login scenarios
│
│   ├── keywords_all_tc03_to_tc10.csv                 
│   │   ← Keyword steps covering inventory, cart, checkout, sorting, reset & logout
│

├── tests/                                            
│   ← Pytest test cases (entry point for execution)
│

│   └── Test_Saucedemo_validation.py                  
│       ← Executes keyword-driven tests using CSV + JSON data
│

├── utility/                                          
│   ← Helper and support utilities
│

│   ├── csvreportlogger.py                            
│   │   ← Generates structured CSV execution reports with test results
│

│   └── json_csv_reader.py                            
│       ← Reads JSON and CSV files for data-driven testing
│

├── conftest.py                                       
│   ← Pytest fixtures (browser setup, teardown, logging)
│

├── .gitignore                                        
│   ← Git ignore rules
│

├── pytest.ini                                        
│   ← Pytest configuration (markers,execution rules)
│

├── README.md                                         
│   ← Project documentation and usage instructions
│

├── requirements.txt                                  
│   ← Python dependencies required to run the framework
│

└── test_logs.log                                     
    ← Execution logs generated during test runs


## **Setup and Installation**
To set up and run this project locally, follow these steps:

#### **Clone the Repository:**
git clone https://github.com/Poornima91-pg/Project3_Saucedemo_Automation.git
cd Project3_Saucedemo_Automation

#### **Install Dependencies:**
pip install -r requirements.txt

#### **Set Up Environment Variables:**

Create a config.py file in the project root to store environment data like user data,url and browser.
(eg)
browser = "chrome"
url="www.saucedemo.com"
json_path="testdata/login_data.json"
etc..

## **Running Tests**
To execute tests, use the following commands:

**Run All Tests with default browser(chrome) in config.py file and displayed result on console:**

change to required browser name in config.py file and run it then run the below command

 pytest -v -s 

**Run All Tests with browser passed through command line and displayed result on console:**

 pytest -v --browser-name firefox

**Run a Single Test File**

 pytest Test_Saucedemo_validation.py::<Testcase name>
 
 pytest -k <Testcase name> 

 **Run Tests Using Tags**
 
You can run tests based on markers defined in pytest.ini.

**Run Only Smoke Tests**

pytest -m smoke -v

**Run Only Regression Tests**

pytest -m regression -v

**Run Smoke + Regression Together**

pytest -m "smoke or regression" -v

**Run and generate both html and allure reports together**

pytest

**Run All Tests and  generate html report**

* Generate HTML Report:

pytest --html=report.html -v -s

**Run All Tests and  generate allure report**

* Generate Allure Results:
  
pytest --alluredir=reports/allure-results

* Create Allure Report:
  
allure generate reports/allure-results -o reports/allure-report --clean

* Open Allure Report:
  
allure serve reports/allure-report

#### **Logs & Reports**
* Logs are stored in test_logs.log
* Captured using Python logging
  Logs include:
    * Step execution
    * Errors
    * Browser/driver events
  * Reports are stored in reports folder
    
    **CSV Execution Report**
            - Stored in: Reports/Execution_Report.csv
    
            - Includes:
                * Testcase
    
                * Keyword
    
                * Expected vs Actual
    
                * PASS / FAIL
    
                * Failure reason
    
    **Allure/Html Report**
            - Step-wise execution
    
            - Screenshots on failure
    
            - Keyword-level visibility
    

* Screenshots for failed/passed tests are saved inside the screenshots/ directory.

#### **DDT (Data Driven Testing) and Keyword_driven Testing**
* Login data from JSON
  
* Read keywords from CSV file and log report in CSV file
  
* Utils: json_csv_reader.py, csvreportlogger.py
  
* Keywords are stored in keywords folder and Keyword steps are stored in testdata location 

### **Conclusion**
This SauceDemo automation project demonstrates a robust industry-level framework using:

* Keyword-Driven Testing
* Data-Driven Testing using JSON
* Page Object Model
* Pytest + Selenium
* Centralized reporting & logging

The framework is highly scalable, easy to maintain, and suitable for real-world enterprise automation projects 
and interviews.
