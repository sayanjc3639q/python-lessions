# Topic: Garbage Collection

import gc
print("GC enabled:", gc.isenabled(), "Thresholds:", gc.get_threshold())
collected = gc.collect()
print("Collected unreachable objects:", collected)

# Logic:
# Python's cyclic garbage collector detects and frees reference cycles that reference counting alone cannot.
