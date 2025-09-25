import os

import pytest

from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities import randomString
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen


class Test_001_AccountReg:
    baseURL=ReadConfig().getApplicationURL()
    logger=LogGen.loggen()

    @pytest.mark.regression
    def test_account_reg(self,setUp):
        self.logger.info("*** test_001_AccountRegistration Started ***")
        self.driver=setUp
        self.driver.get(self.baseURL)

        self.logger.info("*** Launching application***")
        self.driver.maximize_window()

        self.hp=HomePage(self.driver)
        self.hp.clickMyAccount()
        self.hp.clickRegister()


        self.regpage=AccountRegistrationPage(self.driver)

        self.logger.info(" *** Providing customer details for registration***")
        self.regpage.setFirstName("John")
        self.regpage.setLastName("Kenedy")
        self.email=randomString.random_string_generator()+'@gmail.com'
        self.regpage.setEmail(self.email)
        self.regpage.setPassword("john@123")
        self.regpage.setConfirmPassword("john@123")
        self.regpage.setTelephone("2345678901")
        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()
        self.confmsg=self.regpage.getConfirmationmsg()


        if self.confmsg =="Your Account Has Been Created!":

            self.logger.info("Account registration is passed")
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots\\" + "test_account_regpage.png")
            self.logger.error("Account registration is failed")
            self.driver.close()

            assert False

        self.logger.debug("*** test_001_AccountRegistration finished ***")
