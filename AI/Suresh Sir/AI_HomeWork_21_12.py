class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
    # getter
    def get_balance(self):
        print(f'Current Balance :: {self.__balance}')
    # setter
    def set_balance(self, new_balance):
        if new_balance > 0:
            self.__balance = new_balance
            print('Updated Balance ::', self.__balance)
        return 'Invalid Balance'
    def del_balance(self):
        del self.__balance
        print('Balance Deleted')

b1 = BankAccount('shiva', 10000)
b1.get_balance()
b1.set_balance(15000)
b1.del_balance()

print('======================================================')

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def read_sal(self):
        print('Employee Salary ::', self.__salary)

    def update_sal(self, sal):
        if sal > 0:
            self.__salary = sal
            print('Updated Salary ::', self.__salary)
        else:
            print('Invalid Salary')

    def del_sal(self):
        del self.__salary
        print('Salary deleted')

e1 = Employee('shiva', 10000)
e1.read_sal()
e1.update_sal(15000)
e1.del_sal()

print('======================================================')

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def read_marks(self):
        print('Marks ::', self.__marks)

    def update_marks(self, new_marks):
        if new_marks >= 0  and new_marks  <= 100:
            self.__marks = new_marks
            print('Updated Marks ::', self.__marks)
        else:
            print('Invalid Marks')

    def del_marks(self):
        del self.__marks
        print('Makrs deleted')

s1 = Student('shiva', 95)
s1.read_marks()
s1.update_marks(97)


class Product:
    def __init__(self, product_name, price):
        self.__product_name = product_name
        self.__price = price

    def read_product(self):
        print('Product name ::', self.__product_name)
        print('Price ::', self.__price)

    def update_price(self, price):
        if price > 0:
            self.__price = price
            print('Updated price ::', self.__price)
        else:
            print('Invalid price')

    def del_price(self):
        del self.__price
        print('Price deleted')

p1 = Product('Belt', 100)
p1.read_product()
p1.update_price(200)
p1.del_price()


print('======================================================')

class User:
    def __init__(self, username, email, mobile):
        self.__username = username
        self.__email = email
        self.__mobile = mobile

    def get_username(self):
        print('Username ::', self.__username)

    def get_email(self):
        print('Email ::', self.__email)

    def get_mobile(self):
        print('Mobile ::', self.__mobile)

    def set_user(self, name):
        if name != '':
            self.__username = name
        else:
            print('Username should not be empty')

    def set_email(self, email):
        if '@' in email:
            self.__email = email
        else:
            print('Invalid Email')

    def set_mobile(self, mobile):
        if len(mobile) == 10:
            self.__mobile == mobile
        else:
            print('Invalid mobile')

u1 = User('shiva', 'shiva@gmail.com', '6278628359')
u1.get_username()
u1.get_email()
u1.get_mobile()
u1.set_user('sharan')
u1.set_email('sharan@gmail.com')
u1.set_mobile('9087654323')