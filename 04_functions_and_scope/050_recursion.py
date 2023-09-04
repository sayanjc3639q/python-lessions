# Topic: Recursion Basics

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))

# Logic:
# A recursive function calls itself on a smaller subproblem until reaching a base case.
