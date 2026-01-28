from selenium.webdriver.chrome.options import Options
import unittest
from selenium.webdriver import EdgeOptions, Remote
from time import sleep 

def setUp():
    options = Options()
    options2 = EdgeOptions()
    options2.set_capability("browserName","MicrosoftEdge")
    driver = Remote(
        command_executor="http://localhost:4444/wd/hub",
        options=options2
    )
    driver.maximize_window()
    driver.get("https://www.zomato.com/") 

    sleep(3)
    driver.quit()

setUp()
