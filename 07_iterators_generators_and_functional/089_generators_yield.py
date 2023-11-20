# Topic: Generators and Yield

def squares(n):
    for i in range(1, n + 1):
        yield i * i

print(list(squares(5)))

# Logic:
# yield pauses a function and produces values lazily one at a time without storing the whole list.
