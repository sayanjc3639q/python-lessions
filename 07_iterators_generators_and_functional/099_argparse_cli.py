# Topic: Command-Line Parsing with Argparse

import argparse
parser = argparse.ArgumentParser(description="Demo CLI")
parser.add_argument("--name", default="World")
args = parser.parse_args(["--name", "Python"])
print("Hello", args.name)

# Logic:
# argparse defines typed CLI flags, defaults, and automatic help text for scripts.
