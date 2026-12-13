"""
'all' means "all of them."
It checks whether every element in an iterable (such as a list, tuple, or set) is 'True'.
If even a single element is 'False' (or "falsy"), the result will be 'False'.

In simple terms: it works much like the 'and' operator—'item1 and item2 and item3 ...'.


What does it do?
    1. It evaluates each value in an iterable as a Boolean (True/False).
    2. It returns 'True' if all values are 'True'.
    3. It returns 'False' if any value is 'False' (and stops immediately—it does not check the remaining items; this is known as "short-circuiting").
    4. Special rule: If the iterable is completely empty ('[]'), 'all([])' returns 'True'. (This is because there are no 'False' elements!)
"""

print(all([True, True, True]))  # True
print(all([True, False, True]))  # False
print(all([10, "python", [1, 2]]))  # True (all are truthy)
print(all([10, "", [1, 2]]))  # False (empty string is falsy)
print(all([]))  # True (empty iterable is considered True)




"""
Instance - 1. Validating Forms or User Input
    Suppose that in a registration form, filling out all fields is mandatory. You can easily check whether any fields are empty by using `all()`:
"""

fields = ['shadow', 'shadow@python.py', 'strong_password']
is_form_valid = all(field.strip() != "" for field in fields)

if is_form_valid:
    print('All information has been provided correctly.')
else:
    print('Please fill in all the fields.')




"""
Instance - 2. Checking password or data conditions
    Suppose you want to see whether all the numbers in a list are positive.
"""

scores = [85, 92, 78, 95]
all_passed = all(score >= 40 for score in scores)
print(all_passed)   # True

scores_with_fail = [85, 32, 78]
print(all(score >= 40 for score in scores_with_fail)) # False





"""
Instance - 3. Server or Service Health Check
"""

services_up = {
    "database" : True,
    "cache" : True,
    "payment_api" : False
}

if all(services_up.values()):
    print("All services are running smoothly.")
else:
    print("Some services are down. Please check the logs for details.")




"""
***A one-line rule to remember:
    Whenever you want to express that "all conditions must be met," use all().
"""