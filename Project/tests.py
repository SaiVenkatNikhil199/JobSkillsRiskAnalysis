import pytest
import main
import runpy


# 1. Add book successfully
def test_add_book():
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)

    assert main.books == [
        {"book_id": 101, "title": "Python Basics", "author": "John Doe", "price": 499}
    ]


# 2. Prevent duplicate book
def test_duplicate_book(capsys):
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)
    main.add_book(101, "Python Basics", "John Doe", 499)

    output = capsys.readouterr().out.strip()
    assert "Book already exists" in output


# 3. Invalid price exception
def test_invalid_price():
    main.books.clear()

    with pytest.raises(main.BookPriceInvalidError):
        main.add_book(101, "Python Basics", "John Doe", -100)


# 4. Update book price
def test_update_book_price():
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)
    main.update_book_price(101, 599)

    assert main.books[0]["price"] == 599


# 5. Delete book
def test_delete_book():
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)
    main.delete_book(101)

    assert main.books == []


# 6. View all books
def test_view_all_books(capsys):
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)
    main.view_all_books()

    output = capsys.readouterr().out.strip()

    assert "{BookID : 101, Title : Python Basics, Author : John Doe, Price : 499}" in output


# 7. View books by price
def test_view_books_by_price(capsys):
    main.books.clear()

    main.add_book(101, "Python Basics", "John Doe", 499)
    main.add_book(102, "Advanced Python", "Jane Smith", 999)

    main.view_books_by_price(500)

    output = capsys.readouterr().out.strip()

    assert "['Advanced Python']" in output


# 8. Parse book input
def test_parse_book_input():

    option, book_id, title, author, price = main.parse_book_input(
        "1 101 Python Basics John Doe 499"
    )

    assert option == 1
    assert book_id == 101
    assert title == "Python Basics"
    assert author == "John Doe"
    assert price == 499


# 9. Program execution test
def test_program_add_book(monkeypatch, capsys):

    inputs = iter([
        "1",
        "1 101 Python Basics John Doe 499",
        "6"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out

    assert "Book : Python Basics added successfully" in output


# 10. Empty book list
def test_empty_book_list(capsys):

    main.books.clear()

    main.view_all_books()

    output = capsys.readouterr().out.strip()

    assert output == "No books available"