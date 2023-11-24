# Topic: Weak References

import weakref
class Node: pass
obj = Node()
ref = weakref.ref(obj)
print("Alive:", ref() is not None)
del obj
print("After del:", ref() is not None)

# Logic:
# weakref references an object without incrementing its reference count, preventing memory leaks in caches.
