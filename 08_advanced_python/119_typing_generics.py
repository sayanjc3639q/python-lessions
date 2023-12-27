# Topic: Generics and TypeVar

from typing import TypeVar, Generic
T = TypeVar("T")
class Box(Generic[T]):
    def __init__(self, item: T): self.item = item

b = Box[int](99)
print(b.item)

# Logic:
# TypeVar and Generic parameterize classes and functions while preserving type relationships.
