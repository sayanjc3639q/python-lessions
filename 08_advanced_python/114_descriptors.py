# Topic: Descriptors

class Positive:
    def __set_name__(self, owner, name): self.name = name
    def __get__(self, obj, objtype=None): return obj.__dict__[self.name]
    def __set__(self, obj, val):
        if val <= 0: raise ValueError("Must be positive")
        obj.__dict__[self.name] = val

class Item:
    price = Positive()
    def __init__(self, p): self.price = p

print(Item(15).price)

# Logic:
# Descriptors customize attribute get/set/delete behavior across classes via __get__ and __set__.
