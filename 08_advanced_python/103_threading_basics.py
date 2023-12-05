# Topic: Multithreading Basics

import threading
results = []
def worker(n): results.append(n * n)
t = threading.Thread(target=worker, args=(5,))
t.start()
t.join()
print(results)

# Logic:
# threading.Thread runs I/O-bound tasks concurrently within the same process; join() waits for completion.
