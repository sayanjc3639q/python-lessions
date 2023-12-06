# Topic: ThreadPoolExecutor

from concurrent.futures import ThreadPoolExecutor
def sq(x): return x * x
with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(sq, [1, 2, 3, 4])))

# Logic:
# ThreadPoolExecutor manages a pool of worker threads and collects results via Future objects or map().
