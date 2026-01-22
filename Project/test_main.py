# # inventory = {}

# # class ProductNotFoundException(Exception):
# #     pass

# # def add_product(product_id,name,category,price,quantity,discount):
# #     try:
# #         if product_id in inventory:
# #             raise ProductNotFoundException(f"Cannot add: Product ID {product_id} already exists.")
# #         inventory[product_id] = {
# #             'name' : name,
# #             'category' : category,
# #             'price' : price,
# #             'quantity' : quantity,
# #             'discount' : discount
# #         }
# #         print(f"Inventory updated: {product_id} | {name} | {category} | {price} | {quantity} units | {discount}% discount")
# #     except ProductNotFoundException as e:
# #         print(e)


# # def view_inventory():
# #     try :
# #         if not inventory:
# #             raise ProductNotFoundException("Inventory is empty.")
# #         print("Current Inventory")
# #         totalInventory = 0
# #         for id,details in inventory.items():
# #             print(f"{id} | {details['name']} | {details['category']} | {details['price']} | {details['quantity']} units | {details['discount']}% discount | Total: {round(details['price']*details['quantity']*(1-(details['discount']/100)),2)}")
# #             totalInventory += round(details['price']*details['quantity']*(1-(details['discount']/100)),2)
# #         print(f"Total Inventory Value: {totalInventory}")
# #     except ProductNotFoundException as e:
# #         print(e)

# # def update_product(product_id,name,category,price,quantity,discount):
# #     try :
# #         if product_id not in inventory:
# #             # return f"Error: Product ID '{product_id}' does not exist."
# #             raise ProductNotFoundException(f"Error: Product ID '{product_id}' does not exist.")
# #         inventory[product_id]['name'] = name
# #         inventory[product_id]['category'] = category
# #         inventory[product_id]['price'] = price
# #         inventory[product_id]['quantity'] = quantity
# #         inventory[product_id]['discount'] = discount
# #         print(f"Updated: {product_id} -> {name} | {category} | {price} | {quantity} units | {discount}% discount")
# #     except ProductNotFoundException as e :
# #         print(e)

# # def delete_product(product_id):
# #     try :
# #         if product_id not in inventory:
# #             # return f"Error: Product ID '{product_id}' does not exist."
# #             raise ProductNotFoundException(f"Error: Product ID '{product_id}' not found.")
# #         del inventory[product_id]
# #         print(f"Removed product: {product_id}")
# #     except ProductNotFoundException as e:
# #         print(e)

# # def main():
# #         while True:
# #             item = input().split()
# #             if item[0] == '1':
# #                 id = str(item[1])
# #                 name = str(item[2])
# #                 cat = str(item[3])
# #                 price = float(item[4])
# #                 quantity = int(item[5])
# #                 discount = int(item[6])
# #                 add_product(id,name,cat,price,quantity,discount)
# #             elif item[0] == '2':
# #                 view_inventory()
# #             elif item[0] == '3':
# #                 id = str(item[1])
# #                 name = str(item[2])
# #                 cat = str(item[3])
# #                 price = float(item[4])
# #                 quantity = int(item[5])
# #                 discount = int(item[6])
# #                 print(update_product(id,name,cat,price,quantity,discount))
# #             elif item[0] == '4':
# #                 id = str(item[1])
# #                 print(delete_product(id))
# #             elif item[0] == 'exit':
# #                 print("Inventory Management Closed")
# #                 break

# # if __name__ == "__main__":
# #     main()


# def main():
#     # while True:

#     #     val = input()

#     #     if val == '1':
#     #         print('1')

#     #     elif val == '2':
#     #         print('2')

#     #     elif val == 'exit':
#     #         break

#     for i in range(100000000):
#         val = input()

#         if val == '1':
#             print('1')

#         elif val == '2':
#             print('2')

#         elif val == 'exit':
#             break


# if __name__ == '__main__':
#     main()
from selenium.webdriver import ChromeOptions, Remote
from selenium.webdriver.common.by import By
from time import sleep
import pytest 

@pytest.fixture
def setUp():
    driver = Remote(command_executor="http://localhost:4444",options=ChromeOptions())
    driver.maximize_window()

    driver.get("https://www.google.com")
    yield driver

    driver.quit()

def test_sample(setUp):
    driver = setUp

    field = driver.find_element(By.NAME,"q")

    field.click()
    field.send_keys("sdfghjkl")
    sleep(4)

