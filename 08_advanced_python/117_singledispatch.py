# Topic: Functools Singledispatch

from functools import singledispatch
@singledispatch
def show(val): return f"Other: {val}"
@show.register(int)
def _(val): return f"Int: {val}"
@show.register(str)
def _(val): return f"Str: {val}"

print(show(10), "|", show("hi"))

# Logic:
# @singledispatch implements function overloading based on the type of the first argument.
