# from selenium.webdriver.common.by import By 
# class HeartHealthPageLocator:
#     mini=(By.XPATH,"//input[@id='label-min']")
#     # homepage=(By.XPATH,"//a[@class='header_logo']")
from selenium.webdriver.common.by import By
 
class HeartHealthPageLocators:
 
    min_val = (By.ID,"label-min")
    heart_health_text=(By.XPATH,"//span[text()='Heart Health']")
 