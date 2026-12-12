"""
'abs' stands for Absolute. It determines the actual distance or value of a number by disregarding
its sign (+ or -)—essentially representing how far the number is from zero (0).

What does it do?
    1. It removes the negative sign from integers (int) or decimal numbers (float), making them positive.
    2. For complex numbers (e.g., 3 + 4j), it calculates the magnitude (sqrt{a^2 + b^2}), which is always returned as a float.
"""

# To determine the temperature difference or balance gap

temp_yesterday = -5
temp_today = 3
print(abs(temp_yesterday))   # 5 (5 steps away from zero)
print(abs(temp_yesterday - temp_today))     # 8 (Total difference of 8 degrees)

print(abs(-12.75))      # 12.75
print(abs(3 + 4j))      # 5.0   (because sqrt(3^2 + 4^2) = 5.0)