# Topic: List Methods

items = [1, 2]
items.append(3)
items.extend([4, 5])
items.insert(0, 0)
removed = items.pop()
print(items, "popped:", removed)

# Logic:
# append() adds one item, extend() adds elements from an iterable, insert() places at index, pop() removes and returns.
