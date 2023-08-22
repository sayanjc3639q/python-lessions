# Topic: Dictionary Methods

cfg = {"theme": "dark"}
print(cfg.get("lang", "en"))
cfg.update({"lang": "py", "theme": "light"})
print(list(cfg.items()))

# Logic:
# .get() safely returns a default when a key is missing; .update() merges key-value pairs.
