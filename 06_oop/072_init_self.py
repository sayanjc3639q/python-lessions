# Topic: Constructor init and self

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

s = Student("Sayan", 101)
print(s.name, s.roll)

# Logic:
# __init__ initializes a newly created instance, with self referring to that specific object.
