    

import pytest
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from tests.pages.first_product_fish_oil_page import FirstProductFishOilPage
from tests.pages.register_pharmacy_page import RegisterPharmacyPage
from tests.pages.registeration_page import RegisterationPage
from tests.pages.supplement_page import SupplementPage
from tests.pages.heart_health_page import HeartHealthPage
from tests.pages.labtest_page import LabTestPage
from tests.pages.accounts_page import AccountsPage
from tests.pages.blog_page import BlogsPage
from tests.pages.career_page import CareersPage
from base import BaseTest
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from utilities.eventHandler import EventHandler
from utilities.logger import configure_logger
from utilities.config_reader import ConfigReader
from utilities.report import AllureReporter
 
 
class Test_Page(BaseTest):
 
    logger = configure_logger()
    reader = ConfigReader()
 
    def setUp(self):
        """
        Method name: setUp
        Author: Vivek Kasala
        Description: Initializes Webdriver,navigates to base url,maximises window and sets implicit wait
        Return Type: None
        Parameters: None
        """
        url = self.reader.get_data('Data','url')
        self.driver = self.setUpDriver()
        self.driver.get(url)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
    def tearDown(self):
        """
        Method name: tearDown
        Author: Vivek Kasala
        Description: quits the webdriver session after each test
        Return Type: None
        Parameters: None
        """
        self.driver.quit()
        
   
    @pytest.mark.smoke
    def test_method1(self):
        """
        Method name: test_method1
        Author: Vivek Kasala
        Description: Makes objects of CareersPage,AccountsPage,BlogsPage,HeartHealthPage,LabTestPage.
        Return Type: None
        Parameters: None
        """
        career = CareersPage(self.driver,self.logger)
        career.click_on_careers()
        account = AccountsPage(self.driver,self.logger)
        account.test_case_accounts()
        blogs = BlogsPage(self.driver,self.logger)
        blogs.click_on_blogs()
        labtest = LabTestPage(self.driver,self.logger)
        labtest.test_lab_test()
        hearthealth = HeartHealthPage(self.driver,self.logger)
        hearthealth.test_case_hearthealth()
 
    @pytest.mark.smoke
    def test_method2(self):
        """
        Method name: test_method2
        Author: Vivek Kasala
        Description: Makes objects of SupplementPage,FirstProductFishOilPage.
        Return Type: None
        Parameters: None
        """
        supplement = SupplementPage(self.driver,self.logger)
        supplement.test_case_supplement()
        firstprod = FirstProductFishOilPage(self.driver,self.logger)
        firstprod.click_first_prod()
 
    @pytest.mark.smoke
    def test_method3(self):
        """
        Method name: test_method3
        Author: Vivek Kasala
        Description: Makes objects of RegisterPharmacyPage,RegisterationPage.
        Return Type: None
        Parameters: None
        """
        regpharmacy = RegisterPharmacyPage(self.driver,self.logger)
        regpharmacy.test_case_register_pharmacy()
 
        register = RegisterationPage(self.driver,self.logger)
        register.test_case_registration()
 
        allure = AllureReporter()
        allure.generate_report()
 