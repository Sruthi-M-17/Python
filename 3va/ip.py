#STR TO DICT

# x=str(input("enter the string:"))
# y={}
# for i in x:
#     if i not in y:
#         y[i]=1
#     else:
#         y[i]=y[i]+1
# print(y)

#ODD EVEN

a=str(input("enter the string:")) 
y={"even":0,"odd":0}
for i in a:
    if i.isnumeric():
        i=int(i)
        if i%2==0:
            y["even"]=y["even"]+1
        else:
            y["odd"]=y["odd"]+1
print(y)



# n=int(input("enter the no: of values:"))
# z=[]
# x={"even":0,"odd":0,"zero":0}
# for i in range(n):
#     value=int(input("enter the value:"))
#     z.append(value)
#     if i==0:
#         x["zero"]=x["zero"]+1
#     elif i%2==0:
#         x["even"]=x["even"]+1
#     else:
#         x["odd"]=x["odd"]+1
# print(x)



        
                        

