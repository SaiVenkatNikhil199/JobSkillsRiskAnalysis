from selenium.webdriver.common.by import By
 
class AccountsPageLocators:
 
    accounts_label = (By.XPATH,"//div[contains(@class,'HeaderUserInfo')]")
    mobile_number_field = (By.CSS_SELECTOR,"input[placeholder='Enter number']")
    referral_code = (By.XPATH,"//span[contains(text(),'referral code')]")
    referral_code_field = (By.XPATH,"//input[contains(@placeholder,'code')]")
    submit_button = (By.XPATH,"//div[contains(@class,'arogga-btn primary large')]")
    terms_condition = (By.XPATH,"//a[contains(text(),'Terms')]")