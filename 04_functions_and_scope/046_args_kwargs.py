# Topic: Variable Arguments args and kwargs

def show_all(*args, **kwargs):
    print("args:", args, "kwargs:", kwargs)

show_all(1, 2, 3, lang="Python", year=2023)

# Logic:
# *args collects extra positional arguments into a tuple; **kwargs collects extra keyword arguments into a dict.
