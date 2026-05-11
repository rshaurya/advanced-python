class Descriptor:
    def __get__(self, instance, owner):
        print(instance)
        print(owner)
        print("Getting value")

    def __set__(self, instance, value):
        print("Setting value")

    def __delete__(self, instance):
        print("Deleting value")
        
class A:
    x = Descriptor()
    
a = A()

a.x = 10 
print(a.x)
del a.x

class Integer:
    def __get__(self, instance, owner):
        return instance.__dict__.get("_x")

    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise TypeError("Must be int")

        instance.__dict__["_x"] = value
    # print(object.__dict__)
        
class Test:
    x = Integer()

t = Test()
t.x = 50
print(t.x)
# t.x = "5799" # will raise TypeError

# questions
# attribute lookup order - data descriptors, instance attr, non-data descriptors, class attr, parent classes, __getattr__ method

# why _x is used instead of x


# property decorator as a descriptor

# property decorator is a built-in function that creates and returns a property object. It is used to define getter, setter, and deleter methods for a class attribute. The property decorator allows you to access the attribute as if it were a regular attribute, while still providing the ability to control how the attribute is accessed and modified.

class Property:
    
    @property
    def function1(self):
        print("this is function 1")

    @function1.setter
    def function1(self, value):
        print("setting value for function1 to: ", value)
        
    @function1.deleter
    def function1(self):
        print("deleting function1")
    
print(Property.__dict__["function1"])
p = Property()
print(p.function1)
p.function1 = "oworubferwhb"
print(p.function1)
del p.function1

