# Topic: Generator Coroutines with Send

def accumulator():
    total = 0
    while True:
        val = yield total
        if val is None: break
        total += val

acc = accumulator()
next(acc)
print(acc.send(10), acc.send(25))

# Logic:
# send() pushes values back into a suspended generator at its yield expression.
