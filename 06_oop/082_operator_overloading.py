# Topic: Operator Overloading

class Vector:
    def __init__(self, x, y): self.x, self.y = x, y
    def __add__(self, other): return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self): return f"Vector({self.x}, {self.y})"

print(Vector(1, 2) + Vector(3, 4))

# Logic:
# Implementing __add__, __eq__, or __lt__ defines how standard operators behave on custom objects.
