# Topic: Break Continue and Pass

for i in range(1, 8):
    if i == 3:
        continue
    if i == 6:
        break
    if i == 4:
        pass
    print(i)

# Logic:
# continue skips the rest of the current iteration, break exits the loop, and pass is a no-op placeholder.
