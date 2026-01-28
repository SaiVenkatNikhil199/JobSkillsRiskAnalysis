from behave import given,when,then
from selenium.webdriver.common.by import By
@given(u'I open the website')
def step_impl(context):
    context.driver.get("https://www.flipkart.com/")


@when(u'I pass the input as {product_name} and search')
def step_impl(context,product_name):
    context.helper.clickElement((By.XPATH,"input[name='q']"))
    context.helper.sendKeys((By.XPATH,"input[name='q']"),product_name)


@then(u'I get results')
def step_impl(context):
    pass

