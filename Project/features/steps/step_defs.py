from behave import given
import pytest
from selenium.webdriver import ChromeOptions, Remote
from selenium.webdriver.common.by import By
from utilities.logger import configure_logger
# from base import BaseTest
import allure
from selenium.webdriver.common.action_chains import ActionChains
import unittest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.screenshot import Screenshot
from utilities.webDriverHelper import WebDriverHelper
from utilities.eventHandler import EventHandler
from selenium.webdriver.support.events import EventFiringWebDriver
from time import sleep


# @given(u'I automate')
# def step_impl(context):
#     # --- Begin setup (formerly setUp method) ---
#     url = "https://www.thecollective.in/"
#     context.driver.get(url)
#     sleep(10)
#     context.wait = WebDriverWait(context.driver, 20)
#     context.helper = WebDriverHelper(context.driver)
#     context.logger = configure_logger()
#     context.driver.refresh()
#     context.actions = ActionChains(context.driver)
    
#     # --- End setup ---

#     # --- Begin former test_method1 ---
#     context.helper.hoverOneElement((By.XPATH, "(//a[text()='Watches'])[3]"))
#     sleep(3)

#     context.helper.clickElement((By.XPATH, "//a[text()='Longines']"))
#     sleep(3)

#     context.helper.switch_to_new_window()
#     context.helper.clickElement((By.XPATH, "//p[text()='Price']"))
#     sleep(3)

#     minPrice = (By.XPATH, "//input[@id='priceSliderMin']")
#     context.helper.clearSendKeys(minPrice, "100000")

#     context.helper.clickElement((By.XPATH, "//button[text()='Apply']"))
#     sleep(10)

#     all_watches = context.wait.until(
#         EC.presence_of_all_elements_located((By.XPATH, "//span[@class='PlpProductCard_productCurrency__lXMrJ']/following-sibling::span"))
#     )

#     for watch in all_watches:
#         if watch.text == '2,21,000':
#             context.driver.execute_script("arguments[0].click();", watch)
#             context.helper.switch_to_new_window()
#             # Screenshot.capture_screenshot(context.driver, "selected_product")
#             sleep(5)
#             break

#     sleep(10)
#     # --- End former test_method1 ---

#     # --- Begin former test_method2 ---
#     sleep(2)
#     context.helper.hoverOneElement((By.XPATH, "(//a[text()='Shoes'])[3]"))
#     sleep(2)

#     context.helper.clickElement((By.XPATH, "//a[text()='adidas Originals']"))
#     sleep(5)

#     context.helper.clickElement((By.XPATH, "(//div[@data-index='0'])[1]"))
#     context.helper.switch_to_new_window()

#     context.helper.clickElement((By.XPATH, "//p[text()='8']"))
#     context.helper.clickElement((By.XPATH, "//p[text()='Buy Now']"))

#     sleep(2)
#     # --- End former test_method2 ---

#     # --- Begin former test_method3 ---
#     sleep(5)
#     privacy_policy = (By.XPATH, "//a[text()='Privacy Policy']")
#     context.helper.js_scroll(privacy_policy)
#     sleep(5)

#     context.helper.clickElement(privacy_policy)
#     context.helper.js_scroll((By.XPATH, "//a[text()='Loyalty Terms & Conditions']"))
#     context.helper.clickElement((By.XPATH, "//a[text()='Loyalty Terms & Conditions']"))

#     Screenshot.capture_screenshot(context.driver)



# import pytest
# from selenium.webdriver import ChromeOptions, Remote
# from selenium.webdriver.common.by import By
# from utilities.loggerhandler import configure_logger
# from base import BaseTest
# import allure
# from selenium.webdriver.common.action_chains import ActionChains
# import unittest
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from time import sleep
# from utilities.screenshot import Screenshot
# from utilities.webDriverHelper import WebDriverHelper
# from utilities.eventHandler import EventHandler
# from selenium.webdriver.support.events import EventFiringWebDriver



# class Test_Page(BaseTest):
#     def setUp(self):
#         url = "https://www.azafashions.com/"
#         self.driver = self.setUpDriver()
#         self.driver.get(url)
#         self.driver.maximize_window()
#         sleep(5)
#         self.helper = WebDriverHelper(self.driver)
#         self.logger = configure_logger()



