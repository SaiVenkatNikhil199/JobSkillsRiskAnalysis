# from selenium.webdriver.common.by import By 
# class RegisterPageLocator:
#     reg_pharmacy=(By.XPATH,"//a[@href='/pharmacy-register']")
    
from selenium.webdriver.common.by import By
 
class RegisterPharmacyPageLocators:
 
    arrow_button = (By.XPATH,"//button[contains(@class,'horizontal-scroll')]")
    blogs_label = (By.XPATH,"//p[text()='Blogs']")
    register_pharmacy_label = (By.XPATH,"//a[contains(@href,'/p')]/div[contains(text(),'Register the')]")
    footer = (By.TAG_NAME,"footer")