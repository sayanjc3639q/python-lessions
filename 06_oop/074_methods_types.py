# Topic: Instance Class and Static Methods

class MathBox:
    factor = 2
    @classmethod
    def set_factor(cls, f): cls.factor = f
    @staticmethod
    def add(a, b): return a + b

MathBox.set_factor(5)
print(MathBox.factor, MathBox.add(3, 4))

# Logic:
# @classmethod receives the class (cls); @staticmethod behaves like a plain utility function inside the class.