#     def tearDown(self):
#         self.driver.quit()
    
#     @pytest.mark.smoke
#     def test_method1(self):
#         # weddings
#         weddings = self.driver.find_element(By.XPATH,"//span[text()='Wedding']")
#         actions = ActionChains(self.driver)
#         actions.move_to_element(weddings).perform()
#         sleep(2)



#         self.driver.refresh()



#         roka = self.driver.find_element(By.XPATH,"(//span[text()='Roka'])[1]")
#         roka.click()
#         self.logger.info("clicked on roka occasion")
#         sleep(2)
#         self.driver.refresh()



#         men_category = self.driver.find_element(By.XPATH,"(//label[text()='Men'])[1]")
#         men_category.click()
#         sleep(2)



#         all_men_label = self.driver.find_element(By.XPATH,"//label[text()='All Men']")
#         all_men_label.click()
#         sleep(2)



#         # click on the three options in designers under categories



#         amit_arora = self.driver.find_element(By.XPATH,"//label[text()='Amit Arora']")
#         actions.move_to_element(amit_arora).perform()
#         amit_arora.click()
#         sleep(2)



#         sanvir_singh = self.driver.find_element(By.XPATH,"//label[text()='Sanvir Singh']")
#         actions.move_to_element(sanvir_singh).perform()
#         sanvir_singh.click()
#         sleep(2)





#         sanvir_singh = self.driver.find_element(By.XPATH,"//label[text()='SHASHA GABA']")
#         actions.move_to_element(sanvir_singh).perform()
#         sanvir_singh.click()
#         sleep(2)



#         second_reuslt_product = self.driver.find_element(By.XPATH,"(//div[@data-test-id='plpCard'])[2]/a")
#         second_reuslt_product.click()
#         sleep(2)



#         l_size = self.driver.find_element(By.XPATH,"//div[text()='L']")
#         l_size.click()
#         sleep(2)



#         add_to_cart = self.driver.find_element(By.XPATH,"//span[text()='Add To Cart']")
#         add_to_cart.click()
#         sleep(2)



       



#     def test_method2(self):
#         editorials = self.driver.find_element(By.XPATH,"//a[text()='Aza Editorials']")
#         editorials.click()
#         sleep(2)



#         self.helper.switch_to_new_window()
#         sleep(2)
#         wait = WebDriverWait(self.driver,15)



#         name_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='hugeit_preview_textbox_35']")))
#         self.driver.execute_script("arguments[0].scrollIntoView(true);", name_field)
#         self.driver.execute_script("arguments[0].click();", name_field)
#         # name_field.click()
#         name_field.send_keys("john")
#         sleep(1)



#         # --- Email Field ---
#         email_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='hugeit_preview_textbox_34']")))
#         self.driver.execute_script("arguments[0].scrollIntoView(true);", email_field)
#         self.driver.execute_script("arguments[0].click();", email_field)
#         # email_field.click()
#         email_field.send_keys("john@email.com")
#         sleep(1)



#         # --- Message Field ---
#         message_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//textarea[@id='hugeit_preview_textbox_36']")))
#         self.driver.execute_script("arguments[0].scrollIntoView(true);", message_field)
#         # message_field.click()
#         self.driver.execute_script("arguments[0].click();", message_field)
#         message_field.send_keys("This is a sample feedback")
#         sleep(2)



#         submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='hugeit_preview_button__submit_37']")))
#         # submit_btn = self.driver.find_element(By.XPATH,"//button[@id='hugeit_preview_button__submit_37']")
#         self.driver.execute_script("arguments[0].click();", submit_btn)
#         # submit_btn.click()
#         sleep(3)



#         # success_msg_text = self.driver.find_element(By.XPATH,"//span[@class='huge_it_success_msg']/child::span")
#         # success_msg_text = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[@class='huge_it_success_msg']/child::span")))
#         # success_msg_text_final = success_msg_text.text.lower()
#         # self.assertIn("message is sent",success_msg_text_final)





#         gift_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='gift card']")))
#         self.driver.execute_script("arguments[0].scrollIntoView()",gift_card)
#         # gift_card.click()
#         self.driver.execute_script("arguments[0].click()",gift_card)
#         sleep(2)



