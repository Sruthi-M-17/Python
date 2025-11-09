# s1={4,1,5,7,6}
# s2={7,8,5,4,2}
# s3=s1.difference(s2)
# s4=s2.difference(s1)
# print(s3)
# print(s4)

 #COMMON ELEMENT 

# x={"lion","lilly","lotus"}
# y={"apple","ally","ant"}
# print(x not in y,"There is no common element")

#CONCATENATE

# dict1={
# #     1:10, 
# #     2:20
# # }
# # dict2={
# #     3:30, 
# #     4:40
# # }
# # dict3={
# #     5:50,
# #     6:60
# }
# # dict4={}
# # for d in (dict1,dict2,dict3):
# #   dict4.update(d)
# print(dict4)

# dict1.update(dict2|dict3)
# print(dict1)    

#KEYS
                                                                                     
# fruit={
#     "frt1":"apple",
#     "frt2":"banana",
#     "frt3":"cherry",
#     "frt4":"dragon fruit"
# }
# if "frt4" in fruit :
#     print("yes", "frt4" in fruit,"frt4 in dictionary" )

#MAP: KEYVALUE 

# x=["fruit","flower","animal","color"]
# y=["apple","lilly","tiger","white"]
# z={}
# for i in x:
#     for j in y:
#         z[i]=j
#         y.remove(j)
#         break
# print(z)
        
#SORT 

# flower={
#     "R": "rose",
#     "L":"lotus",
#     "O":"orchid"
# }
# x=list(flower.keys())
# x.sort()
# y={i:flower[i] for i in x}
# print(y)

# d1 = {'a':100,"b":200,"c":300}
# d2 = {'a':300,"b":200,'d':400}
# x={}
# x.update(d1)
# x.update(d2)
# for i,j in d1.items():
#  for k,l in d2.items(): 
#        if i==k:
#            t=j+l
#            x.update({i:t})
# print(x)

# color={ "x":"white","y":"black",7:17,"z":"orange",21:2 }
# clr1=[]
# for i in color.values():
#     if isinstance(i,str):
#         if any (i.lower()in 'aeiou' for i in i):
#             clr1.append(i)
# print(clr1)

# x={'fruit':'cherry',
#    'animal':'lion',
#    'flower':"rose"}
# y=[]
# for i in x.values():
#     if isinstance(i,str):
#         if any (i.isalpha() for i in i):
#          y.append(i)
# print(y)

# a={'fruit':'mango',12:34,'animal':'tiger',56:54,'flower':"jasmine"}
# b=[]
# for value in a.values():
#     if isinstance(value,str):
#         if any (i.isalnum() for i in value):
#          b.append(value)
# print(b)
    

# a={'fruit':'mango','12':'34','animal':'tiger','56':'54','flower':"jasmine"}
# b=[]
# for i in a.values():
#     if isinstance(i,str) and i.isnumeric(): 
#          b.append(i)
# print(b)
    

