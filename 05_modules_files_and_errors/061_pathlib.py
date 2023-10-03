# Topic: Pathlib Modern Paths

from pathlib import Path
p = Path("folder") / "demo.txt"
print(p.name, p.stem, p.suffix)

# Logic:
# pathlib.Path represents filesystem paths as objects with / joining and properties like stem and suffix.
