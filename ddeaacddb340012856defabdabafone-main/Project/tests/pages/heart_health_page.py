
from utilities.webDriverHelper import WebDriverHelper
from utilities.excel_reader import ExcelReader
from tests.uistore.hearthealth_page_locators import HeartHealthPageLocators
from utilities.screenshots import Screenshot
from utilities.config_reader import ConfigReader
from time import sleep
class HeartHealthPage:
 
    def __init__(self,driver,logger):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Initializes the HeartHealthPage object with WebDriver, logger, a WebDriverHelper instance and ExcelReader for test data.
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
 
    def send_value_min_value(self):
        """
        Method name: send_value_min_value
        Author: Vivek Kasala
        Description: Clicks on the minimum value field on heart health page, reads the input from Excel Sheet and enters it in field.
        Return Type: None
        Parameters: None
        """  
        try:
            self.helper.clickElement(HeartHealthPageLocators.min_val)
            value = self.excel_reader.get_cell("Sheet1",1,3)
            self.helper.sendKeys(HeartHealthPageLocators.min_val,value)
            self.logger.info("send minimum value as 250")
        except Exception as e:
            self.logger.error("Could not send minimum value as 250")
            Screenshot.take_screenshot(self.driver,"send_value_min_value_error")
 
    def verifyText_Heart_Health(self):
        """
        Method name: verifyText_Heart_Health
        Author: Vivek Kasala
        Description: It verifies whether the actual value found using locator matches with the expected one.
        Return type: None
        Parameters:  None
        """
 
        try:
            sleep(2)
            actual=self.driver.find_element(*HeartHealthPageLocators.heart_health_text).text
            expected="Heart Health"
            assert actual in expected
            self.logger.info("Hearth Health text verified")
 
        except Exception as e:
            self.logger.error("Could not verified the Hearth Health text")
            Screenshot.take_screenshot(self.driver,"verifyText_Heart_Health_error")
            print(f"Error: {e}")
   
    def test_case_hearthealth(self):
        """
        Method name: test_case_hearthealth
        Author: Vivek Kasala
        Description: Executes end-to-end-test flow for the Regsiter Pharmacy page:
                    1) Send min value in min value field from Excel file
                    2) Verifies text as 'Heart Health'          
        Return Type: None
        Parameters: None
        """  
        self.send_value_min_value()
        self.verifyText_Heart_Health()