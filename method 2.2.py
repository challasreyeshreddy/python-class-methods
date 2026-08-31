class Student:
    total_students = 0
    passing_mark = 40

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def result(self):
        return "Pass" if self.marks >= Student.passing_mark else "Fail"

    @classmethod
    def curve_marks(cls, percentage, students):
        for student in students:
            student.marks += student.marks * percentage / 100
            student.marks = min(student.marks, 100)

    @staticmethod
    def letter_grade(marks):
        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        elif marks >= 40:
            return "E"
        else:
            return "F"


students = [
    Student("Ram", 35),
    Student("Prem", 65),
    Student("yesh", 82)
]

Student.curve_marks(10, students)

print("Total students:", Student.total_students)

for s in students:
    print(s.name, s.marks, Student.letter_grade(s.marks), s.result())


class Product:
    tax_rate = 18

    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price

    def final_price(self):
        return self.base_price + (self.base_price * Product.tax_rate / 100)

    @classmethod
    def change_tax_rate(cls, new_rate):
        cls.tax_rate = new_rate

    @staticmethod
    def valid_price(price):
        return isinstance(price, (int, float)) and 0 <= price <= 1000000


products = [Product("Laptop", 50000),
    Product("Phone", 30000),
    Product("Headphones", 2000)]

print("Original tax rate:", Product.tax_rate)

Product.change_tax_rate(20)

for p in products:
    print(p.name, "Final Price:", p.final_price())

print("50000 valid:", Product.valid_price(50000))
print("-100 valid:", Product.valid_price(-100))
print("2000000 valid:", Product.valid_price(2000000))


class Employee:
    min_experience = 3
    valid_departments = ["HR", "Tech", "Admin"]

    def __init__(self, name, experience, department):
        self.name = name
        self.experience = experience
        self.department = department

    def eligible_for_promotion(self):
        return self.experience >= Employee.min_experience

    @classmethod
    def update_promotion_criteria(cls, experience):
        cls.min_experience = experience

    @staticmethod
    def valid_department(department):
        return department in Employee.valid_departments

employees = [
    Employee("Anil", 2, "HR"),
    Employee("Sneha", 4, "Tech"),
    Employee("Vijay", 5, "Admin")
]

Employee.update_promotion_criteria(4)

for e in employees:
    print(
        e.name,
        "Promotion:", e.eligible_for_promotion(),
        "Department valid:", Employee.valid_department(e.department)
    )

print("Sales valid:", Employee.valid_department("Sales"))

class loan:
    interest_rate=0.20
    def __init__(self,borrower,principal):
        self.borrower=borrower
        self.principal=principal
    def total_payable(self):
        return self.principal + (self.principal * loan.interest_rate)
    @classmethod
    def update_interest_rate(cls,new_rate):
        cls.interest_rate=new_rate
    @staticmethod
    def check_eligibility(salary):
        if salary>30000:
            return True
        return False
    def display(self):
        print(f"borrower={self.borrower}")
        print(f"principal={self.principal}")
        print(f"total_payable={self.total_payable()}")
l1=loan("vivek",10000)
l2=loan("sai",15000)

l1.display()
l2.display()

class Course:
    total_courses = 0
    min_duration = 1   # minimum valid duration in hours

    def __init__(self, title, duration):
        self.title = title
        self.duration = duration
        self.enrolled_students = []
        Course.total_courses += 1

    def enroll_student(self, student):
        self.enrolled_students.append(student)

    @classmethod
    def update_min_duration(cls, new_duration):
        cls.min_duration = new_duration

    @staticmethod
    def is_realistic_duration(duration):
        return isinstance(duration, (int, float)) and 0 <= duration <= 1000



c1 = Course("Python Programming", 40)
c2 = Course("Data Science", 60)

c1.enroll_student("Rahul")
c1.enroll_student("Anita")
c2.enroll_student("Vikram")

