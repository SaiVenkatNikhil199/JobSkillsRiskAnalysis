
from utilities.screenshots import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from utilities.excel_reader import ExcelReader
from tests.uistore.registration_page_locators import RegisterationPageLocators
from utilities.config_reader import ConfigReader
 
class RegisterationPage:
 
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the RegisterationPage object with WebDriver, logger, a WebDriverHelper instance and ExcelReader for test data.
        Return Type: None
        Parameters: driver - Selenium WebDriver instance
                    logger - Logger instance for logging actions
        """
        self.driver = driver
        self.helper = WebDriverHelper(self.driver)
        self.logger = logger
        self.reader = ConfigReader()
        path_of_excel=self.reader.get_data('path','excel_path')
        # self.reader=ExcelReader("/home/coder/project/workspace/Project/testdata/data.xlsx")
        self.excel_reader=ExcelReader(path_of_excel)
 
    def send_data_in_name(self):
        """
        Method name: send_data_in_name
        Author: Vivek Kasala
        Description: Clicks the name field, reads the name from Excel and inputs into name field.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(RegisterationPageLocators.name_field)
            value = self.excel_reader.get_cell("Sheet1",2,1)
            self.logger.info(f"Name from excel:{value}")
            self.helper.sendKeys(RegisterationPageLocators.name_field,value)
            self.logger.info("send value in name field")
        except Exception as e:
            self.logger.error("Could not send value in name field")
            Screenshot.take_screenshot(self.driver,"send_data_in_name_error")
 
 
    def send_data_in_mob_no(self):
        """
        Method name: send_data_in_mob_no
        Author: Vivek Kasala
        Description: Clicks the mobile number field, reads the mobile number from Excel and inputs into mobile number field.
        Return Type: None
        Parameters: None
        """  
        try:
            self.driver.find_element(*RegisterationPageLocators.mobile_no_field).clear()
            value = self.excel_reader.get_cell("Sheet1",2,2)
            self.helper.sendKeys(RegisterationPageLocators.mobile_no_field,value)
            self.logger.info("send value in mobile number field")
        except Exception as e:
            self.logger.error("Could not send value in mobile number field")
            Screenshot.take_screenshot(self.driver,"send_data_in_mob_no_error")
            raise e
 
    def click_on_submit_button(self):
        """
        Method name: send_data_in_mob_no
        Author: Vivek Kasala
        Description: Clicks the 'Submit' button on registration page using locator page.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(RegisterationPageLocators.submit_button)
            self.logger.info("click on submit button")
        except Exception as e:
            self.logger.error("Could not click on submit button")
            Screenshot.take_screenshot(self.driver,"click_on_submit_button_error")
            raise e
 
    def verify_error_msg_otp(self):
        """
        Method name: verify_error_msg_otp
        Author: Vivek Kasala
        Description: It verifies whether the actual value found using locator matches with the expected one.
        Return type: None
        Parameters:  None
        """
        verify_otp=self.driver.find_element(*RegisterationPageLocators.otp_text).text
        self.logger.info(verify_otp)
        try:
            verify_otp=self.driver.find_element(*RegisterationPageLocators.otp_text).text
            self.logger.info(verify_otp)
            assert verify_otp in "Please input your OTP!"
            self.logger.info("Please input your OTP! text verified.")
       
        except Exception as e:
            self.logger.error("Could not verified Please input your OTP! text")
            Screenshot.take_screenshot(self.driver,"verify_error_msg_otp_error")
            print(f"Error: {e}")
 
    def test_case_registration(self):
        """
        Method name: test_case_registration
        Author: Vivek Kasala
        Description: Executes end-to-end-test flow for the Registration page:
                    1) Inputs name
                    2) Inputs mobile number
                    3) Clicks on Submit button
                    4) Verifies Text of "Please input your OTP!
        Return Type: None
        Parameters: None
        """  
        self.send_data_in_name()
        self.send_data_in_mob_no()
        self.click_on_submit_button()
        self.verify_error_msg_otp()