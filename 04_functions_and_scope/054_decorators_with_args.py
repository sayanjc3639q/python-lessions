# Topic: Decorators with Arguments and wraps

from functools import wraps
def repeat(times):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return [fn(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator

@repeat(3)
def ping(): return "pong"

print(ping(), ping.__name__)

# Logic:
# Parameterized decorators use an extra outer factory; @wraps preserves the original function metadata.
