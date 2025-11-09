x=[1221,"malayalam","abba","anu","alex",123321]
list=[]
for i in x:
         if type(i)==int:
              x=i
              rev=0
              while  x>0:
                   rem=x%10
                   rev=rev*10+rem
                   x//=10
                   if rev==i:
                    list.append(rev)
         elif type(i)==str:
                if i==i[::-1]:
                 list.append(i)
print(list)

