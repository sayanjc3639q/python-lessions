# Topic: Named Tuples

from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y, p[0])

# Logic:
# namedtuple creates lightweight immutable classes whose fields can be accessed by name or index.