#         self.helper.switch_to_new_window()
#         sleep(2)



#         url_text = self.driver.current_url
#         self.assertIn("/gift-cards",url_text)
#         sleep(2)



#         Screenshot.capture_screenshot(self.driver,"switched to gift card page")



#     def test_method_3(self):



#         wait = WebDriverWait(self.driver,15)



#         search_bar_before_input = wait.until(EC.element_to_be_clickable((By.XPATH,"(//input[@type='search'])")))
#         search_bar_before_input.click()



#         searchbar = wait.until(EC.element_to_be_clickable((By.XPATH,"(//input[@type='text'])[1]")))
#         # self.driver.execute_script("arguments[0].click()",searchbar)
#         searchbar.click()
#         sleep(2)
#         searchbar.send_keys("mens shirt")
#         sleep(2)
        
#         eight_product = wait.until(EC.element_to_be_clickable((By.XPATH,"(//div[@data-index='8']/descendant::a)[2]")))
#         self.driver.execute_script("arguments[0].scrollIntoView();",eight_product)



#         sleep(2)
#         # self.driver.execute_script("arguments[0].click()",eight_product)
#         eight_product.click()
#         sleep(2)



#         l_size = wait.until(EC.element_to_be_clickable((By.XPATH,"//div[text()='L']")))
#         self.driver.execute_script("arguments[0].click()",l_size)
#         # l_size.click()
#         sleep(2)



#         add_to_cart = self.driver.find_element(By.XPATH,"(//span[text()='Add To Cart'])[1]")
#         self.driver.execute_script("arguments[0].click()",add_to_cart)
#         # add_to_cart.click()
#         sleep(2)

@given(u'I Open browser')
def step_impl(context):
    url = "https://www.swarovski.com/en-IN/"
    context.driver.get(url)
    sleep(1)
    context.wait = WebDriverWait(context.driver, 20)
    context.helper = WebDriverHelper(context.driver)
    context.logger = configure_logger()
#     context.driver.refresh()
#     sleep(5)
    context.actions = ActionChains(context.driver)


@given(u'I as a user automate the page1')
def step_impl(context):
        watches = context.driver.find_element(By.XPATH,"(//span[text()='Jewelry'])[2]") 
        context.actions.move_to_element(watches).perform()
        sleep(5)
        # option = context.driver.find_element(By.XAPTH,"")
        context.helper.clickElement((By.XPATH,"(//span[text()='Necklaces'])[1]"))
        sleep(10)


        # weddings
        # weddings = context.driver.find_element(By.XPATH,"//span[text()='Wedding']")
        # actions = ActionChains(context.driver)
        # actions.move_to_element(weddings).perform()
        # sleep(2)

        # context.driver.refresh()

        # roka = context.driver.find_element(By.XPATH,"(//span[text()='Roka'])[1]")
        # roka.click()
        # context.logger.info("clicked on roka occasion")
        # sleep(2)
        # context.driver.refresh()

        # men_category = context.driver.find_element(By.XPATH,"(//label[text()='Men'])[1]")
        # men_category.click()
        # sleep(2)

        # all_men_label = context.driver.find_element(By.XPATH,"//label[text()='All Men']")
        # all_men_label.click()
        # sleep(2)

        # # click on the three options in designers under categories

        # amit_arora = context.driver.find_element(By.XPATH,"//label[text()='Amit Arora']")
        # actions.move_to_element(amit_arora).perform()
        # amit_arora.click()
        # sleep(2)

        # sanvir_singh = context.driver.find_element(By.XPATH,"//label[text()='Sanvir Singh']")
        # actions.move_to_element(sanvir_singh).perform()
        # sanvir_singh.click()
        # sleep(2)

        # sanvir_singh = context.driver.find_element(By.XPATH,"//label[text()='SHASHA GABA']")
        # actions.move_to_element(sanvir_singh).perform()
        # sanvir_singh.click()
        # sleep(2)

        # second_reuslt_product = context.driver.find_element(By.XPATH,"(//div[@data-test-id='plpCard'])[2]/a")
        # second_reuslt_product.click()
        # sleep(2)

        # l_size = context.driver.find_element(By.XPATH,"//div[text()='L']")
        # l_size.click()
        # sleep(2)

        # add_to_cart = context.driver.find_element(By.XPATH,"//span[text()='Add To Cart']")
        # add_to_cart.click()
        # sleep(2)
        # pass
    

