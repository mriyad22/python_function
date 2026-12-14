"""
'bool' is derived from "Boolean"—a type that has only two possible values: 'True' or 'False'.
In Python, almost every value possesses an inherent "truthiness":
if something exists or is considered active, it evaluates to 'True'; if it is empty or null, it evaluates to 'False'.


What does it do?
    1. It converts the provided value into a Boolean ('True' or 'False').
    2. If no argument is passed, 'bool()` returns 'False'.
    3. It is easiest to remember the "falsy" values; in Python, the following are generally considered 'False':
        3.1 'False' and 'None'
        3.2 All forms of zero: '0', '0.0', '0j'
        3.3 Empty collections or sequences: '""' (an empty string), '[]', '()', '{}', (an empty dictionary), 'set()'

    4. "Truthy" values: Almost everything else—anything not included in the list above—evaluates to 'True'.
    Examples include '" "' (even a string containing a single space is 'True!'), '[0]', '{"a": 1}', and '-1'.
"""

print(bool())   # False (No argument passed)
print(bool(0))  # False (Zero is falsy)
print(bool(42)) # True (Non-zero integer is truthy)
print(bool(-7)) # True (Negative integer is truthy)

print(bool(True))   # True (Boolean True is truthy)
print(bool(False))  # False (Boolean False is falsy)
print(bool(""))   # False (Empty string is falsy)
print(bool(" "))  # True (String with a space is truthy)
print(bool([]))   # False (Empty list is falsy)
print(bool([False]))    # True (List with one element, even if it's False, is truthy)
print(bool(None)) # False (None is falsy)








"""
1. Cleaning up messy values provided by users or received from an API
    For instance, a setting or a form might sometimes return "yes" / 1 / "true," and at other times return None or "". 
    You can use 'bool()' to quickly determine whether a value is actually present.
"""

user_bio = ""
nickname = "Shadow"

print(f"Is bio?: {bool(user_bio)}")
print(f"Is nickname?: {bool(nickname)}")







"""
Instance - 2. Storing the result of a condition as an explicit True/False value
    Often, storing whether a list or a result is empty—directly as a True/False value in a variable—makes the code easier to read.
"""

unread_notifications = ['new message', 'friend request']
has_unread = bool(unread_notifications)

if has_unread:
    print("You have unread notifications.")
else:
    print("All notifications have been read.")








"""
Instance - 3. Controlling the behavior of bool() in custom classes (__bool__ or __len__)
    You can also define how objects of your own custom classes are evaluated as True or False when passed to bool(). 
    If a class contains a __bool__() method, that method is called; otherwise, the __len__() method is checked.
"""

class Cart:
    def __init__(self, items):
        self.items = items

    def __bool__(self):
        ## If there is at least 1 item in the cart, we will consider the cart "active/filled" (True)
        return len(self.items) > 0

empty_cart = Cart([])
active_cart = Cart(["Book", "Pen"])

print(bool(empty_cart))   #False
print(bool(active_cart))    #True






"""
***A one-line rule to remember:
    If you want a direct True/False answer to the question "Is there anything there, or is it empty/blank?", use 'bool()'.
"""