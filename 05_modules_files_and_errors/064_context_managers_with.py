# Topic: With Statement Context Managers

import io
with io.StringIO("hello") as buf:
    data = buf.read()
print(data, "closed:", buf.closed)

# Logic:
# The with statement guarantees resources are closed automatically even if an error occurs.
