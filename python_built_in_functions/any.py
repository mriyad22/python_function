"""
'any' means "at least one."
It checks whether at least one element within an iterable (such as a list, tuple, or set) is 'True' (or "truthy").
It returns 'False' only if all elements are 'False' (or "falsy").

Think of it simply: it functions much like the 'or' operator—'item1 or item2 or item3 ...'.

How does it work?
    1. It evaluates the elements of an iterable as Boolean values ('True'/'False').
    2. If it finds at least one 'True' value, it immediately returns 'True' (without checking the remaining elements—a process known as "short-circuiting").
    3. If all elements are 'False', it returns 'False'.
    4. Special case: If the iterable is empty (e.g., '[]'), 'any([])' returns 'False' (because there are no 'True' elements!).
"""

print(any([False, False, True]))  # True (There is a 'True'
print(any([False, False, False]))  # False (All are 'False')
print(any([0, "", None, "py"])) # True (The string "py" is truthy)
print(any([0, "", None, []])) # False (All are falsy)
print(any([])) # False (Empty iterable is considered False)





"""
Instance - 1. Checking for prohibited or negative values in a list
    Suppose you want to quickly see if there are any negative numbers in a list of amounts or stock items.
"""

transactions = [500, 1200, -50, 300]

has_negative = any(amount < 0 for amount in transactions)

if has_negative:
    print("Warning: The transaction contains a negative value!")
else:
    print("All transactions are positive.")






"""
Instance - 2. Verify whether the password contains at least one number or special character
"""

password = "mySecurePassword7"

has_digit = any(char.isdigit() for char in password)

if has_digit:
    print("The password contains at least one number.")
else:
    print("Include at least one number in the password.")






"""
Instance - 3. Searching for keywords or suspicious terms
    Suppose you want to check whether a message or comment contains certain specific words:
"""

comment = "This link looks link a scam offer"
banned_words = ["spam", "scam", "free-money"]

is_flagged = any(word in comment.lower() for word in banned_words)
print(is_flagged)   # True





"""
***A one-line rule to remember:
    Whenever you want to express that "meeting just one condition is enough," use `any()`.
"""
