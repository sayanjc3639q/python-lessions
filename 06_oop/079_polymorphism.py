# Topic: Polymorphism and Method Overriding

class Circle:
    def area(self): return 3.14 * 4
class Square:
    def area(self): return 4 * 4

for shape in (Circle(), Square()):
    print(shape.area())

# Logic:
# Different classes can share a common method interface and be used interchangeably (duck typing).
