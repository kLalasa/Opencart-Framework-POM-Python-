import pytest
import os
from pageObjects.LoginPage import LoginPage
from  pageObjects.HomePage import HomePage
from pageObjects.MyAccountPage import MyAccountPage
from utilities import XLUtils
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

class Test_LoginDDT():
    baseURL=ReadConfig.getApplicationURL()
    logger=LogGen.loggen()

    path=os.path.abspath(os.curdir)+"\\testData\\testdata_opencart.xlsx"


    def test_loginDDT(self,setUp):
        self.logger.info(" *** starting test_003 Datadriven testing***")
        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        lst_status=[]

        self.driver=setUp
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp=HomePage(self.driver)
        self.lp=LoginPage(self.driver)
        self.ma=MyAccountPage(self.driver)

        for r in range(2,self.rows+1):
            self.hp.clickMyAccount()
            self.hp.clickLogin()

            self.email=XLUtils.readData(self.path,"Sheet1",r,1)
            self.password=XLUtils.readData(self.path,"Sheet1",r,2)
            self.exp=XLUtils.readData(self.path,"Sheet1",r,3)

            self.lp.setEmail(self.email)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            self.target_page= self.lp.isMyAccountExists()

            if self.exp=="valid":
                if self.target_page==True:
                    lst_status.append('Pass')
                    XLUtils.writeData(self.path, "Sheet1", r, 4, "Pass")
                    self.ma.clickLogout()
                else:
                    lst_status.append('Fail')
                    XLUtils.writeData(self.path, "Sheet1", r, 4, "Fail")

            elif self.exp=="invalid":
                if self.target_page==True:
                    lst_status.append('Fail')
                    XLUtils.writeData(self.path, "Sheet1", r, 4, "Fail")
                    self.ma.clickLogout()
                else:
                    lst_status.append('Pass')
                    XLUtils.writeData(self.path, "Sheet1", r, 4, "Pass")


        self.driver.close()

        if "Fail" not in lst_status:
            assert True

        else:
            assert False

        self.logger.info("*** LoginDataDrivenTest is completed ***")













