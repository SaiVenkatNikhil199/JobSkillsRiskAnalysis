from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.firstprod_fishoil_locators import FirstProductFishOilLocators
from time import sleep
class FirstProductFishOilPage:
 
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the FirstProductFishOilPage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
 
    def click_first_prod(self):
        """
        Method name: click_first_prod
        Author: Vivek Kasala
        Description: Clicks on the First Product(fish oil) on the page using the page locator.
        Return Type: None
        Parameters: None
        """  
        try:
            sleep(5)
            self.helper.clickElement(FirstProductFishOilLocators.first_product)
            self.logger.info("click on first product")
            Screenshot.take_screenshot(self.driver,"Product Description")
        except Exception as e:
            self.logger.error("Could not click on first product")
            Screenshot.take_screenshot(self.driver,"click_first_prod_error")