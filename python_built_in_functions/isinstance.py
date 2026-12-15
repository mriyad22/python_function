"""
'isinstance' stands for "Is an Instance of"
—in other words, "Does this object belong to a specific class or type?"
It returns 'True' not only if the object is an instance of that exact class,
but also if it belongs to a child class or subclass (due to inheritance).



What does it do?
    1. Syntax: isinstance(object, classinfo)
    2. Returns 'True' if 'object' is an instance of 'classinfo' (or any of its subclasses); otherwise, it returns 'False'.
    3. You can check multiple types at once: by providing a tuple (e.g., `(int, float)`) as 'classinfo',
       the function will return 'True' if the object matches any of the types in the tuple.

    4. A note on booleans: In Python, 'bool' is actually a subclass of 'int' ('issubclass(bool, int)' evaluates to 'True').
       Consequently, 'isinstance(True, int)' returns 'True'—this is an important detail to keep in mind!
"""

print(isinstance(10, int))               # True (10 is an integer)
print(isinstance("hello", str))          # True (String type)
print(isinstance(3.14, (int, float)))    # True (3.14 is a float, which is in the tuple of types)
print(isinstance('hi', (int, float)))    # False ('hi' is not an int or float)


#--> It also returns True if it is a subclass:
class Animal: pass
class Dog(Animal): pass

d = Dog()
print(isinstance(d, Dog))    # True (d is an instance of Dog)
print(isinstance(d, Animal)) # True (d is also an instance of Animal, since Dog is a subclass of Animal)


#--> Since bool is a subclass of int:
print(isinstance(True, int)) # True (True is an instance of bool, which is a subclass of int)








"""
Instance - 1. Safely handling messy data or inputs passed to a function
    Suppose a function might receive either a single string or number, or alternatively, a list of such items. 
    You can easily determine how to proceed by using 'isinstance()'.
"""

def format_tags(tags):
    if isinstance(tags, str):
        return [tags.strip()]
    elif isinstance(tags, (list, tuple, set)):
        return [str(tag).strip() for tag in tags]
    else:
        raise TypeError("'tags' must be a str, list, tuple, or set.")

result = format_tags("  python  ")
print(result)  # ['python']
print(format_tags(["ai", " ml ", " data "]))  # ['ai', 'ml', 'data']






"""
Instance - 2. Extracting specific types of values from a mixed list
    Suppose a list contains a mix of numbers, text, and 'None'—and you want to find the sum of only the numbers.
"""

mixed_data = [10, "N/A", 25.5, None, 14.5, "error"]

#--> It is a good idea to include 'not isinstance(x, bool)' to prevent 'True' from being added as an 'int'.
numbers = [
    x for x in mixed_data
    if isinstance(x, (int, float)) and not isinstance(x, bool)
]

print(sum(numbers))







"""
3. Why is 'isinstance(x, int)' better than 'type(x) == int'?
    This is because 'type(x) == int' can often be too restrictive, 
    especially when inheritance or custom types are involved (for example, with 'bool' or custom subclasses of 'int'). 
    In Python, using 'isinstance()' is the standard and recommended practice for type checking.



***A simple rule of thumb:
    Use 'isinstance(obj, TypeOrTuple)' to determine whether an object belongs to a specific type (or any of its subclasses/descendants).
"""
print("https://github.com/mriyad22")