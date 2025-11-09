x=int(input("enter the number:"))
temp=x
rev=0
while x > 0:
    rem=x%10
    rev= rev*10+rem
    x=x // 10
if x==rev:
    print("it is palindrome")
else:
    print("it is not palindrome")

