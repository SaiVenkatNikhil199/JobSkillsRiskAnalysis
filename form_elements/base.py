import selenium
from selenium.webdriver import ChromeOptions, Remote
from selenium.webdriver.common.by import By 
from time import sleep
from selenium.webdriver.support.select import Select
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

    # driver.execute_script("window.scrollTo(0,500)")

    sleep(1)

    # driver.execute_script("window.scrollBy(0,700)")

    # sleep(1)

    print(type(name))

    days = driver.find_elements(By.XPATH,"//input[@type='checkbox' and @class='form-check-input']")

    print(type(days))

    for each_checkbox in days:
        if each_checkbox.get_attribute('value') == 'sunday':
            each_checkbox.click()

    dropdown = driver.find_element(By.XPATH,"//select[@id='country']")

    drop_down_elem = Select(dropdown)

    sleep(1)

    drop_down_elem.select_by_index(4)

    sleep(1)

    drop_down_elem.select_by_value('japan')
    
    sleep(1)

    drop_down_elem.select_by_visible_text("Brazil")

    


    
    


    sleep(2)

setUpDriver()