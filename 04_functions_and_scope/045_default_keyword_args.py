# Topic: Default and Keyword Arguments

def power(base, exp=2):
    return base ** exp

print(power(5), power(exp=3, base=2))

# Logic:
# Default values apply when arguments are omitted; keyword arguments match parameters by name.
