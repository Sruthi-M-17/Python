# def myfunction():
#     print("hello world!")
# myfunction()

# def my_fun(fname):
#     print(fname+ " "+ "jkl")

# my_fun("anu")
# my_fun("shibla")
# my_fun("hasna")

# def function(fname,lname):
#     print(fname+ " "+ lname)
# function("gopika","sankar")
# function("ambili","krishna")

# def fun(*colour):
#     print("The colour is ",colour[3])
# fun("blue","green","red","yellow","white")

# def xyz(child1,child2,child3):
#     print("The eldest child is",child2)
# xyz(child1="sruthi",child2="sreya",child3="sravan")

# def hi(**child):
#     print("Child last name is ",child["lname"])
# hi(fname="mariam",midname="ameera",lname="salman")

# def fun(country="india"):
#     print("The Country is ",country)
# fun()
# fun("china")
# fun("korea")
# fun("jappan")
# fun()

# def fun(color):
#     for x in color:
#         print(x)
# fruits=["apple","banana","cherry","mango"]
# fun(fruits)

# def myfun(y):
#     return 9*y
# print(myfun(2))
# print(myfun(4))
# print(myfun(9))
# print(myfun(7))

# def fun(a,/):
#     print(a)
# fun(5)

# def fun(a):
#     print(a)
# fun(a=5)

def fun(*,a):
    print(a)
fun(a=5)

def function(a,b,/,*,c,d):
    print(a + b + c +d) 
function(2,7,c=8,d=6)
