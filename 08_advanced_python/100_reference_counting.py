# Topic: Memory Management and Reference Counting

import sys
a = [1, 2, 3]
b = a
print("refcount:", sys.getrefcount(a))

# Logic:
# CPython tracks how many references point to each object and frees it when the count drops to zero.
