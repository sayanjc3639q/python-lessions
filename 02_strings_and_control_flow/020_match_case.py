# Topic: Match Case Pattern Matching

status = 404
match status:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case _:
        print("Other")

# Logic:
# match-case (Python 3.10+) compares a subject against structural patterns, with _ as the wildcard default.
