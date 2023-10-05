# Topic: Reading Text Files

import io
fake_file = io.StringIO("line1\nline2\nline3")
lines = [line.strip() for line in fake_file]
print(lines)

# Logic:
# Iterating over a file-like object reads it line by line efficiently without loading everything at once.
