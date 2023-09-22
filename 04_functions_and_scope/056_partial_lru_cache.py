# Topic: Functools Partial and LRU Cache

from functools import partial, lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

base2 = partial(int, base=2)
print(fib(20), base2("1010"))

# Logic:
# lru_cache memoizes expensive calls; partial freezes some arguments of a function to create a new callable.
