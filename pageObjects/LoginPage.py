#
# //input[@id='input-password']
# //input[@id='input-email']
# //input[@value='Login']
#//h2[normalize-space()='My Account']


from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class LoginPage():

    txt_email_xpath="//input[@id='input-email']"
    txt_password_xpath="//input[@id='input-password']"
    btn_login_xapth="//input[@value='Login']"
    msg_Myaccount_xpath="//h2[normalize-space()='My Account']"

    def __init__(self,driver):

        self.driver=driver
    def setEmail(self,email):
        self.driver.find_element(By.XPATH,self.txt_email_xpath).send_keys(email)

    def setPassword(self,pwd):
        self.driver.find_element(By.XPATH,self.txt_password_xpath).send_keys(pwd)

    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.btn_login_xapth).click()

    def isMyAccountExists(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((By.XPATH, self.msg_Myaccount_xpath))
            )
            return True
        except:
            return False


