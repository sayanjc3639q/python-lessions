# Topic: Identity and Membership Operators

nums = [1, 2, 3]
alias = nums
copy_nums = [1, 2, 3]
print(2 in nums, 5 not in nums)
print(nums is alias, nums is copy_nums)

# Logic:
# in checks value membership in a sequence; is checks whether two variables point to the exact same object.
