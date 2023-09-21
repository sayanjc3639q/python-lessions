# Topic: Type Hints and Annotations

def greet(name: str, times: int = 1) -> str:
    return (f"Hi {name}! " * times).strip()

print(greet("Sayan", 2))

# Logic:
# Type hints document expected parameter and return types for static checkers and IDEs.
