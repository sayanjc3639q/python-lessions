# Topic: Regular Expressions

import re
text = "Order #123 and #456"
print(re.findall(r"#(\d+)", text))
print(re.sub(r"\d+", "X", text))

# Logic:
# re.findall extracts all pattern matches; re.sub replaces matched patterns in a string.
