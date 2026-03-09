books = []


class BookPriceInvalidError(Exception):
    pass


def add_book(book_id, title, author, price):

    for book in books:
        if book["book_id"] == book_id:
            print("Book already exists")
            return

    if price <= 0:
        raise BookPriceInvalidError("Invalid Price")

    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "price": price
    })

    print(f"Book : {title} added successfully")


def update_book_price(book_id, new_price):

    for book in books:
        if book["book_id"] == book_id:
            old = book["price"]
            book["price"] = new_price
            print(f"Price updated from {old} to {new_price}")
            return

    print(f"Book with ID {book_id} does not exist")


# def delete_book(book_id):

#     for book in books:
#         if book["book_id"] == book_id:
#             books.remove(book)
#             print(f"Book with ID {book_id} deleted successfully")
#             return

#     print(f"Book with ID {book_id} does not exist")


# def view_all_books():

#     if not books:
#         print("No books available")
#         return

#     for book in books:
#         print(
#             f"{{BookID : {book['book_id']}, Title : {book['title']}, Author : {book['author']}, Price : {book['price']}}}"
#         )


# def view_books_by_price(min_price):

#     result = [book["title"] for book in books if book["price"] >= min_price]

#     if result:
#         print(f"Books costing >= {min_price} : {result}")
#     else:
#         print("No books found")


def parse_book_input(user_input):

    parts = user_input.split()

    option = int(parts[0])
    book_id = int(parts[1])
    price = float(parts[-1])

    title_author = parts[2:-1]

    mid = len(title_author) // 2
    title = " ".join(title_author[:mid])
    author = " ".join(title_author[mid:])

    return option, book_id, title, author, price


def display_menu():

    print("\nBook Inventory System")
    print("1 Add Book")
    print("2 Update Book Price")
    print("3 Delete Book")
    print("4 View All Books")
    print("5 View Books by Price")
    print("6 Exit")


def main():

    while True:

        display_menu()

        option = int(input("Enter option: "))

        if option == 1:

            user_input = input("Enter input (1 book_id title author price): ")

            try:
                _, book_id, title, author, price = parse_book_input(user_input)
                add_book(book_id, title, author, price)
            except BookPriceInvalidError as e:
                print(e)

        elif option == 2:

            book_id = int(input("Enter book ID: "))
            new_price = float(input("Enter new price: "))
            update_book_price(book_id, new_price)

        elif option == 3:

            book_id = int(input("Enter book ID: "))
            delete_book(book_id)

        elif option == 4:

            view_all_books()

        elif option == 5:

            min_price = float(input("Enter minimum price: "))
            view_books_by_price(min_price)

        elif option == 6:

            print("Exiting program")
            break

        else:

            print("Invalid option")


if __name__ == "__main__":
    main()