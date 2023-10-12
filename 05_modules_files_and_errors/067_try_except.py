# Topic: Exception Handling Try Except

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Caught:", e)

# Logic:
# try/except catches runtime exceptions so the program can recover instead of crashing.
