

from time import sleep
from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.blogs_page_locators import BlogsPageLocators
 
class BlogsPage:
   
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the BlogsPage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
   
    def click_on_blogs(self):
        """
        Method name: click_on_blogs
        Author: Vivek Kasala
        Description: Clicks on the 'Blogs' section using the page locator.
        Return Type: None
        Parameters: None
        """
        try:
            sleep(5)
            self.helper.switch_to_new_window()
            self.helper.clickElement(BlogsPageLocators.blogs_label)
            Screenshot.take_screenshot(self.driver,"Blogs")
            self.logger.info("click on blogs")
        except Exception as e:
            self.logger.error("Could not click on blogs")
            Screenshot.take_screenshot(self.driver,"click_on_blogs_error")
