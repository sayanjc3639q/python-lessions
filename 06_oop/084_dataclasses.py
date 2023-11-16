# Topic: Dataclasses

from dataclasses import dataclass
@dataclass
class Product:
    name: str
    price: float = 0.0

p = Product("Mouse", 19.99)
print(p, p == Product("Mouse", 19.99))

# Logic:
# @dataclass auto-generates __init__, __repr__, and __eq__ from type-annotated class fields.
