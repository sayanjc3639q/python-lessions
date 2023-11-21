# Topic: Any and All Builtins

nums = [2, 4, 6, 7]
print("all even:", all(n % 2 == 0 for n in nums))
print("any odd:", any(n % 2 != 0 for n in nums))

# Logic:
# all() returns True if every item is truthy; any() returns True if at least one item is truthy, short-circuiting early.
