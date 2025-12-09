# Global list
items = []


# CREATE
def add_item(value):
    items.append(value)
    print("Item added:", value)


def insert_item(index, value):
    if index < 0 or index > len(items):
        print("Invalid index.")
        return
    items.insert(index, value)
    print(f"Item inserted at {index}:", value)


# READ
def print_items():
    print("Current List:", items)


def traverse_items():
    print("Traversal:")
    for x in items:
        print(x)


def size():
    print("Size of list:", len(items))


# UPDATE
def update_item(index, new_value):
    if index < 0 or index >= len(items):
        print("Invalid index.")
        return
    items[index] = new_value
    print(f"Updated index {index} to:", new_value)


# DELETE
def delete_item(value):
    if value in items:
        items.remove(value)
        print("Item removed:", value)
    else:
        print("Value not found.")


def delete_at(index):
    if index < 0 or index >= len(items):
        print("Invalid index.")
        return
    removed = items.pop(index)
    print(f"Removed item at index {index}:", removed)


# SEARCH
def search_item(value):
    if value in items:
        print(f"Value {value} found at index:", items.index(value))
    else:
        print("Value not found.")


# SORT
def sort_items():
    items.sort()
    print("List sorted:", items)


# REVERSE
def reverse_items():
    items.reverse()
    print("List reversed:", items)


# CLEAR
def clear_items():
    items.clear()
    print("List cleared.")


# EXTRA
def sum_items():
    try:
        print("Sum:", sum(items))
    except TypeError:
        print("Cannot sum non-numeric values.")


def max_item():
    if items:
        print("Max:", max(items))
    else:
        print("List empty.")


def min_item():
    if items:
        print("Min:", min(items))
    else:
        print("List empty.")


# ----------------------------------------
# Example usage:
# ----------------------------------------
if __name__ == "__main__":
    while(True):
        option = int(input())
        if option == 1:
            item = int(input())
            add_item(item)
            print(items)
        elif option == 2:
            index = int(input())
            elem = int(input())
            insert_item(index, elem)
        elif option == 3:
            print_items()
        elif option == 4:
            traverse_items()
        elif option == 5:
            

    update_item(0, 5)
    print_items()

    delete_item(20)
    print_items()

    search_item(15)

    sort_items()
    reverse_items()

    size()
    
    sum_items()
    
    max_item()
    
    min_item()

    clear_items()
    
    print_items()
