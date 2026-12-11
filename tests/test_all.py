from python_exercises import (
    ToDo,
    difference_set,
    find_duplicates,
    flatten_list_once,
    merge_dicts,
    square_tuple,
)


def test_find_duplicates():
    assert sorted(find_duplicates([1, 2, 2, 2, 3, 4, 4, 5])) == [2, 4]
    assert find_duplicates([1, 2, 3]) == []
    assert find_duplicates([]) == []


def test_difference_set():
    first = {1, 2, 3}
    assert difference_set(first, {2, 3, 4}) == {1}
    assert difference_set({1}, {1}) == set()
    assert first == {1, 2, 3}


def test_square_tuple():
    assert square_tuple((1, 2, 3)) == (1, 4, 9)
    assert square_tuple((-2, 0)) == (4, 0)
    assert square_tuple(()) == ()


def test_merge_dicts():
    first = {"a": 1, "b": 2}
    second = {"b": 3, "c": 4}
    assert merge_dicts(first, second) == {"a": 1, "b": 5, "c": 4}
    assert first == {"a": 1, "b": 2}
    assert second == {"b": 3, "c": 4}


def test_todo_class():
    todo = ToDo()
    todo.add_task("task1")
    todo.add_task("task2")
    assert todo.list_tasks() == ["task1", "task2"]
    todo.remove_task("task1")
    todo.remove_task("missing")
    snapshot = todo.list_tasks()
    snapshot.append("outside")
    assert todo.list_tasks() == ["task2"]
    assert ToDo().list_tasks() == []


def test_flatten_list_once():
    assert flatten_list_once([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]
    assert flatten_list_once([[], [[1]], (2, 3)]) == [[1], (2, 3)]
    assert flatten_list_once([]) == []
