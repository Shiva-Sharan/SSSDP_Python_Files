class Student:
    def __init__(self, student_id, student_name, course_name, fee):
        self.student_id = student_id
        self.student_name = student_name
        self.course_name = course_name
        self.fee = fee

    def display_details(self):
        print('=========================================')
        print("Student Id ::", self.student_id)
        print('Student name ::', self.student_name)
        print('Course name ::', self.course_name)
        print('Course fee ::', self.fee)

s1 = Student('101', 'shiva', 'DE', '10000')
s2 = Student('102', 'sharan', 'DE', '20000')
s3 = Student('103', 'ram', 'DE', '5000')
print('==================Student_Details=============================')
s1.display_details()
s2.display_details()
s3.display_details()


class BankAccount:

    def __init__(self, account_number, customer_name, balance):
        print('=============================================')
        self.account_number = account_number
        self.customer_name = customer_name
        self.balance = balance
        print('Account Holder ::', self.customer_name)
        print('Initial Balance ::', self.balance)

    def deposit(self, amount):
        self.balance += amount
        print('Deposit ::', amount)

    def withdraw(self, amount):
        if self.balance > amount:
            self.balance -= amount
            print('Withdrawal ::', amount)
        else:
            print('Withdrawal :: Not enough balance')

    def check_balance(self):
        print('Available Balance ::', self.balance)

b1 = BankAccount(1001, 'shiva', 10000)
b1.deposit(5000)
b1.withdraw(10000)
b1.check_balance()

b2 = BankAccount(1002, 'sharan', 20000)
b2.deposit(1000)
b2.withdraw(25000)
b2.check_balance()


class Employee:
    def __init__(self, employee_id, employee_name, designation, salary, department):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.designation = designation
        self.salary = salary
        self.department = department

    def display_employee(self):
        print('==============================================')
        print('Employee ID ::', self.employee_id)
        print('Employee Name ::', self.employee_name)
        print('Designation ::', self.designation)
        print('Department ::', self.department)
        print('Monthly Salary ::', self.salary)

    def calculate_annual_salary(self):
        annual_sal = int(self.salary) * 12
        print('Annual Salary ::', annual_sal)

e1 = Employee(1, 'shiva', 'DE', '15000', 'IT')
e1.display_employee()
e1.calculate_annual_salary()

e2 = Employee(2, 'sharan', 'DA', '25000', 'IT')
e2.display_employee()
e2.calculate_annual_salary()

e3 = Employee(3, 'Shiva', 'TSE', '30000', 'IT')
e3.display_employee()
e3.calculate_annual_salary()


