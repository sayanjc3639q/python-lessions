# Topic: Contextlib Contextmanager

from contextlib import contextmanager
@contextmanager
def managed_resource():
    print("Acquired")
    try:
        yield "resource"
    finally:
        print("Released")

with managed_resource() as r:
    print("Using", r)

# Logic:
# @contextmanager turns a generator with a single yield into a clean context manager.
