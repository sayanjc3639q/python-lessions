# Topic: List Sorting and Reversing

nums = [5, 1, 4, 2]
print("sorted():", sorted(nums))
nums.sort(reverse=True)
print("in-place:", nums)

# Logic:
# sorted() returns a new sorted list leaving the original untouched; .sort() mutates the list in place.
