# import traceback
# from selenium import webdriver
# from selenium.common import WebDriverException
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait
# from time import sleep
# from utilities.eventHandler import EventHandler
# class WebDriverHelper:

#     def __init__(self,driver):
#         '''
#         Method Name : __init__
#         Author Name : Vivek Kasala
#         Description : Initializes WebDriverHelper with driver.
#         Return Type : None
#         Parameters : driver - Selenium WebDriver instance
                     
#         '''
#         self.driver=driver
#     def clickElement(self,locator):
#         '''
#         Method Name : clickElement
#         Author Name : Vivek Kasala
#         Description : Clicks on the element.
#         Return Type : None
#         Parameters : locator
#         '''
#         try:
#             element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator))
#             element.click()
#         except WebDriverException as e:
#             print(e)
#             raise Exception("Error in"+str(e))
#     def sendKeys(self,locator,text):
#         '''
#         Method Name : sendKeys
#         Author Name : Vivek Kasala
#         Description : Sends data to element.
#         Return Type : None
#         Parameters : locator,text
#         '''
#         try:
#             element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator))

#             element.send_keys(text)
#         except WebDriverException as e:
#             traceback.print_exc()
#             raise Exception("Error in"+str(e))
#     def hoverOneElement(self,locator):
#         '''
#         Method Name : hoverOneElement
#         Author Name : Vivek Kasala
#         Description : Hover on the element.
#         Return Type : None
#         Parameters : locator
#         '''
#         try:
#             element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator))
#             ActionChains(self.driver).move_to_element(element).perform()
#             eh=EventHandler()
#             # eh.log_hover(element)
#         except WebDriverException as e:
#             traceback.print_exc()
#             raise Exception("Error in"+str(e))

#     def switch_to_new_window(self):
#         '''
#         Method Name : switch_to_new_window
#         Author Name : Vivek Kasala
#         Description : switch to new window.
#         Return Type : None
#         Parameters : None
#         '''
#         try:
#             all_win=self.driver.window_handles
#             new_win=all_win[-1]
#             self.driver.switch_to.window(new_win)
#         except Exception as e:
#             print(f'An Error occured: {e}')
#     def js_scroll(self,locator):
#         '''
#         Method Name : js_scroll
#         Author Name : Vivek Kasala
#         Description : scrolls to the element.
#         Return Type : None
#         Parameters : locator
#         '''
#         try:
#             sleep(2)
#             self.driver.execute_script("arguments[0].scrollIntoView(true);",locator)
#         except Exception as e:
#             print(f'An Error occured: {e}')
#     def send_text_enter(self,locator,text):
#         '''
#         Method Name : send_text_enter
#         Author Name : Vivek Kasala
#         Description : sends data on the element and clciks it.
#         Return Type : None
#         Parameters : locator,text
#         '''
#         try:
#             element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator))
#             element.send_keys(text)
#             element.send_keys(Keys.ENTER)
#         except Exception as e:
#             print(f'An Error occured: {e}')
import traceback
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException
from utilities.eventHandler import EventHandler
 
class WebDriverHelper:
 
    def __init__(self,driver):
        """
        Method name: __init__
        Author: Vivek Kasala
        Description: Intializes the WebDriverHelper with a Selenium WebDriver instance.
        Return Type: None
        Parameters: driver - The selenium webdriver instance to be used for all operations.
        """  
        self.driver = driver
   
    def clickElement(self,locator):
        """
        Method name: clickElement
        Author: Vivek Kasala
        Description: Waits until the element located by the given locator is visible then clicks it.
        Return Type: None
        Parameters: locator - A locator tuple (By,value) used by selenium to find element.
        """  
        try:
            element = WebDriverWait(self.driver,10).until(
                EC.visibility_of_element_located(locator))
            element.click()
        except WebDriverException as e:
            print(e)
            raise Exception("Error in "+str(e))
 
    def sendKeys(self,locator,text):
        """
        Method name: sendKeys
        Author: Vivek Kasala
        Description: Waits until the element located by the given locator is visible then sends text to it.
        Return Type: None
        Parameters: locator - A locator tuple (By,value) used by selenium to find element.
                    text - The text to input into the element.
        """  
        try:
            element = WebDriverWait(self.driver,10).until(
                EC.visibility_of_element_located(locator))
            element.send_keys(text)
        except WebDriverException as e:
            traceback.print_exc()
            raise Exception("Error in"+str(e))
 
    def hoverOneElement(self,locator):
        """
        Method name: hoverOneElement
        Author: Vivek Kasala
        Description: Moves the mouse to the element specified by the locator using ActionChains.
        Return Type: None
        Parameters: locator - A locator tuple (By,value) used by selenium to find element.
        """  
        try:
            element = WebDriverWait(self.driver,10).until(
                EC.visibility_of_element_located(locator))
            ActionChains(self.driver).move_to_element(element).perform()
   
        except WebDriverException as e:
            traceback.print_exc()
            raise Exception("Error in"+str(e))
 
    def js_scroll(self,locator):
        """
        Method name: js_scroll
        Author: Vivek Kasala
        Description: Scrolls the page to bring the located element into view using JavaScript 'scrollIntoView()'.
        Return Type: None
        Parameters: locator - A locator tuple (By,value) used by selenium to find element.
        """
        try:
            element = WebDriverWait(self.driver,10).until(
                EC.visibility_of_element_located(locator))
            self.driver.execute_script(
                "arguments[0].scrollIntoView();",element)
        except Exception as e:
            print(f'An Error occured: {e}')
 
 
    def switch_to_new_window(self):
        """
        Method name: switch_to_new_window
        Author: Vivek Kasala
        Description: Switches the webdriver context to the most recently opened browser window.
        Return Type: None
        Parameters: None
        """
        try:
            all_win = self.driver.window_handles
            new_win = all_win[-1]
            self.driver.switch_to.window(new_win)
        except Exception as e:
            print(f'An Error occured: {e}')
 