import os

import  pytest
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig


class Test_Login():

    baseURL=ReadConfig.getApplicationURL()
    logger=LogGen.loggen()

    user=ReadConfig.getUseremail()
    password=ReadConfig.getPassword()

    @pytest.mark.sanity


    def test_Login(self,setUp):
        self.logger.info("*** Starting Test_002_login****")
        self.driver=setUp
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp= HomePage(self.driver)
        self.hp.clickMyAccount()
        self.hp.clickLogin()

        self.lp=LoginPage(self.driver)
        self.lp.setEmail(self.user)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()

        self.targetpage=self.lp.isMyAccountExists()
        if self.targetpage==True:
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots\\" + "test_login_regpage.png")
            assert False

        self.logger.info("***End of test_002_login***")


