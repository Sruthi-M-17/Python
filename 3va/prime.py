x=int(input("enter the number:"))
fact=1
if x==0:
    print("factorial does not exist")
else:
    for i in range(1,x+1):
        fact=fact*i
print("the factorial is ",fact)


# a=int(input("enter the number:  "))
# if a==1:
#       print("it is not a prime number")
# elif a> 1:
#     for i in range(2,(a//2+1)):
#         if a%i==0 :
#             print("it is not prime number")
#             break
#     else:
    
#         print("it is  prime number")
