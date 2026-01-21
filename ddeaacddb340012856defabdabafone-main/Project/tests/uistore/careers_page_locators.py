from selenium.webdriver.common.by import By
 
class CareersPageLocators:
 
    arrow_button = (By.XPATH,"//button[contains(@class,'horizontal-scroll')]")
    careers_label = (By.XPATH,"//p[text()='Careers']")
 
from selenium.webdriver.common.by import By
 
class FirstProductFishOilLocators:
        first_product = (By.XPATH,"(//div[contains(@class,'outerdiv')]/div/div/div/div/div/a)[1]")
 
 
 
# from selenium.webdriver.common.by import By 
# class CareersPageLocator:
#     hello_user=(By.XPATH,"//div[contains(@class,'HeaderUserInfo')]")
#     phone=(By.XPATH,"//input[@id='phone']")
#     referral=(By.XPATH,"//span[contains(text(),'referral code')]")
#     referral_input=(By.XPATH,"//input[contains(@placeholder,'referral code')]")
#     send=(By.XPATH,"//div[contains(@class,'arogga-btn primary large')]")
#     terms=(By.XPATH,"//a[text()='Terms & Conditions']")
    
#     # homepage=(By.XPATH,"//a[@class='header_logo']")