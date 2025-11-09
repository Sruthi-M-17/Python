# s={"sruthi","sreya","sreeja"}
# y={"kunhan","apple"}
# z=s.union(y)
# print(z)

# x={2,4,6,8}
# y={3,5,6,9,2}
# z=x.difference(y)
# l=y.difference(x)
# print(z)
# print(l)

z=[1,2,6,7,9]
y=[2,4,7,8,2]
for i in z:
    if i in y:
        z.append(i)
else:
    if i in z:
        i.append(y)
print(z)
print(y)
