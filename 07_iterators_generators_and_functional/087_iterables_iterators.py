# Topic: Iterables and Iterators

nums = [10, 20, 30]
it = iter(nums)
print(next(it), next(it), next(it))

# Logic:
# iter() obtains an iterator from an iterable; next() advances it one element at a time.