# @given(u'I as a second user automate the page2')
# def step_impl(context):
        # editorials = context.driver.find_element(By.XPATH,"//a[text()='Aza Editorials']")
        # editorials.click()
        # sleep(2)

        # context.helper.switch_to_new_window()
        # sleep(2)
        # wait = WebDriverWait(context.driver,15)

        # name_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='hugeit_preview_textbox_35']")))
        # context.driver.execute_script("arguments[0].scrollIntoView(true);", name_field)
        # context.driver.execute_script("arguments[0].click();", name_field)
        # # name_field.click()
        # name_field.send_keys("john")
        # sleep(1)

        # --- Email Field ---
        # email_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='hugeit_preview_textbox_34']")))
        # context.driver.execute_script("arguments[0].scrollIntoView(true);", email_field)
        # context.driver.execute_script("arguments[0].click();", email_field)
        # # email_field.click()
        # email_field.send_keys("john@email.com")
        # sleep(1)

        # --- Message Field ---
        # message_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//textarea[@id='hugeit_preview_textbox_36']")))
        # context.driver.execute_script("arguments[0].scrollIntoView(true);", message_field)
        # # message_field.click()
        # context.driver.execute_script("arguments[0].click();", message_field)
        # message_field.send_keys("This is a sample feedback")
        # sleep(2)

        # submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='hugeit_preview_button__submit_37']")))
        # submit_btn = self.driver.find_element(By.XPATH,"//button[@id='hugeit_preview_button__submit_37']")
        # context.driver.execute_script("arguments[0].click();", submit_btn)
        # submit_btn.click()
        # sleep(3)

        # success_msg_text = self.driver.find_element(By.XPATH,"//span[@class='huge_it_success_msg']/child::span")
        # success_msg_text = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[@class='huge_it_success_msg']/child::span")))
        # success_msg_text_final = success_msg_text.text.lower()
        # self.assertIn("message is sent",success_msg_text_final)

        # gift_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='gift card']")))
        # context.driver.execute_script("arguments[0].scrollIntoView()",gift_card)
        # # gift_card.click()
        # context.driver.execute_script("arguments[0].click()",gift_card)
        # sleep(2)

        # context.helper.switch_to_new_window()
        # sleep(2)

        # url_text = context.driver.current_url
        # # context.assertIn("/gift-cards",url_text)
        # assert '/gift-cards' in url_text
        # sleep(2)

        # Screenshot.capture_screenshot(context.driver)
        # pass

    


# @given(u'I as a third user automate the page3')
# def step_impl(context):
        # wait = WebDriverWait(context.driver,15)

        # search_bar_before_input = wait.until(EC.element_to_be_clickable((By.XPATH,"(//input[@type='search'])")))
        # search_bar_before_input.click()

        # searchbar = wait.until(EC.element_to_be_clickable((By.XPATH,"(//input[@type='text'])[1]")))
        # # self.driver.execute_script("arguments[0].click()",searchbar)
        # searchbar.click()
        # sleep(2)
        # searchbar.send_keys("mens shirt")
        # sleep(2)
        
        # eight_product = wait.until(EC.element_to_be_clickable((By.XPATH,"(//div[@data-index='8']/descendant::a)[2]")))
        # context.driver.execute_script("arguments[0].scrollIntoView();",eight_product)

        # sleep(2)
        # # self.driver.execute_script("arguments[0].click()",eight_product)
        # eight_product.click()
        # sleep(2)

        # l_size = wait.until(EC.element_to_be_clickable((By.XPATH,"//div[text()='L']")))
        # context.driver.execute_script("arguments[0].click()",l_size)
        # # l_size.click()
        # sleep(2)

        # add_to_cart = context.driver.find_element(By.XPATH,"(//span[text()='Add To Cart'])[1]")
        # context.driver.execute_script("arguments[0].click()",add_to_cart)
        # # add_to_cart.click()
        # sleep(2)
        # pass