from selenium.webdriver.common.by import By
from behave import given,when,then
from time import sleep
@given(u'I lanch the browser')
def step_impl(context):
    context.driver.get("https://www.flipkart.com/")
    context.helper.clickElement((By.XPATH,"//div[@class='q7ywiQ']/child::span"))

# @when(u'I pass the input as "{invalid_data}" and search')
# def step_impl(context,invalid_data):

@when(u'I enter the text as "{invalid_data}" and perform search functionality')
def step_impl(context,invalid_data):
    sleep(2)
    context.helper.clickElement((By.CSS_SELECTOR,"input[name='q']"))
    sleep(1)
    context.helper.sendKeys((By.CSS_SELECTOR,"input[name='q']"),invalid_data)
    sleep(1)
    # pass


@then(u'I get error page')
def step_impl(context):
    pass