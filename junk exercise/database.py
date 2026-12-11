# import math
# pi=3 # A'global' variable        #error program
# print("Global pi=",pi")
# def myfunc():
#         pi=4 # A local variable
#         print("pi in myfunc=",pi)
# myfunc()
# print("Global pi=",pi)
# print ("Math pi=",  math.pi)


# x=10
# def blah():
#     global x
#     print("In blah,x=",x)
#     x=20
# print("Initially,x=",x)
# blah()
# print("Post-blah,x=",x)


# max(1,2,3,-34,453,22)   #453
# def our_max(first, *rest):
#     biggest=first
#     for value in rest:
#         if value>biggest:     #error program
#             biggest= value
#     return biggest
# our_max(5,4,3,2,43,2) #43
# first=5 
# rest = (4,3,2,43,2)


# def foo(x=42):
#     print(x)
# def foo2(x,y=10,*Z):
#     print(x,y,Z)

# foo(15)

