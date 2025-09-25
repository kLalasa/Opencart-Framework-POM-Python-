from selenium.webdriver.common.by import By

class AccountRegistrationPage():
    # // input[ @ id = 'input-firstname']
    # // input[ @ id = 'input-lastname']
    # // input[ @ id = 'input-email']
    # // input[ @ id = 'input-telephone']
    # // input[ @ id = 'input-password']
    # // input[ @ id = 'input-confirm']
    # // input[ @ name = 'agree']
    # // input[ @ value = 'Continue']

    txt_FirstName_xpath= "// input[ @ id = 'input-firstname']"
    txt_LastName_xpath= "// input[ @ id = 'input-lastname']"
    txt_Email_xpath= "// input[ @ id = 'input-email']"
    txt_telephone_xpath= "// input[ @ id = 'input-telephone']"
    txt_password_xpath= "// input[ @ id = 'input-password']"
    txt_confirmpassword_xpath= "// input[ @ id = 'input-confirm']"
    checkbox_checkpolicy_xpath= "// input[ @ name = 'agree']"
    btn_continue_xpath= "// input[ @ value = 'Continue']"
    text_conf_msg_xpath="//h1[normalize-space()='Your Account Has Been Created!']"


    def __init__(self,driver):
        self.driver=driver
    def setFirstName(self,fname):
        self.driver.find_element(By.XPATH,self.txt_FirstName_xpath).send_keys(fname)
    def setLastName(self,lname):
        self.driver.find_element(By.XPATH,self.txt_LastName_xpath).send_keys(lname)
    def setEmail(self,email):
        self.driver.find_element(By.XPATH,self.txt_Email_xpath).send_keys(email)
    def setPassword(self,pwd):
        self.driver.find_element(By.XPATH,self.txt_password_xpath).send_keys(pwd)
    def setConfirmPassword(self,cnfpwd):
        self.driver.find_element(By.XPATH,self.txt_confirmpassword_xpath).send_keys(cnfpwd)

    def setTelephone(self,telno):
        self.driver.find_element(By.XPATH,self.txt_telephone_xpath).send_keys(telno)

    def setPrivacyPolicy(self):
        self.driver.find_element(By.XPATH,self.checkbox_checkpolicy_xpath).click()
    def clickContinue(self):
        self.driver.find_element(By.XPATH,self.btn_continue_xpath).click()
    def getConfirmationmsg(self):
        try:
            return self.driver.find_element(By.XPATH,self.text_conf_msg_xpath).text
        except:
            None
