"""
Imagine a scenario where an external entity reads or modifies a simple variable of an object (such as 'user.age' or 'rect.area'),
while internally, you perform validation (e.g., ensuring age cannot be negative) or calculate the value dynamically.

The 'property()' function allows you to expose these operations with the syntax of a simple variable,
sparing the external code from the overhead of explicit method calls (like 'get_area()' or 'set_age()').

In other words, Using an attribute like a variable in Python.

What does it do?
    1. Syntax: 'property(fget=None, fset=None, fdel=None, doc=None)'
    2. It is typically used as the '@property' decorator:
        2.1 '@property' (getter): Defines what is returned when an attribute is accessed (e.g., 'obj.x').
        2.2 '@x.setter' (setter): Defines the logic for validation or modification when a value is assigned to an attribute (e.g., 'obj.x = val').
        2.3 '@x.deleter' (deleter): Defines the behavior when an attribute is deleted (e.g., 'del obj.x').

    3. If only a getter is defined (using '@property'), the attribute becomes effectively read-only; any attempt to perform a direct assignment—such as 'obj.area = 100'—will result in an 'AttributeError'.
"""


"""
1. As a Function
    You define your getter, setter, and deleter methods first, 
    then pass them into property() at the bottom of the class.
"""

class Product:
    def __init__(self, price):
        self._price = price     #--> Single underscore indicates that this attribute is intended for internal use (conventionally "protected").

    def get_price(self):
        return self._price

    def set_price(self, value):
        if value < 0:
            raise ValueError("'price' cannot be negative.")
        self._price = value

    def del_price(self):
        print("Deleting price...")
        del self._price

    #--> Bind the method to the 'price' property
    price = property(get_price, set_price, del_price, "Product price property")

item = Product(50)
print(item.price)   #--> Calls get_price()-> 50

item.price = 75     #--> Calls set_price(75)
print(item.price)

del item.price      #--> Calls del_price()
print(item.price)






"""
2. As the @property decorator
    Using @property is syntactic sugar for the exact same behavior, 
    keeping method names clean without polluting the class namespace with get_ and set_ methods. 
"""

class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        #--> Product price property
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('price cannot be negative')
        self._price = value

    @price.deleter
    def price(self):
        print("Deleting price....")
        del self._price

item = Product(700)
print(item.price)

item.price = 100
print(item.price)

del item.price
print(item.price)





"""
3. another Example
    You define your getter, setter, and deleter methods first, 
"""

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15°C)!")
        self._celsius = value

    @property
    def fahrenheit(self):
        #--> computed property: performs calculations without needing to be saved separately.
        return (self._celsius * 9 / 5) + 32

temp = Temperature(25)
print(temp.celsius)
print(temp.fahrenheit)

temp.celsius = -300
print(temp.fahrenheit)







"""
Instance - 1. Preventing negative values for bank accounts or product prices

    Someone might mistakenly set the price of a product to -500. By applying conditions using 'property()' and
    '@price.setter', such errors can be caught right at the outset.
"""

class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, amount):
        if amount < 0:
            raise ValueError("'price' cannot be negative.")
        self._price = amount

item = Product("Headphone", 1500)
print(item.price)

item.price = -500
print(item.price)






"""
Instance - 2. "Dynamic properties" derived from multiple fields (e.g., full name or age)

    Suppose you store 'first_name' and 'last_name' separately, but you want to easily access the 'full_name'
    —and have the 'full_name' update automatically whenever the 'first_name' changes!
"""

class Employee:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

emp = Employee("Shadow", "show")
print(emp.full_name)    #--> Shadow show

emp.first_name = "It's shadow"
print(emp.full_name)



"""
3. Changing underlying logic without breaking existing code
    Suppose a class originally had a simple 'radius' variable, 
    which is accessed as 'obj.radius' in countless places throughout your codebase. 
    Later, you realize that the radius should never be zero or negative. 
    Instead of modifying the code in all those external locations, you can simply add '@property' and '@radius.setter' 
    within the class to enforce this rule.
"""






"""
A one-line rule of thumb:
    Use 'property()' (or '@property') whenever you want something to appear as a simple variable (like `obj.x`) from the outside, while actually encapsulating specific rules or calculations internally.
"""