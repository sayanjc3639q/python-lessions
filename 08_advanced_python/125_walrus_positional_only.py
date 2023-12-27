# Topic: Walrus Operator and Positional-Only Params

def calc(a, b, /, *, scale=1):
    if (s := (a + b) * scale) > 10:
        return s
    return 0

print(calc(4, 3, scale=2))

# Logic:
# Parameters before / are positional-only, after * are keyword-only, and := assigns inside expressions.
