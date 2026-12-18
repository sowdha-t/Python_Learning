def add_item(item, my_list=[]):
    my_list.append(item)
    return my_list

print(add_item(10))
print(add_item(20))
print(add_item(30, []))
print(add_item(40))

'''Explain the behaviour
Python evaluates default argument expressions when the function is defined, 
not every time the function is called.
Therefore, the same list object is reused whenever the argument is omitted.
This is why mutable default arguments can cause unexpected behaviour.
'''
def add_item(item, my_list=None):
    if my_list is None:
        my_list = []

    my_list.append(item)
    return my_list

print(add_item(10))
print(add_item(20))
print(add_item(30, []))
print(add_item(40))

'''
Example for Instance, static and class methods
'''
class Vehicle:

    vehicle_count = 0

    def __init__(self, brand):
        self.brand = brand
        Vehicle.vehicle_count += 1

    # Instance method
    def display_brand(self):
        return self.brand

    # Class method
    @classmethod
    def get_vehicle_count(cls):
        return cls.vehicle_count

    # Static method
    @staticmethod
    def validate_brand(brand):
        return isinstance(brand, str) and len(brand) > 0


car1 = Vehicle("Toyota")
car2 = Vehicle("Honda")

print(car1.display_brand())
print(Vehicle.get_vehicle_count())
print(Vehicle.validate_brand("BMW"))


'''
Example for Class level and instance level attributes
'''
class Employee:

    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company


emp1 = Employee("John")
emp2 = Employee("David")

emp1.company = "XYZ Technologies"

Employee.change_company("PQR Technologies")

print(emp1.company)
print(emp2.company)
print(Employee.company)
print(emp1.company)

""" Inheritance Concept"""
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")
        super().show()


class C(A):
    def show(self):
        print("Class C")
        super().show()


class D(B, C):
    def show(self):
        print("Class D")
        super().show()

print(D.__mro__)
obj = D()
obj.show()