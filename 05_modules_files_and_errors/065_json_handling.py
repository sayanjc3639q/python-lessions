# Topic: Working with JSON

import json
payload = {"user": "Sayan", "skills": ["Python", "JS"]}
s = json.dumps(payload)
print(s, json.loads(s)["skills"])

# Logic:
# json.dumps serializes Python objects to JSON strings; json.loads parses JSON strings back to dicts/lists.
