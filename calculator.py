#sum of printing x no of printing elements

# def a(x):
#     for i in range(x):
#         print(i)
#
# a(5)


# def a(x):
#     for i in range(x):
#         if i%2==0:
#          print(i)
# a(5)

# def a(x):
#     for i in range(x):
#         if i%2==1:
#             print(i)
# a(5)

# def a(x,y):
#     z=(x+y)
#     if (z%2==0):
#         print(x,y)
#
# a(2,4)

# def a(x):
#     for i in range (1,11,2):
#         print(x*i)
#
# a(2)



def table(x):
    for  i  in range (1,11):
        print(i*x)


def a(**x):
    # add=x+y
    # print(add)
    table(**x)
a(x=5)


