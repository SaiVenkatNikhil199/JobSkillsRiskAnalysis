import selenium
from selenium.webdriver import ChromeOptions, Remote 
def setUpDriver():
    driver = Remote(command_executor="http://localhost:4444",options=ChromeOptions())
    driver