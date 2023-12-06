# Topic: Thread Synchronization with Lock

import threading
counter = 0
lock = threading.Lock()
def inc():
    global counter
    for _ in range(1000):
        with lock:
            counter += 1
threads = [threading.Thread(target=inc) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print("Counter:", counter)

# Logic:
# A Lock ensures only one thread modifies shared state at a time, preventing race conditions.
