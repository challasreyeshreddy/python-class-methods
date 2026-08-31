class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)


s1 = Student("Rahul", 20, 85)
s1.display_details()


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Updated Balance:", self.balance)


account = BankAccount("Rahul", 5000)
account.deposit(2000)


class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def increment_salary(self, amount):
        self.salary += amount
        print("Updated Salary:", self.salary)


emp = Employee(101, "Rahul", 30000)
emp.increment_salary(5000)




class Employee:
    company = "Infosys"
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company
print(Employee.company)
Employee.change_company("TCS")
print(Employee.company)


class Bank:
    bank_name = "SBI"
    @classmethod
    def change_bank(cls, new_bank):
        cls.bank_name = new_bank
print(Bank.bank_name)
Bank.change_bank("HDFC")
print(Bank.bank_name)


class Hospital:
    hospital_name = "City Hospital"
    @classmethod
    def change_hospital(cls, new_name):
        cls.hospital_name = new_name
print(Hospital.hospital_name)
Hospital.change_hospital("Apollo Hospital")
print(Hospital.hospital_name)


class Voting:
    @staticmethod
    def is_eligible(age):
        if age >= 18:
            print("Eligible to Vote")
        else:
            print("Not Eligible")
Voting.is_eligible(20)
Voting.is_eligible(16)



class MovieTicket:
    @staticmethod
    def ticket_price(age):
        if age < 12:
            return 100
        elif age <= 60:
            return 200
        else:
            return 150
print("Ticket Price: ", MovieTicket.ticket_price(10))
print("Ticket Price: ", MovieTicket.ticket_price(25))
print("Ticket Price: ", MovieTicket.ticket_price(65))


class DeliveryService:
    @staticmethod
    def delivery_charge(amount):
        if amount >= 500:
            return 0
        else:
            return 50
print("Delivery Charge: ", DeliveryService.delivery_charge(600))
print("Delivery Charge: ", DeliveryService.delivery_charge(300))