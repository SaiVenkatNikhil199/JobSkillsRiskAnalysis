
from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.careers_page_locators import CareersPageLocators
from time import sleep
class CareersPage:
   
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the Careerspage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
 
    def click_on_careers(self):
        """
        Method name: click_on_careers
        Author: Vivek Kasala
        Description: Clicks on the 'Careers' section using the page locator.
        Return Type: None
        Parameters: None
        """
        try:
            sleep(2)
            self.helper.clickElement(CareersPageLocators.arrow_button)
            self.helper.clickElement(CareersPageLocators.careers_label)
            self.logger.info("click on careers")
        except Exception as e:
            self.logger.error("Could not click on careers")
            Screenshot.take_screenshot(self.driver,"click_on_careers_error")
 