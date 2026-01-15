import selenium
from selenium.webdriver import ChromeOptions, Remote
from selenium.webdriver.common.by import By 
from time import sleep

def setUpDriver():
    driver = Remote(command_executor="http://localhost:4444",options=ChromeOptions())
    driver.maximize_window()

    driver.get("https://testautomationpractice.blogspot.com/")

    name = driver.find_element(By.XPATH,"//input[@id='name']")

    name.send_keys("sai")

    sleep(1)
    radio_button = driver.find_element(By.XPATH,"//label[text()='Male']")

    driver.execute_script("arguments[0].scrollIntoView(true)",radio_button)

    radio_button.click()

    print(radio_button.text)
    
    radio_button.get_attribute('')

    driver.execute_script("window.scrollTo(0,500)")

    sleep(1)

    driver.execute_script("window.scrollBy(0,700)")

    sleep(1)

    print(type(name))

setUpDriver()