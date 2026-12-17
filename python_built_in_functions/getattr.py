"""
'getattr' stands for "Get Attribute."
Typically, we access attributes using dot notation—for example, 'obj.name'.
However, when the attribute name is stored as a string or within a variable (e.g., field_name = "name"),
writing 'obj.field_name' directly will cause Python to look for an attribute literally named "field_name,"
rather than using the value stored inside that variable.
This is precisely where 'getattr(obj, field_name)' comes in handy!



What does it do?

    1. Syntax: getattr(object, name, [default])
    2. It searches for and returns an attribute or method with the given name (a string) from the specified object.
    3. If the attribute is not found:
        3.1 If a 'default' value is provided, it returns that value (without raising an error).
        3.2 If no 'default' value is provided, it raises an 'AttributeError'.

    4. Interesting note: If the attribute is a function or a method, 'getattr()' returns the method itself
    —which can then be called by adding '()' after it!
"""

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def greet(self):
        return f"Hello, I am {self.name}"

s = Student('Shadow', "A+")

attr_name = "grade"
print(getattr(s, 'grade'))
print(getattr(s, 'age', 'Attribute not found!'))    # default value provided

# Defining a method and then calling it:
method = getattr(s, 'greet')
print(method())
print(getattr(s, 'greet')())   # Directly calling the method using getattr()







"""
Instance - 1. Sorting or filtering by any field based on user preference
    Suppose you have a list containing several product or user objects. 
    A user might want to sort them by "price" at one time, and by "rating" at another. 
    This can be handled very cleanly using 'getattr()'.
"""

class Product:
    def __init__(self, title, price, rating):
        self.title = title
        self.price = price
        self.rating = rating

items = [
    Product('Keyboard', 1500, 4.8),
    Product('Mouse', 800, 4.5),
    Product('Monitor', 12000, 4.7),
]

sort_by = 'price'  # This could be dynamically set based on user input
sorted_items = sorted(items, key=lambda item: getattr(item, sort_by))

for p in sorted_items:
    print(f"{p.title}: {p.price} Taka, Rating: {p.rating}")








"""
Instance - 2. Safely retrieving values from configuration or form data (avoiding crashes)
    Suppose an object may or may not contain attributes like 'timeout' or 'retries'. 
    By providing a third argument (a default value) to 'getattr()', the program can retrieve that default value instead of crashing.
"""

class Config:
    host = "localhost"

cfg = Config()

timeout = getattr(cfg, 'timeout', 30)  # Default timeout is 30 seconds.
host = getattr(cfg, 'host', '127.0.0.1')    #The host is in the cfg, so it will find 'localhost'.

print(f"Connecting to {host} with timeout = {timeout} seconds")






"""
3. Dynamically invoking methods using command or action names
    For example, in a bot or command handler, when a user sends a "start" or "stop" command, the corresponding method can be invoked:
"""

class Player:
    def play(self):
        return "Music is playing..."

    def pause(self):
        return "Music is paused."

player = Player()
command = input("Enter command (play/pause): ").strip().lower()

action = getattr(player, command, None) # If the command doesn't exist, it will return None.
if callable(action):  # Check if the retrieved attribute is callable (i.e., a method)
    print(action())  # Call the method
else:
    print(f"No such command: {command}")










"""
***A one-line rule to remember:
    When an attribute name is stored as a string or in a variable, use 'getattr(obj, "name", default)' instead of the dot (.) operator.
"""