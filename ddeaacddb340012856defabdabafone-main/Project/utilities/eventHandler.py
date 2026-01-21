import os
import logging

from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

class EventHandler(AbstractEventListener):

    def before_navigate_to(self, url, driver):
        
        '''
        Method Name : before_navigate_to
        Author Name : Vivek Kasala
        Description :  called before the webdriver has navigated to a new url.
        Return Type : None
        Parameters : url, driver
        '''
        try:
            logging.info("Before navigating to:", url)
        except Exception as e:
            logging.error(f"Error in before_navigate_to: {e}")

    def after_navigate_to(self, url, driver):
        
        '''
        Method Name : after_navigate_to
        Author Name : Vivek Kasala
        Description : called after the webdriver has navigated to a new url.
        Return Type : url, driver
        '''
        try:
            
            logging.info("After navigating to:", url)
        except Exception as e:
            logging.error(f"Error in after_navigate_to: {e}")

    # Implement other methods as needed