print("Total courses:", Course.total_courses)
print("Python students:", c1.enrolled_students)
print("Data Science students:", c2.enrolled_students)

Course.update_min_duration(20)

print("Minimum duration:", Course.min_duration)
print("Is 50 realistic?", Course.is_realistic_duration(50))
print("Is -10 realistic?", Course.is_realistic_duration(-10))
print("Is 1500 realistic?", Course.is_realistic_duration(1500))


from datetime import datetime


class Vehicle:
    service_rate = 2.5   # charge per kilometer

    def __init__(self, model, kilometers_run):
        self.model = model
        self.kilometers_run = kilometers_run
        self.service_history = []

    def calculate_service_charge(self):
        return self.kilometers_run * Vehicle.service_rate

    def add_service(self, service):
        self.service_history.append(service)

    @classmethod
    def update_service_rate(cls, new_rate):
        cls.service_rate = new_rate

    @staticmethod
    def is_eligible_for_service(model_year):
        current_year = datetime.now().year
        return current_year - model_year <= 15



v1 = Vehicle("Toyota Corolla", 12000)
v2 = Vehicle("Honda City", 8000)

v1.add_service("Oil change")
v2.add_service("Brake inspection")

print("Charge for", v1.model, ":", v1.calculate_service_charge())
print("Charge for", v2.model, ":", v2.calculate_service_charge())

Vehicle.update_service_rate(3.0)

print("\nUpdated service rate:", Vehicle.service_rate)
print("Charge for", v1.model, ":", v1.calculate_service_charge())
print("Charge for", v2.model, ":", v2.calculate_service_charge())

print("\n2020 vehicle eligible:",
      Vehicle.is_eligible_for_service(2020))

print("2005 vehicle eligible:",
      Vehicle.is_eligible_for_service(2005))

class Inventory:
    total_items = 0
    min_stock_threshold = 5

    def __init__(self):
        self.stock = {}

    def add_stock(self, item, quantity):
        if quantity > 0:
            self.stock[item] = self.stock.get(item, 0) + quantity
            Inventory.total_items += quantity

    def remove_stock(self, item, quantity):
        if item in self.stock and 0 < quantity <= self.stock[item]:
            self.stock[item] -= quantity
            Inventory.total_items -= quantity

    @classmethod
    def update_threshold(cls, new_threshold):
        cls.min_stock_threshold = new_threshold

    @staticmethod
    def is_below_threshold(quantity):
        return quantity < Inventory.min_stock_threshold

    def check_stock(self, item):
        quantity = self.stock.get(item, 0)
        return Inventory.is_below_threshold(quantity)



inv1 = Inventory()
inv2 = Inventory()

inv1.add_stock("Pen", 20)
inv1.add_stock("Notebook", 10)

inv2.add_stock("Pencil", 15)
inv2.add_stock("Eraser", 4)

print("Inventory 1:", inv1.stock)
print("Inventory 2:", inv2.stock)
print("Total items:", Inventory.total_items)

inv1.remove_stock("Pen", 5)

print("\nAfter removing pens:")
print(inv1.stock)
print("Total items:", Inventory.total_items)

Inventory.update_threshold(10)

print("\nNew minimum threshold:", Inventory.min_stock_threshold)
print("Is Notebook stock low?", inv1.check_stock("Notebook"))
print("Is Eraser stock low?", inv2.check_stock("Eraser"))


class HotelRoom:
    base_price = 2000

    def __init__(self, room_number, nights_booked, guest_name):
        self.room_number = room_number
        self.nights_booked = nights_booked
        self.guest_name = guest_name

    def calculate_total_bill(self):
        return self.nights_booked * HotelRoom.base_price

    @classmethod
    def update_base_price(cls, new_price):
        cls.base_price = new_price

    @staticmethod
    def is_valid_nights(nights):
        return isinstance(nights, int) and not isinstance(nights, bool) and nights > 0



