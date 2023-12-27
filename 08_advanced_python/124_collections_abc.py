# Topic: Collections ABC Custom Containers

from collections.abc import Sequence
class ReadOnlyList(Sequence):
    def __init__(self, data): self._data = list(data)
    def __getitem__(self, idx): return self._data[idx]
    def __len__(self): return len(self._data)

r = ReadOnlyList([10, 20, 30])
print(len(r), 20 in r, list(reversed(r)))

# Logic:
# Inheriting from collections.abc.Sequence automatically provides __contains__, __iter__, and __reversed__.
