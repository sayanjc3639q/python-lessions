# Topic: Custom Context Manager Class

class Timer:
    def __enter__(self):
        print("Start")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("End")
        return False

with Timer():
    print("Working")

# Logic:
# Implementing __enter__ and __exit__ lets a class manage setup and teardown in a with block.
