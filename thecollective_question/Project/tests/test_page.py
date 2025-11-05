import pytest
from selenium.webdriver.common.by import By

# from thecollective_question.Project.base import BaseTest

# from thecollective_question.Project.base import BaseTest
# from '../../Project/base.py' import BaseTest 
# from '../../Project/base' import BaseTest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'utilities')))
from base import BaseTest
from time import sleep

class Test_Page(BaseTest):
    def setUp(self):
        url = 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/login'
        self.driver = self.setUpDriver()
        self.driver.get(url)
        sleep(7)
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    @pytest.mark.smoke
    def test_method_name(self):
        # //Write your methods here
        try:
            username = self.driver.find_element(By.XPATH,"//input[@name='username']")
            username.click()
            username.send_keys("Admin")

            password = self.driver.find_element(By.XPATH,"//input[@name='password']")
            password.click()
            password.send_keys("admin123")

            button = self.driver.find_element(By.XPATH,"//button[text()=' Login ']")
            button.click()

        except Exception as e:
            print(e)
