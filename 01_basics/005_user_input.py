# Topic: User Input

def greet_user(raw_input="Sayan"):
    # In CLI: name = input("Enter name: ")
    name = raw_input.strip()
    return f"Welcome, {name}!"

print(greet_user())

# Logic:
# input() reads a line from standard input as a string; strip() removes extra whitespace.
