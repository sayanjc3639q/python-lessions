# Topic: Metaclasses

class TagMeta(type):
    def __new__(mcs, name, bases, namespace):
        namespace["created_by"] = "TagMeta"
        return super().__new__(mcs, name, bases, namespace)

class Demo(metaclass=TagMeta):
    pass

print(Demo.created_by)

# Logic:
# A metaclass is the class of a class, intercepting class creation to inject or validate attributes.
