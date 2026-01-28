from behave import given,when,then
from selenium.webdriver.common.by import By
from time import sleep
@given(u'I open the website')
def step_impl(context):
    context.driver.get("https://www.flipkart.com/")
    context.helper.clickElement((By.XPATH,"//div[@class='q7ywiQ']/child::span"))


@when(u'I pass the input as "{product_name}" and search')
def step_impl(context,product_name):
    sleep(2)
    context.helper.clickElement((By.CSS_SELECTOR,"input[name='q']"))
    sleep(1)
    context.helper.sendKeys((By.CSS_SELECTOR,"input[name='q']"),product_name)
    sleep(1)


@then(u'I get results')
def step_impl(context):
    pass

