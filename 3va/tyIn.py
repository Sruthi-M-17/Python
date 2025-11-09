# SINGLE INHERITANCE

# class person:
#     def abc(self):
#         print("parent class")
# class student(person):
#     def abcd(self):
#         print("child class")
# # x=person()
# x=student()
# x.abc()
# x.abcd()

# MULTIPLE INHERITANCE

# class husband:
#     def  hus(self,hname):
#         self.hname=hname
#         print(self.hname)
# class wife:
#     def wife(self,mname):
#         self.mname=mname
#         print(self.mname)
# class child(husband,wife):
#     def parents(self):
#         print(self.hname)
#         print(self.mname)
# obj=child()
# obj.hname="Vishnu"
# obj.mname="Lakshmi"
# obj.parents()

#MULTILEVEL

# class grandma:
#     def __init__(self,gname) -> None:
#         self.gname=gname
# class father(grandma):
#     def __init__(self, faname,gname) -> None:
#         self.faname=faname
#         grandma.__init__(self,gname)
# class son(father):
#     def __init__(self, sname, faname,gname) -> None:
#         self.sname=sname
#         father.__init__(self,faname,gname)
#     def abc(self):
#         print("grandma name:",self.gname)
#         print("father name:",self.faname)
#         print("son name:",self.sname,19)
# s1=son("varun","david","victoria") 
# print(s1.faname)
# print(s1.age)
# s1.abc()

#HIERARCHIAL INHERITANCE

# class teacher:
#     def ab(self):
#         print('parent class')
# class std1(teacher):
#     def abc(self):
#         print("student 1")
# class std2:
#     def abcd(self):
#         print('student 2')
# obj1=std1()
# obj2=std2()
# obj1.ab()
# obj1.abc()
# obj2.abcd()

class shape:
    def __init__(self,color) -> None:
        self.color=color
class rectangle(shape):
    def __init__(self, color,length,breadth) -> None:
        super().__init__(color)
        self.length=length
        self.breadth=breadth
    def area(self):
        print(self.length*self.breadth)
class circle(shape):
    def __init__(self, color,pi,radius) -> None:
        super().__init__(color)
        self.pi=pi
        self.radius=radius
    def area1(self):
        print(self.pi*self.radius*self.radius)
class perirect(shape):
    def __init__(self, color,length,breadth) -> None:
        super().__init__(color)
        self.length=length
        self.breadth=breadth
    def peri(self):
        print(2*(self.length+self.breadth))
class pericir(shape):
    def __init__(self, color,pi,radius) -> None:
        super().__init__(color)
        self.pi=pi
        self.radius=radius
    def pecir(self):
        print(2*(self.pi*self.radius))
obj1=rectangle("blue",4,6)
obj2=circle("blue",3,3.14)
obj3=perirect(2,4,5)
obj4=pericir(2,3.14,2)
obj1.area()
obj2.area1()
obj3.peri()
obj4.pecir()





