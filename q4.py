def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    
    if not isinstance(s, str):
        raise TypeError("Input must be a string.")

    reversed_string = ""  # create an empty string

    # Go through each letter in the string
    for char in s:
        reversed_string = char + reversed_string  # put each letter in front

    return reversed_string  # return the reversed string


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

# Initialize strings
s1 = "Hello World"
s2 = "Python"

# Reverse the string
result1 = string_reverse(s1)
result2 = string_reverse(s2)

# Display the string before and after reversing
print(f"Before reversing: {s1}")
print(f"After reversing:  {result1}\n")  # expected output: "dlroW olleH"

print(f"Before reversing: {s2}")
print(f"After reversing:  {result2}\n")  # expected output: "nohtyP"

