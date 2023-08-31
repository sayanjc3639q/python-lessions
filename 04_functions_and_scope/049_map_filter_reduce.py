# Topic: Map Filter and Reduce

from functools import reduce
nums = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
total = reduce(lambda a, b: a + b, nums)
print(doubled, evens, total)

# Logic:
# map transforms items, filter keeps matching items, and reduce folds a sequence into a single value.
