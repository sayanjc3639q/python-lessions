# Topic: Custom Iterator Class

class CountDown:
    def __init__(self, n): self.n = n
    def __iter__(self): return self
    def __next__(self):
        if self.n <= 0: raise StopIteration
        val = self.n
        self.n -= 1
        return val

print(list(CountDown(4)))

# Logic:
# A custom iterator implements __iter__ and __next__, raising StopIteration when exhausted.