r1 = HotelRoom(101, 3, "Arjun")
r2 = HotelRoom(102, 5, "Priya")

print("Room", r1.room_number, "bill:", r1.calculate_total_bill())
print("Room", r2.room_number, "bill:", r2.calculate_total_bill())

HotelRoom.update_base_price(2500)

print("\nUpdated base price:", HotelRoom.base_price)
print("Updated Room 101 bill:", r1.calculate_total_bill())
print("Updated Room 102 bill:", r2.calculate_total_bill())

print("\n3 nights valid:", HotelRoom.is_valid_nights(3))
print("-2 nights valid:", HotelRoom.is_valid_nights(-2))
print("2.5 nights valid:", HotelRoom.is_valid_nights(2.5))


class LibraryMember:
    total_active_members = 0
    borrowing_limit = 3

    def __init__(self, name):
        self.name = name
        self.books_borrowed = 0
        LibraryMember.total_active_members += 1

    def borrow_book(self, book_title):
        if not LibraryMember.is_valid_book_title(book_title):
            print("Invalid book title.")
            return

        if self.books_borrowed < LibraryMember.borrowing_limit:
            self.books_borrowed += 1
            print(self.name, "borrowed:", book_title)
        else:
            print(self.name, "has reached the borrowing limit.")

    @classmethod
    def update_borrowing_limit(cls, new_limit):
        cls.borrowing_limit = new_limit

    @staticmethod
    def is_valid_book_title(title):
        return (
            isinstance(title, str)
            and 1 <= len(title.strip()) <= 100
        )


m1 = LibraryMember("Rahul")
m2 = LibraryMember("Sneha")

m1.borrow_book("Python Programming")
m1.borrow_book("Data Structures")

m2.borrow_book("Machine Learning")

print("\nTotal active members:", LibraryMember.total_active_members)
print("Rahul's books:", m1.books_borrowed)
print("Sneha's books:", m2.books_borrowed)

LibraryMember.update_borrowing_limit(5)

print("\nNew borrowing limit:", LibraryMember.borrowing_limit)

m1.borrow_book("Object Oriented Programming")

print("\nValid title:", LibraryMember.is_valid_book_title("Python Basics"))
print("Empty title:", LibraryMember.is_valid_book_title(""))
print("Invalid type:", LibraryMember.is_valid_book_title(123))

class Member:
    bmi_limit = 25

    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

    def calculate_bmi(self):
        if not Member.is_valid_input(self.height, self.weight):
            return None

        return self.weight / (self.height ** 2)

    def is_fit(self):
        bmi = self.calculate_bmi()

        if bmi is None:
            return False

        return bmi <= Member.bmi_limit

    @classmethod
    def update_bmi_limit(cls, new_limit):
        cls.bmi_limit = new_limit

    @staticmethod
    def is_valid_input(height, weight):
        return (
            isinstance(height, (int, float))
            and isinstance(weight, (int, float))
            and height > 0
            and weight > 0
        )



mem1 = Member("Rahul", 1.75, 68)
mem2 = Member("Anita", 1.60, 75)
mem3 = Member("Vikram", -1.70, 70)

print("Rahul BMI:", round(mem1.calculate_bmi(), 2))
print("Rahul fit:", mem1.is_fit())

print("\nAnita BMI:", round(mem2.calculate_bmi(), 2))
print("Anita fit:", mem2.is_fit())

print("\nVikram input valid:",
      Member.is_valid_input(mem3.height, mem3.weight))

Member.update_bmi_limit(23)

print("\nUpdated BMI limit:", Member.bmi_limit)
print("Rahul fit after update:", mem1.is_fit())
print("Anita fit after update:", mem2.is_fit())

print("\nValid input (1.75, 68):",
      Member.is_valid_input(1.75, 68))

print("Invalid input (-1.75, 68):",
      Member.is_valid_input(-1.75, 68))