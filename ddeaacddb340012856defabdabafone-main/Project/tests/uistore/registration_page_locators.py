from selenium.webdriver.common.by import By
 
class RegisterationPageLocators:
 
    name_field = (By.XPATH,"//input[contains(@placeholder,'name')]")
    mobile_no_field = (By.XPATH,"//input[contains(@placeholder,'mobile')]")
    submit_button = (By.XPATH,"//div[contains(@class,'0 m-')]")
    otp_text=(By.XPATH,"//div[contains(text(),'Please input your OTP')]")