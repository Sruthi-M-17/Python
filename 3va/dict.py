# Fam={
#     "child1" : {
#         "Name" : "sruthi",
#         "year" : 2004 

#         },
#         "child2" : {
#             "Name" :"sreya",
#             "year" : 2007
#         },
#         "child3" : {

#         "Name" : "sravan",
#         "year" : 2009
#     }
# }

# print(Fam)


# child1= {
#         "name":"sruthi",
#         "year":2007
#     }
# child2={
#     "name":"sreya",
#     "year":2004
# }
# child3={
#     "name":"sreesha",
#     "year": 2009
# }
# Fam={
#     "child1":child1,
#     "child2":child2,
#     "child3":child3
# }
# print(Fam)

# Fam={
# "child1": {
#         "name":"sruthi",
#         "year":2007
#     },
# "child2":{
#     "name":"sreya",
#     "year":2004
# },
# "child3":{
#     "name":"sreesha",
#     "year": 2009
# },
# }
# print(Fam["child1"]["year"])

Fam={
"child1": {
        "name":"sruthi",
        "year":2007
    },
"child2":{
    "name":"sreya",
    "year":2004
},
"child3":{
    "name":"sreesha",
    "year": 2009
},
}
for x,obj in Fam.items():
     print(x)

     for y in obj:
        print(y+":",obj[y])