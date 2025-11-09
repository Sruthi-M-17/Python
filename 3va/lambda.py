# y= lambda a:a+2
# print(y(5))

# x=lambda a,b,c:a*b*c
# print(x(5,8,2))

# def function(n):
#     return lambda a:a*n
# x=function(5)
# print(x(3))

# def function(x):
#     return lambda a:a+x
# s=function(4)
# d=function(9)
# print(s(7))
# print(d(9))

n=[1,2,4,6,9]
print(n)
square=list(map(lambda x:x**2,n))
cube=list(map(lambda x:x**3,n))
print(square)
print(cube)

# n=[1,2,3,4,5,6,7]
# x=7
# y=list(map(lambda x:x*7,n))
# print(y)

# n=[1,2,3,4,5,6,7]
# print(n)
# even=(list(filter(lambda x:x%2==0,n)))
# print(even)
# odd=list(filter(lambda x:x%2,n))
# print(odd)

# x=[1,4,9,16,25,36]
# y=[1,2,3,4,5,6]
# print(x)
# print(y)
# z=list(map(lambda x,y:x+y,x,y))
# print(z)

# x=["abcd","abab","dbca","acdb","bghi","bsdc"]
# y=str(input("enter the word:"))
# for i in x:
#     f=0
#     for k in y:
#         if k not in i:
#             f=1
#             break
#     if f==0:
#          print(i)
        

# l=['alex','anna','sonia','adarsh']
# x='aeiou'
# y=[]
# for i in l:
#     count=0
#     for k in x:
#      if k in i:
#          count+=1
#     if count>1:
#             y.append(i)
# print(y)
            
# x=[['a20','2d3'],['d34',"45d"],['aa','bb']]
# y=[]
# for i in x:
#     count=0
#     for k in i:
#         for j in k:
#             if j.isdigit():
#                 count=count+int(j)
#     y.append(count)
# print(y)       
        

# l=['aa20','b3c','d4x','i5']
# y=[]
# count=0
# for i in l:
#     for k in i:
#         if k.isdigit():
#             count=count+int(k)
#             y.append(i)
# print(count)


l=[0,1,2,5,7,8,4]
sum=0
count=0
for i in  l:
    x=l.index(i)
    if x%2!=0 and i%2!=0:
     sum=sum+int(i)
    elif x%2==0 and i%2==0:
        count=count+int(i)
print(sum)
print(count)


        

        

                                                                                                                                                                                                                                    