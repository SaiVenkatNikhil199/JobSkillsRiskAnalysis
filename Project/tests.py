import unittest

from main import add_product, view_inventory, update_product, delete_product, inventory, ProductNotFoundException
 
class TestInventorySystem(unittest.TestCase):
 
    def setUp(self):

        inventory.clear()
 
    def test_add_product(self):

        add_product("101", "Bag", "Utility", 2.99, 4, 10)

        self.assertIn("101", inventory)

        self.assertEqual(inventory["101"]["name"], "Bag")
 
    def test_add_existing_product(self):

        add_product("101", "Bag", "Utility", 2.99, 4, 10)

        add_product("101", "DuplicateBag", "Utility", 3.99, 2, 5)

        self.assertEqual(inventory["101"]["name"], "Bag")  # Should not update
 
    def test_update_product(self):

        add_product("101", "Bag", "Utility", 2.99, 4, 10)

        update_product("101", "TravelBag", "Utility", 5.50, 3, 5)

        self.assertEqual(inventory["101"]["name"], "TravelBag")

        self.assertEqual(inventory["101"]["price"], 5.50)
 
    def test_update_nonexistent_product(self):

        with self.assertRaises(ProductNotFoundException):

            update_product("999", "Ghost", "Utility", 10, 1, 0)
 
    def test_delete_product(self):

        add_product("101", "Bag", "Utility", 2.99, 4, 10)

        delete_product("101")

        self.assertNotIn("101", inventory)
 
    def test_delete_nonexistent_product(self):

        with self.assertRaises(ProductNotFoundException):

            delete_product("999")
 
if __name__ == "__main__":

    unittest.main()