class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def display_details(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks:",self.marks)

st1=student("sreyesh","21",85)
st1.display_details()

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     @staticmethod
#     def is_pass(marks):
#         if marks>40:
#             return ("pass")
#         elif marks<40:
#             return ("fail")
#
# s1=student("xyz",95)
# print(s1.is_pass(s1.marks))
# s2=student("abc",35)
# print(s2.is_pass(s2.marks))
#
# class Twitter:
#     count=0
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def post(self):
#
#     @classmethod
#         def show(cls):
#     @staticmethod
#     def valid(self):
#         pass

# class Twitter:
#     count = 0
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Twitter.count += 1
#
#     def post(self):
#         print(f"{self.name} posted a tweet.")
#
#     @classmethod
#     def show(cls):
#         print(f"Total users: {cls.count}")
#
#     @staticmethod
#     def valid(age):
#         return age >= 18
#
#
#
#
#
#
#



















