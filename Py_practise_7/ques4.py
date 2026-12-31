class MathUtil:
    def __init__(self):
        pass

    @staticmethod
    def add(a,b):
        return a+b

    @classmethod
    def description(cls):
        print("This is a utility class for math operation.")

# a=MathUtil
# print(a.add(3,45))
# a.description()
MathUtil.description()
print(MathUtil.add(3,7))