"""
Hash Function

Think of a hash as a kind of digital fingerprint or a box number.
It represents a large string or tuple as an integer, allowing a computer to perform comparisons or searches much more quickly.



What does it do?
    1. Syntax: hash(object)
    2. It returns an integer hash value for a hashable object.
    3. Fundamental rule: If two objects are equal (a == b), their hash values must also be equal (hash(a) == hash(b)).
       (For example, hash(1) == hash(1.0), because 1 == 1.0.)

    4. Mutable objects are not hashable: Types like list, dict, and set cannot be hashed
       because they are mutable (resulting in a `TypeError: unhashable type`).
       This is because if the value of an object changes, its "fingerprint" or position would also change.

    5. Security/Session Note: For security reasons in Python (due to "hash randomization"),
       the hash values for strings, bytes, or certain other objects may differ each time a program is run.
       Therefore, the 'hash()' function should not be used for storing passwords; the 'hashlib' module should be used instead.
"""

print(hash("python"))  # Example output: 1234567890123456789 (will vary each time the program is run)
print(hash(1) == hash(1.0)) # True (because 1 == 1.0)
print(hash((1, 2, 3)))  # Tuples are hashable because they are immutable.

# The following will result in a TypeError:
# hash([1, 2, 3])              # TypeError: unhashable type: 'list'







"""
Instance - 1. Verifying whether a value can serve as a dictionary key or a set element
    To function as a key in a dictionary or an item in a set, an object must be "hashable." 
    When working with dynamic data, it is often necessary to check whether a given object is hashable.
"""

candidates = ["user_q", (10, 20), [1, 2], {"id":1}]

for item in candidates:
    try:
        hash_value = hash(item)
        print(f"{item!r} -> hashable (hash value: {hash_value})")
    except TypeError:
        print(f"{item!r} -> unhashable (cannot be used as a dictionary key or set element)")







"""
Instance - 2. Using objects of custom classes in sets or dictionaries ('__hash__' and '__eq__')
    You can store objects of your own custom classes in a set or use them as keys in a dictionary, 
    provided that you correctly define the '__eq__()' and '__hash__()' methods. 
    Typically, this involves computing the hash of a tuple containing the attributes used to determine equality.
"""

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

p1 = Point(1, 2)
p2 = Point(1, 2)

unique_points = {p1, p2}
print(len(unique_points)) # Output: 1 (because p1 and p2 are considered equal and have the same hash value)





"""
***A one-line rule to remember:
    For anything that is immutable and comparable, you can use 'hash()' to obtain an integer representation—and this is the foundation for the fast lookups in 'dict' and 'set'.
"""