# Topic: Counter and Defaultdict

from collections import Counter, defaultdict
print(Counter("banana"))
groups = defaultdict(list)
groups["a"].append(1)
print(dict(groups))

# Logic:
# Counter tallies frequencies automatically; defaultdict initializes missing keys with a factory function.
