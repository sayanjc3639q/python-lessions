# Topic: Single Inheritance and Super

class Animal:
    def __init__(self, name): self.name = name

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

c = Cat("Milo", "white")
print(c.name, c.color)

# Logic:
# super() delegates to the parent class so subclasses can extend initialization without duplicating code.
