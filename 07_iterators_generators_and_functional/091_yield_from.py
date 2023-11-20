# Topic: Yield From Delegation

def chain_two(a, b):
    yield from a
    yield from b

print(list(chain_two([1, 2], [3, 4])))

# Logic:
# yield from delegates iteration directly to a sub-iterable or sub-generator.
