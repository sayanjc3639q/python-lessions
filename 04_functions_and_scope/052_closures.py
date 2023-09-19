# Topic: Closures

def make_multiplier(k):
    def multiply(x):
        return x * k
    return multiply

times3 = make_multiplier(3)
print(times3(7))

# Logic:
# A closure remembers variables from its enclosing scope even after the outer function has returned.
