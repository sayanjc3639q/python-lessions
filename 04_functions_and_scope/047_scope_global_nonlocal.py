# Topic: Variable Scope Global and Nonlocal

x = 10
def outer():
    y = 5
    def inner():
        nonlocal y
        y += 1
    inner()
    return y

print(x, outer())

# Logic:
# Python resolves names via LEGB (Local, Enclosing, Global, Built-in); nonlocal modifies an enclosing variable.
