# Topic: Itertools Combinations Permutations Groupby

import itertools
print(list(itertools.combinations("ABC", 2)))
groups = {k: list(v) for k, v in itertools.groupby("AAABBB")}
print(groups)

# Logic:
# combinations/permutations generate subsets; groupby groups consecutive identical keys.
