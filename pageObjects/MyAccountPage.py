from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MyAccountPage:
    # Locator for My Account dropdown link
    lnk_myaccount_xpath = "//a[normalize-space()='My Account']"
    # Locator for Logout link
    lnk_logout_xpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Logout']"

    def __init__(self, driver):
        self.driver = driver

    def clickLogout(self):
        # 1️⃣ Open the My Account dropdown
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.lnk_myaccount_xpath))
        ).click()

        # 2️⃣ Wait until Logout link is clickable and click it
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.lnk_logout_xpath))
        ).click()