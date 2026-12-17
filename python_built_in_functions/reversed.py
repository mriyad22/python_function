"""
'reversed' means reversed.
It creates an iterator that goes from the end to the beginning, without modifying the original list or string.


In other words, This is the clearest and most memory-efficient way to view or read a sequence or list of items in reverse order.


What does it do?
    1. Syntax: reversed(seq)
    2. It returns a reverse iterator—meaning it does not immediately create an entirely new list; instead,
       it yields values one by one in reverse order when iterated over (e.g., in a loop) or when converted using 'list()' or `"".join()`.

    3. What can it operate on?
        3.1 It works on sequence types—such as 'list', 'tuple', 'str', and 'range'.
        3.2 It also works on any custom class that implements the '__reversed__()' method.
        3.3 It does not work directly on standard 'set' or 'dict' objects (it raises a 'TypeError')
            because they do not have a defined order (in Python 3.8+, one would use 'dict.keys()' or 'reversed(list(d))' instead).

    4. 'list.reverse()' vs 'reversed()':
        4.1 'nums.reverse()' -->  Reverses the original list in-place and returns 'None'.
        4.2 'reversed(nums)' -->  Leaves the original list unchanged and returns an iterator that yields elements in reverse order.
"""

numbers = [10, 20, 30, 40]

rev_items = list(reversed(numbers))
print(rev_items)
print(numbers)  #--> unchanged original list!


#--> Reversed String:
text  = "python"
print("".join(reversed(text)))  # nohtyp




"""
Instance - 1. Displaying recent logs, history, or notifications first

    Suppose a list contains a history of tasks, arranged from oldest to newest. 
    You want to view the most recent tasks first—without changing the order of the original list.
"""

history = [
    "File has been created",
    "Data has been updated",
    "Report has been exported"
]

for item in reversed(history):
    print(".", item)







"""
Instance - 2. Checking for Palindromes (words or sentences)

    A word or sentence that reads the same forwards as it does backwards (e.g., "madam" or "level"):
"""

word = "madam"
is_palindrome = list(reversed(word)) == list(word)
print(is_palindrome)





"""
Instance - 3. Creating a countdown or reverse range
"""

for step in reversed(range(1, 6)):
    print(step)






"""
'nums.reverse()' -->  Reverses the original list in-place and returns 'None'.

1. What does it mean to "reverse the original list in place"?
    'reverse()' is a built-in method for lists (e.g., 'nums.reverse()'). It does not create a new list; 
    instead, it reverses the positions (indices) of the elements within the very list upon which it is called.
"""

nums = [10, 20, 30, 40]
nums.reverse()
print(nums)







"""
2. What does "returns None" mean?

    In Python, methods that modify an object in-place typically do not return a new list or value—instead, they return None.
"""

nums = [10, 20, 30, 40]

result = nums.reverse()
print(result)  # --  None   <-- because reverse() does not return a reversed list
print(nums)  # -- [30, 20, 10]  <-- The original list has been reversed




"""
***A one-line tip to remember:
    Use 'reversed()' if you want to read or access data in reverse order without modifying the original data.
"""