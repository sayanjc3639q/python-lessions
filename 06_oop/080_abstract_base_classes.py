# Topic: Abstract Base Classes

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass

class Rect(Shape):
    def area(self): return 12

print(Rect().area())

# Logic:
# ABC with @abstractmethod enforces that subclasses implement required methods before instantiation.
