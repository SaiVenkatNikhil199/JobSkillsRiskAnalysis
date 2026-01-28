from selenium.webdriver.chrome.options import Options
import unittest
from selenium.webdriver import ChromeOptions, EdgeOptions, Remote
from time import sleep 

def setUp():

    options2 = ChromeOptions()

    driver = Remote(
        command_executor="http://localhost:4444/wd/hub",
        options=options2
    )
    
    driver.maximize_window()
    driver.get("https://www.zomato.com/") 

    driver.set_window_size(300,1024)

    sleep(3)
    driver.quit()

setUp()
