   

from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.supplement_page_locators import SupplementPageLocators
 
class SupplementPage:
 
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the SupplementPage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
 
    def click_supplement(self):
        """
        Method name: click_supplement
        Author: Vivek Kasala
        Description: Scrolls to the Supplement section and then click on Supplement section using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.js_scroll(SupplementPageLocators.supplement_label)
            self.helper.clickElement(SupplementPageLocators.supplement_label)
            self.logger.info("click on supplement")
        except Exception as e:
            self.logger.error("Could not click on supplement")
            Screenshot.take_screenshot(self.driver,"click_supplement_error")
 
    def click_digestive_prod(self):
        """
        Method name: click_digestive_prod
        Author: Vivek Kasala
        Description: Click on Digestic Probiotic section using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(SupplementPageLocators.digestive_probiotic_label)
            self.logger.info("click on digestive probiotic")
        except Exception as e:
            self.logger.error("Could not click on digestive probiotic")
            Screenshot.take_screenshot(self.driver,"click_digestive_prod_error")
            raise e
 
    def click_fishoil(self):
        """
        Method name: click_fishoil
        Author: Vivek Kasala
        Description: Click on Fish Oil section using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(SupplementPageLocators.fish_oil_label)
            self.logger.info("click on fish oil")
        except Exception as e:
            self.logger.error("Could not click on fish oil")
            Screenshot.take_screenshot(self.driver,"click_fishoil_error")
   
    def test_case_supplement(self):
        """
        Method name: test_case_supplement
        Author: Vivek Kasala
        Description: Executes end-to-end-test flow for the Supplement page:
                    1) Clicks on 'Supplement'
                    2) Clicks on 'Digestive Probiotic'
                    3) Clicks on 'Fish Oil'
                   
        Return Type: None
        Parameters: None
        """  
        self.click_supplement()
        self.click_digestive_prod()
        self.click_fishoil()