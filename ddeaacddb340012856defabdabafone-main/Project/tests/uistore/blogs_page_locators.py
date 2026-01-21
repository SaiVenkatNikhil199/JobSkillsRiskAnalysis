from selenium.webdriver.common.by import By 
class BlogsPageLocators:
    blog=(By.XPATH,"//div[@id='/blog']")

    

    full_name=(By.XPATH,"//input[@placeholder='Enter your full name']")
    mobile=(By.XPATH,"//input[@placeholder='Enter your mobile number']")
    otp=(By.XPATH,"//input[@placeholder='Enter your OTP']")
    submit=(By.XPATH,"//span[text()='Submit ']")
    homepage=(By.XPATH,"//a[@class='header_logo']")
