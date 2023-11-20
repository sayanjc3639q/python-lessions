# Topic: Itertools Count Cycle Chain Islice

import itertools
print(list(itertools.islice(itertools.count(10, 2), 4)))
print(list(itertools.chain([1, 2], [3, 4])))

# Logic:
# itertools provides fast, memory-efficient building blocks for infinite and chained iterators.
