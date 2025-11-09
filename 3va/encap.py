# PROTECTED

# class base:
#     def __init__(self) -> None:
#         self._a=2
# class derived(base):
#     def __init__(self) -> None:
#         base.__init__(self)
#         print ("protected member of base class:",self._a)
#         self._b=4
#         print("modified:",self._b)
# ob1=derived()
# ob2=base()
# print("accessing protected member of ob1", ob1._a)
# print("accessing protected member of ob2",ob2._a)

# PRIVATE

# class base:
#     def __init__(self) -> None:
#         self.a="Hello"
#         self.__b="hello"

# class derived(base):
#     def __init__(self) -> None:
#         base.__init__(self)
#         print(self.__b)
# obj1=base()
# print(obj1.a)

# method over riding

# class parent:
#     def __init__(self) -> None:
#         self.value="parent"
#     def show(self):
#         print(self.value)
# class child(parent):
#     def __init__(self) -> None:
#         self.value="child"
#     def show(self):
#         print(self.value)
# obj1=parent()
# obj2=child()
# obj1.show()
# obj2.show()

#overload
    
# def product(a,b):
#     c=a*b
#     print(c)
# def product(a,b,c):
#     d=a*b*c
#     print(d)
# product(3,4)
# product(3,4,5)

class method: 
     def add(self,a,b,c=None):
          if c==None:
               print(a+b)
          else:
               print(a+b+c)
obj=method()
obj.add(5,6)
obj.add(5,6,7)

