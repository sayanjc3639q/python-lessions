# Topic: Lambda Anonymous Functions

double = lambda n: n * 2
pairs = [(1, "b"), (2, "a")]
print(double(6), sorted(pairs, key=lambda p: p[1]))

# Logic:
# lambda defines a single-expression anonymous function, often passed as a sort key.
