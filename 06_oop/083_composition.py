# Topic: Composition over Inheritance

class Engine:
    def start(self): return "Engine started"
class Car:
    def __init__(self): self.engine = Engine()
    def drive(self): return self.engine.start()

print(Car().drive())

# Logic:
# Composition models 'has-a' relationships by holding helper objects rather than inheriting from them.
