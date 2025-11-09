# s=int(input("enter the no:"))
# if s>=500:
#     rem=s//500
#     print("500 is in",rem)
#     s=s-rem*500
# if s>=200:
#     rem=s//200
#     print("200 is in",rem)
#     s=s-rem*20
# if s>=100:
#     rem=s//100
#     print("100 is in",rem)
#     s=s-rem*100
# if s>=50:
#     rem=s//50
#     print("50 is in",rem)
#     s=s-rem*50
# if s>=20:
#     rem=s//20
#     print("20 is in",rem)
#     s=s-rem*20
# if s>=10:
#     rem=s//10
#     print("10 is in",rem)
#     s=s-rem*10
    


x=int(input('enter the no:'))
y={500:0,200:0,100:0,50:0,20:0,10:0}
z={}
for i in y.keys():
    rem=x//i
    x%=i
    if rem!=0:
            z.update({i:rem})
print(z)
    

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 