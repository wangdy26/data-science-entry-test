def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    
    # Check inputs are numbers
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        raise ValueError("Both num and divisor must be numbers.")
    
    # Check divisor is not zero
    if divisor == 0:
        raise ValueError("Divisor cannot be zero.")

    # Get remainder
    remainder = num % divisor
    
    # Return True if divisible, else False
    if remainder == 0:
        return True
    else:
        return False


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

# Initialize numbers and divisors
num1, divisor1 = 10, 2
num2, divisor2 = 7, 3

# Check if input num is divisible by input divisor
result1 = check_divisibility(num1, divisor1)
result2 = check_divisibility(num2, divisor2)

# Display the divisibility results
print(f"Is {num1} divisible by {divisor1}? {result1}") # expected output: True
print(f"Is {num2} divisible by {divisor2}? {result2}") # expected output: False
