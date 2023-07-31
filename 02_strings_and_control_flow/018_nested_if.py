# Topic: Nested If Statements

age, has_ticket = 21, True
if age >= 18:
    if has_ticket:
        print("Entry allowed")
    else:
        print("Buy a ticket first")
else:
    print("Underage")

# Logic:
# Nested conditionals check secondary requirements only after an outer condition succeeds.
