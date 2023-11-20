# Topic: Generator Expressions

gen = (x * 2 for x in range(5))
print(sum(gen))

# Logic:
# Parenthesized comprehensions create lazy generator objects with minimal memory footprint.
