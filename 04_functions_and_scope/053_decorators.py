# Topic: Function Decorators

def log_call(fn):
    def wrapper(*args):
        print("Calling", fn.__name__)
        return fn(*args)
    return wrapper

@log_call
def add(a, b): return a + b

print(add(2, 3))

# Logic:
# A decorator wraps a function to add behavior before or after it runs without modifying its source.
