"""
'Sorted' means arranged in an orderly way.

It returns a new list containing the items in a sorted state, without modifying the original list or data.


What does it do?
    1. Syntax: sorted(iterable, *, key=None, reverse=False)
    2. It sorts the elements of any iterable (such as a list, tuple, string, set, dictionary, etc.) and always returns a new list.
    3. key parameter: Determines the criterion for sorting (e.g., age, price, length, or case-sensitivity).
    4.reverse=True: Helps in sorting in reverse order (from largest to smallest, or from Z to A).
    5. list.sort() vs sorted():
        5.1 nums.sort() -->  Sorts the original list in-place and returns None.
        5.2 sorted(nums) --> Leaves the original list unchanged and returns a new, sorted list.
"""

scores = [45, 12, 88, 30]

ordered = sorted(scores)
desc_ordered = sorted(scores, reverse=True)

print(ordered)

print(desc_ordered)
print(scores)





"""
1. Sorting a list of names (case-insensitive)
    In Python, uppercase letters (A–Z) come before lowercase letters (a–z). By using 'key=str.lower', 
    you can sort them in standard alphabetical order.
"""

names = ["tanvir", "Uvi", "Abib", "farhan", "Borna"]
clean_sorted = sorted(names, key=str.lower)
print(clean_sorted)





"""
2. Sorting a list of dictionaries or objects based on specific criteria
    Suppose you have a set of products, each with a price and a rating—and you want to sort them by price, from lowest to highest.
"""

products = [
    {"name" : "Mouse", "price" : 900},
    {"name" : "keyboard", "price" : 2500},
    {"name" : "USB Hub", "price" : 1200},
]

by_price = sorted(products, key= lambda item: item["price"])
print(by_price)






"""
3. Sorting words or strings based on their length
"""

words = ["elephant", "cat", "hippopotamus", "dog"]

by_length = sorted(words, key=len)
print(by_length)




"""
***A one-line rule to remember:
    If you want a sorted list without modifying the original data, use 'sorted(data, key=..., reverse=...)'.
"""