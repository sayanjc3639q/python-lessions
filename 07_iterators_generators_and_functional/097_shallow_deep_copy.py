# Topic: Shallow Copy vs Deep Copy

import copy
orig = [[1, 2], [3, 4]]
shallow = copy.copy(orig)
deep = copy.deepcopy(orig)
orig[0][0] = 99
print("shallow:", shallow[0][0], "deep:", deep[0][0])

# Logic:
# Shallow copy shares nested mutable objects; deepcopy recursively clones all nested structures.
