import pytest
from base import BaseTest
from utilities.webDriverHelper import WebDriverHelper
from selenium.webdriver.common.by import By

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
        self.helper.clickElement((By.XPATH,"//button[text()='Allow cookies']"))

        self.helper.js_scroll((By.XPATH,"//a[text()='Contact Us']"))
        self.helper.clickElement((By.XPATH,"//a[text()='Contact Us']"))

        


