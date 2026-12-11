"""Solutions for the six introductory Python exercises."""


def find_duplicates(lst):
    """Return each repeated element once."""
    seen = set()
    duplicates = set()
    for element in lst:
        if element in seen:
            duplicates.add(element)
        seen.add(element)
    return list(duplicates)


def difference_set(a, b):
    """Return elements present only in the first set."""
    return a - b


def square_tuple(tpl):
    """Return a tuple containing the square of each number."""
    return tuple(number ** 2 for number in tpl)


def merge_dicts(d1, d2):
    """Merge two dictionaries, summing values for shared keys."""
    merged = d1.copy()
    for key, value in d2.items():
        merged[key] = merged.get(key, 0) + value
    return merged


class ToDo:
    """Manage an ordered list of tasks."""

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks.copy()


def flatten_list_once(lst):
    """Flatten lists nested directly within the input list."""
    flattened = []
    for element in lst:
        if isinstance(element, list):
            flattened.extend(element)
        else:
            flattened.append(element)
    return flattened
