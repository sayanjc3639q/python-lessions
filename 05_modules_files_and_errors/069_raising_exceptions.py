# Topic: Raising Exceptions

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-3)
except ValueError as err:
    print("Error:", err)

# Logic:
# raise explicitly triggers an exception when invalid state or arguments are encountered.
