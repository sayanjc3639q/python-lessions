# Topic: Encapsulation and Private Attributes

class Account:
    def __init__(self, bal):
        self.__balance = bal
    def get_balance(self):
        return self.__balance

acc = Account(500)
print(acc.get_balance())

# Logic:
# Double-underscore attributes (__balance) trigger name mangling to discourage direct external access.
