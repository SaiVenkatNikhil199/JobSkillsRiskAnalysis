import pytest
from base import BaseTest
from utilities.webDriverHelper import WebDriverHelper
from selenium.webdriver.common.by import By
import time
class Test_Page(BaseTest):
    def setUp(self):
        url = 'https://www.beaverbrooks.co.uk/'
        self.driver = self.setUpDriver()
        self.driver.get(url)
        self.helper = WebDriverHelper(self.driver)
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    @pytest.mark.smoke
    def test_method_name(self):
        # //Write your methods here
        # self.driver.get("https://www.beaverbrooks.co.uk/info/returns")
        self.helper.clickElement((By.XPATH,"//button[text()='Allow cookies']"))
        self.driver.get("https://beaverbrooks.returns.international/")
        time.sleep(5)

        
        # self.helper.clickElement((By.XPATH,"//a[text()='returns portal']"))
        # self.driver.refresh()
        # time.sleep(5)

        # self.helper.clickElement((By.XPATH,"//button[text()='Proceed']"))


        # self.helper.js_scroll((By.XPATH,"//a[text()='Contact Us']"))
        # self.helper.clickElement((By.XPATH,"//a[text()='Contact Us']"))




