# Topic: Multiple Inheritance and MRO

class A:
    def who(self): return "A"
class B(A): pass
class C(A):
    def who(self): return "C"
class D(B, C): pass

print(D().who(), [c.__name__ for c in D.__mro__])

# Logic:
# Python uses C3 linearization (__mro__) to determine the deterministic method lookup order.
