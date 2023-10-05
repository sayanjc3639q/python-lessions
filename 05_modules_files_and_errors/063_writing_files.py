# Topic: Writing and Appending Files

import tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "note.txt"
    f.write_text("Hello\n", encoding="utf-8")
    with f.open("a", encoding="utf-8") as fp:
        fp.write("World\n")
    print(f.read_text(encoding="utf-8").splitlines())

# Logic:
# Mode 'w' overwrites a file while mode 'a' appends new content to the end.
