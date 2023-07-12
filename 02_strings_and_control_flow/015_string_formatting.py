# Topic: String Formatting

item, price = "Book", 12.5
print(f"{item} costs ${price:.2f}")
print("{} costs ${:.2f}".format(item, price))

# Logic:
# f-strings and .format() embed expressions directly into strings with format specifiers like .2f.
