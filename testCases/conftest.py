import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utilities.customLogger import LogGen

@pytest.fixture()
def setUp(browser):
    logger = LogGen.loggen()
    logger.info(f"=== Starting browser: {browser} ===")

    if browser == "edge":
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service)
    elif browser == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
    else:
        chrome_options = Options()
        chrome_options.add_argument("--incognito")  # optional
        chrome_options.add_experimental_option("prefs", {
            "credentials_enable_service": False,  # disable Chrome credential service
            "profile.password_manager_enabled": False  # disable password manager
        })
        chrome_options.add_argument("--disable-save-password-bubble")  # disables "Save password" bubble

        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)


    driver.maximize_window()
    logger.info(f"=== Browser {browser} launched successfully ===")

    yield driver  # provide driver to test
    logger.info(f"=== Quitting browser: {browser} ===")
    driver.quit()

def pytest_addoption(parser):#This will get the value from CLI/hooks
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests on: chrome, firefox, edge"
    )

@pytest.fixture() #This will return the browser value  to setup method
def browser(request):
    return request.config.getoption("--browser").lower()


# Pytest HTML report
def pytest_configure(config): # It is hook adding environment info to Html report
    config.metadata['Project Name']='Opencart'
    config.metadata['Module Name']='Customer Registration'
    config.metadata['Tester']='Bhagyalakshmi Lalasa'
@pytest.mark.optionalhook # to delete/modify Environment info on html report
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins",None)
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    config.option.htmlpath=path = os.path.abspath(os.curdir) + "\\reports\\"+datetime.now().strftime("%d-%m-%Y %H-%M-%S")+".html"



# import pytest
# import logging
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromeService
# from selenium.webdriver.firefox.service import Service as FirefoxService
# from selenium.webdriver.edge.service import Service as EdgeService
# from webdriver_manager.chrome import ChromeDriverManager
# from webdriver_manager.firefox import GeckoDriverManager
# from webdriver_manager.microsoft import EdgeChromiumDriverManager
#
# from utilities.customLogger import LogGen
#
#
# def pytest_addoption(parser):
#     parser.addoption(
#         "--browser",
#         action="store",
#         default="chrome",  # ✅ Chrome default
#         help="Browser to run tests on: chrome, firefox, edge"
#     )
#
#
# @pytest.fixture()
# def browser(request):
#     """Return the browser name from CLI option."""
#     return request.config.getoption("--browser").lower()
#
#
# # ---------------- WebDriver fixture ----------------
# @pytest.fixture()
# def setUp(browser):
#     logger = LogGen.loggen()

    # attach webdriver-manager logs to same handler
    # wdm_logger = logging.getLogger('WDM')
    # wdm_logger.setLevel(logging.DEBUG)
    # for handler in logger.handlers:
    #     wdm_logger.addHandler(handler)
    #
    # # attach selenium http logs too
    # selenium_logger = logging.getLogger('selenium.webdriver.remote.remote_connection')
    # selenium_logger.setLevel(logging.DEBUG)
    # for handler in logger.handlers:
    #     selenium_logger.addHandler(handler)
    #
    # logger.info(f"=== Starting browser with WebDriver Manager: {browser} ===")
    #
    # # try to start browser
    # try:
    #     if browser == "edge":
    #         service = EdgeService(EdgeChromiumDriverManager().install())
    #         driver = webdriver.Edge(service=service)
    #
    #     elif browser == "firefox":
    #         service = FirefoxService(GeckoDriverManager().install())
    #         driver = webdriver.Firefox(service=service)
    #
    #     else:  # ✅ Default Chrome
    #         service = ChromeService(ChromeDriverManager().install())
    #         driver = webdriver.Chrome(service=service)
    #
    # except Exception as e:
    #     pytest.skip(f"Skipping test: Could not start {browser}. Reason: {e}")
    #
    # yield driver
    # driver.quit()