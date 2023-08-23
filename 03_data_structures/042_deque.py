# Topic: Collections Deque

from collections import deque
dq = deque([2, 3])
dq.appendleft(1)
dq.append(4)
print(dq.popleft(), list(dq))

# Logic:
# deque provides O(1) appends and pops from both the left and right ends.
