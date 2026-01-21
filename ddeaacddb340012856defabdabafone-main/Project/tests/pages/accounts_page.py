from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from utilities.excel_reader import ExcelReader
from tests.uistore.accounts_page_locators import AccountsPageLocators
from utilities.config_reader import ConfigReader
from time import sleep
class AccountsPage:
   
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the AccountsPage object with WebDriver, logger, a WebDriverHelper instance and ExcelReader for test data.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
        self.reader = ConfigReader()
        self.excel_reader = ExcelReader("/home/coder/project/workspace/Project/testdata/data.xlsx")
        path_of_excel=self.reader.get_data('path','excel_path')
        self.reader=ExcelReader(path_of_excel)
   
    def click_on_accounts_orders(self):
        """
        Method name: click_on_accounts_orders
        Author: Vivek Kasala
        Description: Clicks on the 'Accounts & Orders' sections using the page locator.
        Return Type: None
        Parameters: None
        """
        try:
            self.helper.clickElement(AccountsPageLocators.accounts_label)
            self.logger.info("click on accounts and orders")
        except Exception as e:
            self.logger.error("Could not click accounts and orders")
            Screenshot.take_screenshot(self.driver,"click_on_accounts_orders_error")
           
   
    def click_and_send_data_mobile_no(self):
        """
        Method name: click_and_send_data_mobile_no
        Author: Vivek Kasala
        Description: Clicks the mobile number field, reads the mobile number from Excel and inputs into field.
        Return Type: None
        Parameters: None
        """
        try:
            sleep(3)
            self.helper.clickElement(AccountsPageLocators.mobile_number_field)
            value = self.excel_reader.get_cell("Sheet1",1,1)
            self.helper.sendKeys(AccountsPageLocators.mobile_number_field,value)
            self.logger.info("send mobile number in mobile field")
        except Exception as e:
            self.logger.error("Could not send data in mobile number")
            Screenshot.take_screenshot(self.driver,"click_and_send_data_mobile_no_error")
           
   
    def click_and_send_data_referral_code(self):
        """
        Method name: click_and_send_data_referral_code
        Author: Vivek Kasala
        Description: Clicks the referral code area, reads the referral code from Excel and inputs into referral code field.
        Return Type: None
        Parameters: None
        """      
        try:
            self.helper.clickElement(AccountsPageLocators.referral_code)
            value = self.excel_reader.get_cell("Sheet1",1,2)
            self.helper.sendKeys(AccountsPageLocators.referral_code_field,value)
            self.logger.info("send referral code in referral code field")
        except Exception as e:
            self.logger.error("Could not send data in referral code")
            Screenshot.take_screenshot(self.driver,"click_and_send_data_referral_code_error")
           
   
    def click_on_submit(self):
        """
        Method name: click_on_submit
        Author: Vivek Kasala
        Description: Clicks the submit button for submit the form.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(AccountsPageLocators.submit_button)
            self.logger.info("click on submit button")
        except Exception as e:
            self.logger.error("Could not click on submit button")
            Screenshot.take_screenshot(self.driver,"click_on_submit_error")
           
 
    def click_on_terms(self):
        """
        Method name: click_on_terms
        Author: Vivek Kasala
        Description: Clicks on 'Terms & Condition' using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(AccountsPageLocators.terms_condition)
            self.logger.info("click on terms and conditions")
        except Exception as e:
            self.logger.error("Could not click on terms and condtions")
            Screenshot.take_screenshot(self.driver,"click_on_terms_error")
           
 
    def test_case_accounts(self):
        """
        Method name: test_case_accounts
        Author: Vivek Kasala
        Description: Executes end-to-end-test flow for the Accounts page:
                    1) Clicks on 'Accounts and Orders'
                    2) Inputs mobile number
                    3) Inputs referral code
                    4) Clicks on Submit
                    5) Clicks on Terms and Conditions
        Return Type: None
        Parameters: None
        """  
        self.click_on_accounts_orders()
        self.click_and_send_data_mobile_no()
        self.click_and_send_data_referral_code()
        self.click_on_submit()
        self.click_on_terms()