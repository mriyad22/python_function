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


"""
Instance - 1. Finding the number closest to a target or desired value
    Suppose a product costs 1000 Taka. If you have several offers or budget options, the 'abs()' function is excellent for determining which one is closest to 1000.
"""
target_price = 1000
offer = [920, 1045, 985, 1150]

closest_offer = min(offer, key=lambda price: abs(price - target_price))
print(f"The closest offer to {target_price} Taka is: {closest_offer}")



"""
Instance - 2. Comparing Floating-Point Numbers (Tolerance / Epsilon Check)
    When working with decimal numbers (floats) in computers, subtle discrepancies in calculations often arise (for example, 0.1 + 0.2 vs 0.3). The `abs()` function is frequently used to verify whether two numbers are approximately equal.
"""
expected_balance = 500.00
actual_balance = 499.996
tolerance = 0.01
print(abs(expected_balance - actual_balance))
if abs(expected_balance - actual_balance) <= tolerance:
    print('The actual balance is within the acceptable tolerance range.')
else:
    print('A discrepancy has been found in the balance!')



"""
Instance - 3. Distance between two points or grid movement in a game or map
    Suppose you want to determine the number of steps taken when a player moves from position (x1, y1) to (x2, y2) on a 2D grid or board game:
"""

start_x, start_y = 2, 5
end_x, end_y = 6, 1

step_x = abs(end_x - start_x)   # 6 - 2 = 4 steps in the x-direction
step_y = abs(end_y - start_y)   # 1 - 5 = 4 steps in the y-direction
total_steps = step_x + step_y

print(f"Total steps taken from ({start_x}, {start_y}) to ({end_x}, {end_y}) is: {total_steps}")




"""
***A one-line rule to remember:
    Whenever a calculation might result in a negative value (–), but you only need the difference or distance, use abs().
"""
