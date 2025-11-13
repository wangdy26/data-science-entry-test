def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

    # Check if both x and y are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap the values of x and y
    x, y = y, x

    # Return swapped values
    return x, y


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

# Initialize values for swapping
x1, y1 = "Apple", 10
x2, y2 = 9, 17

# Swap values
result1 = swap(x1, y1)
result2 = swap(x2, y2)

# Display values before and after swapping
print(f"Before swapping: ({x1}, {y1})")
print(f"After swapping: {result1}\n") # expected output: -1

print(f"Before swapping: ({x2}, {y2})")
print(f"After swapping: {result2}\n") # expected output: (17, 9)
