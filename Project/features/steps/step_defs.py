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


@given(u'I automate')
def step_impl(context):
    # --- Begin setup (formerly setUp method) ---
    url = "https://www.thecollective.in/"
    context.driver.get(url)
    context.wait = WebDriverWait(context.driver, 20)
    context.helper = WebDriverHelper(context.driver)
    context.logger = configure_logger()
    context.driver.refresh()
    context.actions = ActionChains(context.driver)
    
    # --- End setup ---

    # --- Begin former test_method1 ---
    context.helper.hoverOneElement((By.XPATH, "(//a[text()='Watches'])[3]"))
    sleep(3)

    context.helper.clickElement((By.XPATH, "//a[text()='Longines']"))
    sleep(3)

    context.helper.switch_to_new_window()
    context.helper.clickElement((By.XPATH, "//p[text()='Price']"))
    sleep(3)

    minPrice = (By.XPATH, "//input[@id='priceSliderMin']")
    context.helper.clearSendKeys(minPrice, "100000")

    context.helper.clickElement((By.XPATH, "//button[text()='Apply']"))
    sleep(10)

    all_watches = context.wait.until(
        EC.presence_of_all_elements_located((By.XPATH, "//span[@class='PlpProductCard_productCurrency__lXMrJ']/following-sibling::span"))
    )

    for watch in all_watches:
        if watch.text == '2,21,000':
            context.driver.execute_script("arguments[0].click();", watch)
            context.helper.switch_to_new_window()
            Screenshot.capture_screenshot(context.driver, "selected_product")
            sleep(5)
            break

    sleep(10)
    # --- End former test_method1 ---

    # --- Begin former test_method2 ---
    sleep(2)
    context.helper.hoverOneElement((By.XPATH, "(//a[text()='Shoes'])[3]"))
    sleep(2)

    context.helper.clickElement((By.XPATH, "//a[text()='adidas Originals']"))
    sleep(5)

    context.helper.clickElement((By.XPATH, "(//div[@data-index='0'])[1]"))
    context.helper.switch_to_new_window()

    context.helper.clickElement((By.XPATH, "//p[text()='8']"))
    context.helper.clickElement((By.XPATH, "//p[text()='Buy Now']"))

    sleep(2)
    # --- End former test_method2 ---

    # --- Begin former test_method3 ---
    sleep(5)
    privacy_policy = (By.XPATH, "//a[text()='Privacy Policy']")
    context.helper.js_scroll(privacy_policy)
    sleep(5)

    context.helper.clickElement(privacy_policy)
    context.helper.js_scroll((By.XPATH, "//a[text()='Loyalty Terms & Conditions']"))
    context.helper.clickElement((By.XPATH, "//a[text()='Loyalty Terms & Conditions']"))

    context.driver.back()
    context.helper.js_scroll((By.XPATH, "(//a[@title='Store Locator'])[1]"))
    context.helper.clickElement((By.XPATH, "(//a[@title='Store Locator'])[1]"))

    sleep(5)
    Screenshot.capture_screenshot(context.driver, "store_locator")