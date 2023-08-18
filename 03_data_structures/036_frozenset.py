# Topic: Frozen Sets

fs = frozenset([1, 2, 2, 3])
d = {fs: "valid key"}
print(fs, d[fs])

# Logic:
# frozenset is an immutable, hashable set, so it can be used as a dictionary key or inside another set.
