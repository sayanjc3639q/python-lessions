# Topic: First-Class Functions

def shout(s): return s.upper()
def apply(fn, val): return fn(val)

print(apply(shout, "hello"))

# Logic:
# Functions in Python are objects that can be assigned to variables, passed as arguments, and returned.
