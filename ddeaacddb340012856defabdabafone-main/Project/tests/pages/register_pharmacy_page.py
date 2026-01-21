
from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from tests.uistore.register_pharmacy_page_locators import RegisterPharmacyPageLocators
from time import sleep

class RegisterPharmacyPage:
 
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the RegisterPharmacyPage object with WebDriver, logger, a WebDriverHelper instance.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
 
    def click_blog(self):
        """
        Method name: click_blog
        Author: Vivek Kasala
        Description: Clicks on the 'Blogs' section by first clicking the menu element and then the blogs link using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            sleep(3)
            self.helper.clickElement(RegisterPharmacyPageLocators.arrow_button)
            self.helper.clickElement(RegisterPharmacyPageLocators.blogs_label)
            self.logger.info("click on blogs")
        except Exception as e:
            self.logger.error("Could not click on blogs")
            Screenshot.take_screenshot(self.driver,"click_blog_error")
 
    def scroll_and_click_on_reg_pharmacy(self):
        """
        Method name: scroll_and_click_on_reg_ph
        Author: Vivek Kasala
        Description: Scrolls down to the footer section using JavaScript scroll and then clicks on the register pharmacy under footer using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            sleep(2)
            self.helper.js_scroll(RegisterPharmacyPageLocators.footer)
            self.logger.info("scroll down to the footer")
            sleep(2)
            self.helper.clickElement(RegisterPharmacyPageLocators.register_pharmacy_label)
            self.logger.info("click on register the pharmacy")
        except Exception as e:
            self.logger.error("Could not click on register the pharmacy")
            Screenshot.take_screenshot(self.driver,"scroll_and_click_on_reg_ph_error")
 
    def test_case_register_pharmacy(self):
        """
        Method name: test_case_register_pharmacy
        Author: Vivek Kasala
        Description: Executes end-to-end-test flow for the Regsiter Pharmacy page:
                    1) Clicks on 'Blogs'
                    2) Scroll and Clicks on 'Register Pharmacy'            
        Return Type: None
        Parameters: None
        """  
        self.click_blog()
        self.scroll_and_click_on_reg_pharmacy()