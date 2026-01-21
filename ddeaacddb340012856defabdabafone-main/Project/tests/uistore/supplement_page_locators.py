# from selenium.webdriver.common.by import By 
# class SupplementPageLocator:
#     supplement=(By.XPATH,"//a[text()='Supplement']")
#     digestive_probiotic=(By.XPATH,"(//a[text()='Digestive Probiotic '])[2]")
#     fish_oil=(By.XPATH,"//a[text()='Fish Oil']")
#     firstproduct=(By.XPATH,"//*[@id='main-content']/div/div/div/div/div[2]/div/div/div/div[1]/div/div/div[1]/a/div/img")
from selenium.webdriver.common.by import By
 
class SupplementPageLocators:
 
    supplement_label = (By.XPATH,"//a[text()='Supplement']")
    digestive_probiotic_label = (By.XPATH,"(//a[contains(text(),'Probiotic ')])[2]")
    fish_oil_label = (By.XPATH,"//a[text()='Fish Oil']")