class Product:
    def __init__(self, product_id, product_name, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print('=======================================')
        print('Product ID ::', self.product_id)
        print('Produce Name ::', self.product_name)
        print('Price ::', self.price)
        print('Quantity ::', self.quantity)

    def calculate_total_price(self):
        total_price = int(self.price) * int(self.quantity)
        print('Total price ::', total_price)

p1 = Product(101, 'Laptop', 100000, 2)
p1.display_product()
p1.calculate_total_price()

p2 = Product(102, 'Mobile', 15000, 1)
p2.display_product()
p2.calculate_total_price()

p3 = Product(103, 'Jeans', 500, 10)
p3.display_product()
p3.calculate_total_price()



class Patient:
    def __init__(self, patient_id, patient_name, age, disease, doctor_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.age = age
        self.disease = disease
        self.doctor_name = doctor_name

    def display_patient(self):
        print('========================================')
        print('Patient ID ::', self.patient_id)
        print('Patient Name ::', self.patient_name)
        print('Age ::', self.age)
        print('Disease ::', self.disease)
        print('Doctor ::', self.doctor_name)

    def calculate_consultation_fee(self, fee):
        print('Consultation Fee ::', fee)

p1 =  Patient(1, 'shiva', 22, 'fever', 'sharan')
p1.display_patient()
p1.calculate_consultation_fee(500)

p1 =  Patient(2, 'sharan', 22, 'cold', 'shiva')
p1.display_patient()
p1.calculate_consultation_fee(500)

p1 =  Patient(3, 'ram', 25, 'cough', 'sharan')
p1.display_patient()
p1.calculate_consultation_fee(500)


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_book(self):
        print('====================================')
        print('Title ::', self.title)
        print('Author ::', self.author)
        print('Price ::', self.price)

    def discount_price(self, discount_percent):
        a = int(self.price)
        final_price = a - (a*int(discount_percent)/100)
        print('Final Price ::', final_price)

b1 = Book("python", 'suresh', 100)
b1.display_book()
b1.discount_price(20)

b2 = Book("AI", 'suresh', 500)
b2.display_book()
b2.discount_price(50)

b3 = Book("DSA", 'suresh', 1000)
b3.display_book()
b3.discount_price(70)


class FoodOrder:
    delivery_app = 'Swiggy'

    def __init__(self, customer_name, food_item, price):
        self.customer_name = customer_name
        self.food_item = food_item
        self.price = int(price)

    def display_order(self):
        print('======================================')
        print('Welcome to', self.delivery_app)
        print('Customer Name ::', self.customer_name)
        print('Food item ::', self.food_item)
        print('Price ::', self.price)

    def calculate_bill(self):
        delivery_charges = 50
        final_price = delivery_charges + self.price
        print('Final Price ::', final_price)

f1 = FoodOrder('shiva', 'biryani', 250)
f1.display_order()
f1.calculate_bill()

f2 = FoodOrder('sharan', 'fry piece biryani', 270)
f2.display_order()
f2.calculate_bill()

f3 = FoodOrder('ram', 'chicken 65 biryani', 260)
f3.display_order()
f3.calculate_bill()


class Vehicle:
    showroom_name = 'Mahindra'

    def __init__(self, brand_model,  price):
        self.brand_model = brand_model
        self.price = price

    def display_vehicle(self):
        print('=======================================')
        print('Welcome to', self.showroom_name)
        print('Model ::', self.brand_model)
        print('Price ::', self.price)

v1 = Vehicle('xuvbse6', 2000000)
v1.display_vehicle()

v2 = Vehicle('xuv900', 1200000)
v2.display_vehicle()

v3 = Vehicle('xuv700', 160000)
v3.display_vehicle()

v4 = Vehicle('xuv700-ev', 1500000)
v4.display_vehicle()

v5 = Vehicle('Tractor-756', 1300000)
v5.display_vehicle()


class Course:
    institute_name = 'GantaSoft'

    def __init__(self, course_name, duration, fee):
        self.course_name = course_name
        self.duration = duration
        self.fee = int(fee)

    def display_course(self):
        print('==============================')
        print('Welcome to', self.institute_name)
        print('Course name ::', self.course_name)
        print('Duration ::', self.duration)
        print('Fee ::', self.fee)

    def calculate_discount(self, discount_percent):
        final_price = self.fee - (self.fee * discount_percent/100)
        print('Final Price ::', final_price)


c1 = Course('AI', 3, 10000)
c1.display_course()
c1.calculate_discount(20)

c2 = Course('Python', 3, 5000)
c2.display_course()
c2.calculate_discount(20)

c3 = Course('C', 3, 1000)
c3.display_course()
c3.calculate_discount(20)


class ATM:
    bank_name = 'RAM BANKINGS'

    def __init__(self, customer_name, balance, pin):
        self.customer_name = customer_name
        self.balance = int(balance)
        self.pin = pin
        print('===========================')
        print('welcome to', self.bank_name)
        print(' Hi', self.customer_name)

    def check_balance(self):
        print('Balance ::', self.balance)
        

    def withdraw(self, amount, enter_pin):
        amount = int(amount)
        if self.pin == enter_pin:
            if self.balance > amount:
                self.balance -= amount
                print('Withdrawal ::', amount)
            else:
                print('Insufficient Balance')
        else:
            print('You entered wrong pin')

    def deposit(self, amount):
        amount = int(amount)
        self.balance += amount
        print('Deposit ::', amount)

a1 = ATM('shiva', 10000, 5432)
a1.check_balance()
a1.withdraw(5000, 5432)
a1.deposit(3000)

a1 = ATM('sharan', 25000, 1234)
a1.check_balance()
a1.withdraw(5000, 6534)
a1.deposit(3000)