# from selenium.webdriver.common.by import By 
# class LabPageLocator:
#     lab_test=(By.XPATH,"//p[text()='Lab Test']")
#     heart_health=(By.XPATH,"//span[text()='Heart Health']")
#     mini=(By.XPATH,"//input[@id='label-min']")
#     homepage=(By.XPATH,"//a[@class='header_logo']")
from selenium.webdriver.common.by import By
 
class LabTestPageLocators:
   
    lab_test_label = (By.XPATH,"//p[text()='Lab Test']")
    heart_health_label = (By.XPATH,"//span[text()='Heart Health']")