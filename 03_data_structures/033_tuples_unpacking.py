# Topic: Tuples and Unpacking

point = (10, 20, 30)
x, y, z = point
first, *rest = point
print(x, y, z, rest)

# Logic:
# Tuples are immutable sequences; unpacking assigns elements to variables, with * capturing remaining items.
