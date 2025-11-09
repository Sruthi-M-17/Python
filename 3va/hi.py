# print("Good Morning")

# a=5
# b=6
# print(a*b)

# a=int(input("ENTER THE NUMBER:"))
# if a%2 == 0:
#     print("even")
# else:
#     print("odd")


# x=[1,2,3,4,5]
# for i in x:
#     if i == 7:
#         print("7 in x")
#         break          #there is no break it will execute else block
# else:
#     print("7 not in x")

#REVERSE

# x=[1,2,3,4,5]
# y=x[::-1]    slicing
# print(y)

# x=[1,2,3,4,5]
# a=[]
# for i in x:
#     a.insert(0,i)
# print(a)

# x=[1,2,3,4,5]
# k=list(reversed(x))
# print(k)


#merge list

# x=[1,2,3,4,5]
# y=[1,8,6,4,9]
# x.extend(y)
# print(x)

# x=[1,2,3,4,5]
# y=[1,8,6,4,9]
# c=[*x ,*y]
# print(c)


# x=[1,2,3,4,5]
# y=[6,3,6,8,9]
# a=[]
# for i in x:
#     a.append(i)
# for j in y:
#     a.append(j)
# print(a)

s = input()       # input string
n = len(s)        # find length of string

print(s[n - 1])  # Correct way to access the n-th character
# print(s[n])  #incorrect way
        
