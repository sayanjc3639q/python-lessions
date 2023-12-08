# Topic: Multiprocessing Basics

import multiprocessing
def double(x): return x * 2
if __name__ == "__main__":
    print("CPU count:", multiprocessing.cpu_count())
    print("Direct check:", double(7))

# Logic:
# multiprocessing spawns separate OS processes to bypass the GIL for CPU-bound workloads.
