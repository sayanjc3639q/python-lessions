# Topic: Property Getters and Setters

class Temp:
    def __init__(self, c):
        self._c = c
    @property
    def celsius(self): return self._c
    @celsius.setter
    def celsius(self, v):
        if v < -273.15: raise ValueError("Too cold")
        self._c = v

t = Temp(25)
t.celsius = 30
print(t.celsius)

# Logic:
# @property lets attribute access run getter/setter validation methods transparently.
