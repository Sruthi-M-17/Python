# class Person:
#     def __init__(self,mname,fname) -> None:
#         self.mothername=mname
#         self.fathername=fname

#     def printname(self):
#         print(self.mothername,self.fathername)

# a = Person( "amma","achan")
# a.printname()

# class person:
#     def __init__(self,fname,lname) -> None:
#         self.fname=fname
#         self.lname=lname
#     def printname(self):
#         print(self.fname,self.lname)
    
# class employee(person):
#     def __init__(self, fname, lname) -> None:
#         person.__init__(self,fname,lname)

# x=employee("Aswa","krishna")
# x.printname()

class person:
    def __init__(self,fname,lname) -> None:
        self.fname=fname
        self.lname=lname
    def printname(self):
        print(self.fname,self.lname)
class student(person):
    def __init__(self, fname, lname) -> None:
        super().__init__(fname,lname)
y=student("shibla","siraj")
y.printname()
         
# class person:
#     def __init__(self,fname,lname) -> None:
#         self.fname=fname
#         self.lname=lname
#     def printname(self):
#         print(self.fname,self.lname)
# class student(person):
#     def __init__(self, fname, lname,year) -> None:
#         super().__init__(fname, lname)
#         self.graduationyear = year


# y=student("shibla","siraj",2024)
# print(y.graduationyear)
# y.printname()


# class person:
#     def __init__(self,fname,lname) -> None:
#         self.fname=fname
#         self.lname=lname
#     def abc(self):
#         print(self.fname,self.lname)
# class student(person):
#     def  __init__(self, fname, lname,year) -> None:
#         super().__init__(fname, lname,)
#         self.graduationyear=2024
#     def congrats(self):
#         print("congradulation", self.fname,self.lname ,"for the graduation in",self.graduationyear)
# z=student("sreeraj","krishnan",2024)
# z.congrats()


# class person:
#     def __init__(self,fname,lsname) -> None:
#         self.fname=fname
#         self.lname=lsname
#     def abc(self):
#         print(self.fname,self.lname)
# class student(person):
#     def __init__(self, fname, lsname,year) -> None:
#         super().__init__(fname, lsname)
#         self.graduation=year
# x=student("eva","niya" ,2023)
# y=x.abc()



