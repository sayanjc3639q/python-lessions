# Topic: Custom Exception Classes

class InsufficientFundsError(Exception):
    pass

try:
    raise InsufficientFundsError("Balance too low")
except InsufficientFundsError as e:
    print(type(e).__name__, e)

# Logic:
# Subclassing Exception creates domain-specific errors that callers can catch selectively.
