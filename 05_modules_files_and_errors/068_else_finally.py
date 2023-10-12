# Topic: Else and Finally in Try

try:
    val = int("25")
except ValueError:
    print("Invalid")
else:
    print("Parsed:", val)
finally:
    print("Cleanup always runs")

# Logic:
# else runs only when no exception occurred; finally always executes regardless of success or failure.
