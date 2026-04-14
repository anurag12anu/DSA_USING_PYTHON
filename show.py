import sys

class Normal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class WithSlots:
    __slots__ = ['name', 'age']
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

obj1 = Normal("Rahul", 25)
obj2 = WithSlots("Rahul", 25)

print("Normal class size:", sys.getsizeof(obj1))
print("With __slots__ size:", sys.getsizeof(obj2))