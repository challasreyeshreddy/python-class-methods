#
# def guidelines(func):
#     print("just checking")
#     def inner(name):
#         func(*args,**kwargs)
#         print("Rule 1: no copying")
#         print("Rule 2: no ai")
#         print("Rule 3 :Do your work")
#         func(*args,**kwargs)
#     return inner
# @guidelines
# def exam(name):
#     print(f"exam started {name} start writing")
# @guidelines
# def login(name):
#     print(f"{name} login successful start the exam ")
# exam("shreyas")
# login("qwerty")
#



#
#
# def upper(func):
#     def inner(name):
#         func(name)
#     return inner
#
# @upper
# def greet(name):
#     return f"Hello {name}"
# print(greet("shreyas"))
# print(greet("iyer"))
# print(greet("swami vivekananda"))

def verification(func):
    def inner():
        func()
    return inner

@verification
def login():
    print("login successful")
login()