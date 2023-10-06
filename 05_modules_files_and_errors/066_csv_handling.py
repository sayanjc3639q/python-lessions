# Topic: Working with CSV

import csv, io
buf = io.StringIO()
writer = csv.writer(buf)
writer.writerows([["name", "score"], ["A", 90], ["B", 85]])
buf.seek(0)
print(list(csv.reader(buf)))

# Logic:
# The csv module handles quoting and delimiters when reading and writing tabular text data.
