# Topic: Dunder Magic Methods

class Book:
    def __init__(self, title, pages):
        self.title, self.pages = title, pages
    def __str__(self): return f"{self.title} ({self.pages}p)"
    def __len__(self): return self.pages

b = Book("Python", 200)
print(str(b), len(b))

# Logic:
# Dunder methods integrate custom objects with built-in functions like str(), repr(), and len().
