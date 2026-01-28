from selenium.webdriver.common.by import By
from behave import given,when,then
@given(u'I lanch the browser')
def step_impl(context):
    context.driver.get("https://www.flipkart.com/")


@when(u'I pass the input as {invalid_data} and search')
def step_impl(context,invalid_data):
    context.helper.clickElement((By.XPATH,"input[name='q']"))
    context.helper.sendKeys((By.XPATH,"input[name='q']"),invalid_data)


@then(u'I get error page')
def step_impl(context):
    pass