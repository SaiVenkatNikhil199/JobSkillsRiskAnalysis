import pytest
import main


def setup_function():
    """Reset the items list before every test"""
    main.items.clear()


# 1. Dynamic ADD item
@pytest.mark.parametrize("value", [10, 100, "abc", 3.14])
def test_add_item_dynamic(value, capsys):
    main.add_item(value)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Item added: {value}"


# 2. Dynamic INSERT item
@pytest.mark.parametrize("initial, index, value", [
    ([1, 2], 1, 50),
    (["a", "b"], 0, "z"),
    ([100], 1, 999),
])
def test_insert_item_dynamic(initial, index, value, capsys):
    main.items.extend(initial)
    capsys.readouterr()

    main.insert_item(index, value)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Item inserted at {index}: {value}"


# 3. Insert invalid index
@pytest.mark.parametrize("index", [-1, 999])
def test_insert_invalid(index, capsys):
    main.insert_item(index, "X")
    captured = capsys.readouterr().out.strip()
    assert captured == "Invalid index."


# 4. Print items dynamic
@pytest.mark.parametrize("values", [
    [],
    [1, 2, 3],
    ["x", "y"],
])
def test_print_items_dynamic(values, capsys):
    main.items.extend(values)
    main.print_items()
    captured = capsys.readouterr().out.strip()
    assert captured == f"Current List: {values}"


# 5. Traverse dynamic
@pytest.mark.parametrize("values", [
    [1, 2],
    ["a", "b", "c"],
])
def test_traverse_items_dynamic(values, capsys):
    main.items.extend(values)
    main.traverse_items()
    captured = capsys.readouterr().out.strip().split("\n")

    assert captured[0] == "Items in the list:"
    assert captured[1:] == [str(v) for v in values]


# 6. Size dynamic
@pytest.mark.parametrize("values", [
    [],
    [10],
    [1, 2, 3, 4],
])
def test_size_dynamic(values, capsys):
    main.items.extend(values)
    main.size()
    captured = capsys.readouterr().out.strip()
    assert captured == f"Size of list: {len(values)}"


# 7. Update dynamic
@pytest.mark.parametrize("values, index, new_val", [
    ([10, 20], 0, 999),
    (["x", "y"], 1, "updated"),
])
def test_update_item_dynamic(values, index, new_val, capsys):
    main.items.extend(values)
    capsys.readouterr()

    main.update_item(index, new_val)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Updated index {index} to: {new_val}"


# 8. Update invalid index
@pytest.mark.parametrize("index", [-1, 999])
def test_update_invalid(index, capsys):
    main.update_item(index, "anything")
    captured = capsys.readouterr().out.strip()
    assert captured == "Invalid index."


# 9. Delete dynamic
@pytest.mark.parametrize("values, target", [
    ([10, 20, 30], 20),
    (["x", "y"], "x"),
])
def test_delete_item_dynamic(values, target, capsys):
    main.items.extend(values)
    capsys.readouterr()

    main.delete_item(target)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Item removed: {target}"


# 10. Delete non-existent
def test_delete_not_found(capsys):
    main.delete_item("unknown")
    captured = capsys.readouterr().out.strip()
    assert captured == "Value not found."


# 11. Delete at dynamic
@pytest.mark.parametrize("values, index", [
    ([10, 20, 30], 1),
    (["a", "b", "c"], 0),
])
def test_delete_at_dynamic(values, index, capsys):
    main.items.extend(values)
    capsys.readouterr()

    main.delete_at(index)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Removed item at index {index}: {values[index]}"


# 12. Delete at invalid index
@pytest.mark.parametrize("index", [-10, 100])
def test_delete_at_invalid(index, capsys):
    main.delete_at(index)
    captured = capsys.readouterr().out.strip()
    assert captured == "Invalid index."


# 13. Search dynamic (found)
@pytest.mark.parametrize("values, target", [
    ([10, 20, 30], 20),
    (["x", "y"], "y"),
])
def test_search_found(values, target, capsys):
    main.items.extend(values)
    capsys.readouterr()

    main.search_item(target)
    captured = capsys.readouterr().out.strip()
    assert captured == f"Value {target} found at index: {values.index(target)}"


# 14. Search not found
def test_search_not_found(capsys):
    main.search_item("something")
    captured = capsys.readouterr().out.strip()
    assert captured == "Value not found."


# 15. Sort dynamic
@pytest.mark.parametrize("values", [
    [3, 1, 2],
    ["c", "a", "b"],
])
def test_sort_items_dynamic(values, capsys):
    expected = sorted(values)
    main.items.extend(values)
    capsys.readouterr()

    main.sort_items()
    captured = capsys.readouterr().out.strip()
    assert captured == f"List sorted: {expected}"
