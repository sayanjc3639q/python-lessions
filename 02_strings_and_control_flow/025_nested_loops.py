# Topic: Nested Loops

for r in range(1, 4):
    for c in range(1, r + 1):
        print("*", end="")
    print()

# Logic:
# An inner loop completes all its iterations for each single iteration of the outer loop.
