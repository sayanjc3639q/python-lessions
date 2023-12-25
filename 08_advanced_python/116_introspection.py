# Topic: Dynamic Introspection

import inspect
class Box:
    x = 42
b = Box()
print(getattr(b, "x"), inspect.isclass(Box))

# Logic:
# getattr/setattr and the inspect module examine and manipulate objects dynamically at runtime.
