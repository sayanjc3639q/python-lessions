# Topic: Enumerate and Zip

names = ["Alice", "Bob"]
scores = [90, 85]
for idx, (name, score) in enumerate(zip(names, scores), start=1):
    print(idx, name, score)

# Logic:
# enumerate() pairs items with their index; zip() pairs elements from multiple iterables side by side.
