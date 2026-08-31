class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        return self.marks > 40


student1 = Student("Rahul", 65)
student2 = Student("Priya", 35)

print(student1.name, "Passed" if student1.is_passed() else "Failed")
print(student2.name, "Passed" if student2.is_passed() else "Failed")

class Employee:
    company_name = "TechCorp"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name


emp1 = Employee("Rahul")
emp2 = Employee("Priya")

print(emp1.name, emp1.company_name)
print(emp2.name, emp2.company_name)

Employee.change_company("Google")

print(emp1.name, emp1.company_name)
print(emp2.name, emp2.company_name)

class MathOps:

    @staticmethod
    def is_even(num):
        return num % 2 == 0
print(MathOps.is_even(10))
obj = MathOps()
print(obj.is_even(7))

class car:
    def __init__(self,mileage):
        self.mileage=mileage
    wheels=4
    def display_specs(self):
        print(f"mileage:{self.mileage}")
        print(f"no of wheels:{self.wheels}")
c1=car(30)
c1.display_specs()
car.wheels=3
c1.display_specs()

class temperature:
    def __init__(self,celsius):
        self.celsius=celsius
    @staticmethod
    def to_fahrenheit(celsius):
        return (celsius * 9/5) + 32
    def show_conversion(self):
        fahrenheit=temperature.to_fahrenheit(self.celsius)
        print(f"celsius:{self.celsius}")
        print(f"fahrenheit:{fahrenheit}")
temp=temperature(25)
temp.show_conversion()

class Book:
    total_books = 0

    def __init__(self, title, author):
        self.title = title
        self.author = author
        Book.total_books += 1

    @classmethod
    def from_string(cls, book_str):
        title, author = book_str.split("-")
        return cls(title, author)

    @staticmethod
    def is_valid_title(title):
        return len(title) >= 3



if Book.is_valid_title("Python"):
    book1 = Book("Python", "Guido")
    print("Book 1 created")


if Book.is_valid_title("Java"):
    book2 = Book.from_string("Java-James Gosling")
    print("Book 2 created")


if Book.is_valid_title("AI"):
    book3 = Book("AI", "Author")
else:
    print("Invalid title. Book not created.")

print("Total books:", Book.total_books)


class Employee:
    bonus_rate = 0.1

    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def final_salary(self):
        return self.base_salary + (self.base_salary * Employee.bonus_rate)

    @classmethod
    def update_bonus(cls, new_rate):
        cls.bonus_rate = new_rate

    @staticmethod
    def is_valid_salary(sal):
        return sal > 0


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Priya", 60000)

print("Initial salaries:")
print(emp1.name, emp1.final_salary())
print(emp2.name, emp2.final_salary())

Employee.update_bonus(0.2)

print("\nAfter updating bonus:")

print(emp1.name, emp1.final_salary())
print(emp2.name, emp2.final_salary())

print("\nSalary validation:")
print(Employee.is_valid_salary(50000))
print(Employee.is_valid_salary(-1000))


class Course:
    total_students = 0

    def __init__(self, student_name):
        self.student_name = student_name

    def enroll(self):
        Course.total_students += 1
        print(self.student_name, "enrolled successfully.")

    @classmethod
    def show_total(cls):
        print("Total students:", cls.total_students)

    @staticmethod
    def is_eligible(age):
        return age >= 18


student1 = Course("Rahul")
student2 = Course("Priya")
student3 = Course("Amit")

print("Rahul eligible:", Course.is_eligible(20))
print("Amit eligible:", Course.is_eligible(16))

student1.enroll()
student2.enroll()
student3.enroll()

Course.show_total()

class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        if BankAccount.validate_amount(amount):
            self.balance += amount
            print(amount, "deposited successfully.")
        else:
            print("Invalid amount.")

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    @staticmethod
    def validate_amount(amount):
        return amount > 0


account1 = BankAccount("Rahul", 10000)
account2 = BankAccount("Priya", 15000)

print("Bank:", BankAccount.bank_name)

account1.deposit(5000)
account2.deposit(-2000)

print(account1.holder, account1.balance)
print(account2.holder, account2.balance)

BankAccount.change_bank_name("XYZ Bank")

print("\nAfter changing bank name:")
print("Bank:", account1.bank_name)
print("Bank:", account2.bank_name)

print("\nAmount validation:")
print(BankAccount.validate_amount(1000))
print(BankAccount.validate_amount(-500))

class Student:
    passing_marks = 40

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        if self.marks >= Student.passing_marks:
            print(self.name, "Passed")
        else:
            print(self.name, "Failed")

    @classmethod
    def update_passing_marks(cls, new_marks):
        cls.passing_marks = new_marks

    @staticmethod
    def grade_category(marks):
        if marks >= 80:
            return "A"
        elif marks >= 60:
            return "B"
        else:
            return "C"

student1 = Student("Rahul", 75)
student2 = Student("Priya", 45)
student3 = Student("Amit", 55)

print("Before updating passing marks:")

print(student1.name, "Grade:", Student.grade_category(student1.marks))
student1.result()

print(student2.name, "Grade:", Student.grade_category(student2.marks))
student2.result()

print(student3.name, "Grade:", Student.grade_category(student3.marks))
student3.result()

Student.update_passing_marks(50)

print("\nAfter updating passing marks to 50:")

print(student1.name, "Grade:", Student.grade_category(student1.marks))
student1.result()

print(student2.name, "Grade:", Student.grade_category(student2.marks))
student2.result()

print(student3.name, "Grade:", Student.grade_category(student3.marks))
student3.result()