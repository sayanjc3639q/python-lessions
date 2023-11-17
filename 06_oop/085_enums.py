# Topic: Enum Enumerations

from enum import Enum
class Color(Enum):
    RED = 1
    GREEN = 2

print(Color.RED.name, Color.RED.value)

# Logic:
# Enum defines a fixed set of symbolic named constants with clear names and values.
