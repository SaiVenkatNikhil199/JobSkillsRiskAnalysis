# # Global list
# items = []


# # CREATE
# def add_item(value):
#     items.append(value)
#     print("Item added:", value)


# def insert_item(index, value):
#     if index < 0 or index > len(items):
#         print("Invalid index.")
#         return
#     items.insert(index, value)
#     print(f"Item inserted at {index}:", value)


# # READ
# def print_items():
#     print("Current List:", items)


# def traverse_items():
#     print("Items in the list:")
#     for x in items:
#         print(x)


# def size():
#     print("Size of list:", len(items))


# # UPDATE
# def update_item(index, new_value):
#     if index < 0 or index >= len(items):
#         print("Invalid index.")
#         return
#     items[index] = new_value
#     print(f"Updated index {index} to:", new_value)


# # DELETE
# def delete_item(value):
#     if value in items:
#         items.remove(value)
#         print("Item removed:", value)
#     else:
#         print("Value not found.")


# def delete_at(index):
#     if index < 0 or index >= len(items):
#         print("Invalid index.")
#         return
#     removed = items.pop(index)
#     print(f"Removed item at index {index}:", removed)


# # SEARCH
# def search_item(value):
#     if value in items:
#         print(f"Value {value} found at index:", items.index(value))
#     else:
#         print("Value not found.")


# # SORT
# def sort_items():
#     items.sort()
#     print("List sorted:", items)

# # ----------------------------------------
# # Example usage:
# # ----------------------------------------
# if __name__ == "__main__":
#     while(True):
#         option = int(input())
#         if option == 1:
#             item = int(input())
#             add_item(item)
#             # print(items)
#         elif option == 2:
#             index = int(input())
#             elem = int(input())
#             insert_item(index, elem)
#         elif option == 3:
#             print_items()
#         elif option == 4:
#             traverse_items()
#         elif option == 5:
#             index = int(input())
#             new_value = int(input())
#             update_item(index,new_value)
#         elif option == 6:
#             value = int(input())
#             delete_item(value)
#         elif option == 7:
#             value = int(input())
#             search_item(value)
#         elif option == 8:
#             size()
#         elif option == 9:
#             sort_items()


class Student:
    def __init__(self, name):
        self.name = name
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

def main():

    try:
        n = int(input())
        name = input()

        student = Student(name)

        for _ in range(n):
            mark = int(input())
            student.add_mark(mark)

        average = student.calculate_average()

        print(f"Student Name: {student.name}")
        print(f"Marks: {student.marks}")
        print(f"Average Marks: {average:.2f}")

    except ValueError:
        print("Invalid input! Please enter numeric values for marks and subject count.")

if __name__ == '__main__':
    main()

