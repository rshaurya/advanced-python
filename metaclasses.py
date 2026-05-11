class LittleMeta(type):
    def __new__(cls, clsname, superclasses, attributedict):
        print("cls: ", cls)
        print("clsname: ", clsname)
        print("superclasses: ", superclasses)
        print("attributedict: ", attributedict)
        return type.__new__(cls, clsname, superclasses, attributedict)
    
    def __init__(cls, clsname, superclasses, attrdict):
        print("Inside __init__")
        super().__init__(clsname, superclasses, attrdict)
        
    def __call__(self, *args, **kwds):
        return super().__call__(*args, **kwds)
        
class BigMeta(type):
    def __init__(cls, clsname, superclasses, attrdict):
        print("Inside BigMeta __init__")
        super().__init__(clsname, superclasses, attrdict)
    
class Test(metaclass=LittleMeta):
    pass

class CombinedMeta(LittleMeta, BigMeta):
    pass

class A(metaclass=CombinedMeta):
    pass
    
t = Test()
a = A()

# Singleton pattern using metaclass

class SingletonMeta(type):

    _instance = None

    def __call__(cls, *args, **kwargs):

        if cls._instance is None:
            cls._instance = super().__call__(*args, **kwargs)

        return cls._instance
    
class SingletonClass(metaclass=SingletonMeta):
    def __init__(self):
        print("singleton class here!")

s = SingletonClass()
s1 = SingletonClass()
print(s._instance)
print(s1._instance)

