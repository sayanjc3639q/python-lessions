# Topic: Instance vs Class Attributes

class Counter:
    total = 0
    def __init__(self):
        Counter.total += 1
        self.id = Counter.total

a, b = Counter(), Counter()
print(a.id, b.id, Counter.total)

# Logic:
# Class attributes are shared across all instances, whereas instance attributes belong to each object.
