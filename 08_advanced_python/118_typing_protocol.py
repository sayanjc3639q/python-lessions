# Topic: Structural Subtyping with Protocol

from typing import Protocol
class Drawable(Protocol):
    def draw(self) -> str: ...

class Square:
    def draw(self) -> str: return "[]"

def render(obj: Drawable) -> str: return obj.draw()
print(render(Square()))

# Logic:
# Protocol enables static duck typing without requiring classes to inherit from a shared base.
