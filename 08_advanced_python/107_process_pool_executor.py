# Topic: ProcessPoolExecutor Pattern

from concurrent.futures import ProcessPoolExecutor
def cube(n): return n ** 3
if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as ex:
        print(list(ex.map(cube, [2, 3, 4])))

# Logic:
# ProcessPoolExecutor distributes CPU-heavy tasks across multiple cores under the __main__ guard.
