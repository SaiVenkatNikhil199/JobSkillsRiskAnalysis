from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.labtest_page_locators import LabTestPageLocators
from time import sleep
class LabTestPage:
   
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the LabTestPage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
   
    def hover_on_lab_test(self):
        """
        Method name: hover_on_lab_test
        Author: Vivek Kasala
        Description: Hovers over 'Lab Test' menu using locator defined in locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            sleep(2)
            self.helper.hoverOneElement(LabTestPageLocators.lab_test_label)
            sleep(1)
            self.logger.info("Hover on Lab Test")
        except Exception as e:
            self.logger.error("Could not hover on Lab Test")
            Screenshot.take_screenshot(self.driver,"hover_on_lab_test_error")
 
   
    def click_on_heart_health(self):
        """
        Method name: click_on_heart_health
        Author: Vivek Kasala
        Description: Clicks on 'Heart Health' option using locator defined in locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            sleep(2)
            self.helper.clickElement(LabTestPageLocators.heart_health_label)
            self.logger.info("click on Heart Health")
        except Exception as e:
            self.logger.error("Could not click on Heart Health")
            Screenshot.take_screenshot(self.driver,"click on Heart Health_error")
   
 
    def test_lab_test(self):
        self.hover_on_lab_test()
        self.click_on_heart_health()