# Swag Labs Automation Testing

## Project Overview

This project automates the testing of the **Swag Labs** web application using **Selenium WebDriver**, **Python**, and **Pytest** following the **Page Object Model (POM)** design pattern. The framework is designed to be scalable, maintainable, and easy to extend with new test cases.

**Application Under Test:** https://www.saucedemo.com/

---

## Project Architecture

The project follows the **Page Object Model (POM)** architecture to separate page locators and actions from test scripts.

```
SwagLabs-Automation/
│
├── pages/
│   ├── BasePage.py
│   ├── LoginPage.py
│   ├── ProductsPage.py
│   ├── CartPage.py
│   └── CheckoutPage.py
│
├── tests/
│   ├── test_login.py
│   ├── test_add_to_cart.py
│   ├── test_remove_product.py
│   ├── test_checkout.py
│   ├── test_logout.py
│   └── ...
│
├── 
├── allure-results/
├── allure-report/
├── conftest.py

```

---

## Technologies Used

* Python 3.x
* Selenium WebDriver
* Pytest
* Page Object Model (POM)
* Allure Report
* WebDriver Manager

---

## Features

* Page Object Model (POM) framework
* Reusable page classes
* Pytest fixtures for browser setup and teardown
* Cross-browser support (can be extended)
* Explicit waits for stable execution
* Automated test execution
* Allure reporting support
* Easy-to-maintain project structure

---

## Automated Test Scenarios

### Login

* Verify valid login
* Verify invalid login
* Verify locked-out user login
* Validate error messages

### Products

* Verify product listing
* Add a single product to the cart
* Add multiple products to the cart
* Remove product from the cart
* Validate cart badge count

### Cart

* Verify added products
* Remove products from the cart
* Continue shopping
* Proceed to checkout

### Checkout

* Validate checkout information
* Complete checkout
* Verify order confirmation
* Validate checkout overview

### Navigation

* Verify hamburger menu
* Verify logout functionality
* Verify Reset App State

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd SwagLabs-Automation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Tests

Run the complete test suite:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/test_login.py
```

Run tests with verbose output:

```bash
pytest -v
```

---

## Generate Allure Report

Execute tests while collecting Allure results:

```bash
pytest --alluredir=allure-results
```

Generate the report:

```bash
allure generate allure-results -o allure-report --clean
```

Open the report:

```bash
allure open allure-report
```

Or generate and open the report directly:

```bash
allure serve allure-results
```

---

## Project Design

The framework follows these principles:

* Separation of test logic and page actions
* Reusable page methods
* Maintainable locator strategy
* Modular test cases
* Easy scalability for future enhancements

---

## Reporting

The framework supports:

* Allure Reports
* Execution logs
* Failure screenshots (if configured)

> **Note:** Test reports are shared separately through **Google Drive** as part of the project submission.

---

## Future Enhancements

* Cross-browser execution
* Parallel execution using Pytest-xdist
* Jenkins CI/CD integration
* Data-driven testing
* Excel/CSV/JSON test data support
* GitHub Actions integration
* Docker support

---

## Author

**Aritra Das**

Software QA Engineer

---

## License

This project is intended for educational and learning purposes.
