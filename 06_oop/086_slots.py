# Topic: Memory Optimization with Slots

class Point:
    __slots__ = ("x", "y")
    def __init__(self, x, y): self.x, self.y = x, y

p = Point(1, 2)
print(p.x, p.y, hasattr(p, "__dict__"))

# Logic:
# __slots__ replaces the per-instance __dict__ with a fixed attribute layout, saving memory.
