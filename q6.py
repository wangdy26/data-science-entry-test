def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """

    # Initialize index
    i = 0
    # Loop through list until end or first negative is found
    while i < len(lst):
        if lst[i] < 0:
            return lst[i] # return first negative found
        i += 1 # increment index

    return "No negatives" # return if no negatives found


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

# Initialize lists
list1 = [3, 5, -1, 7, -2, 8]
list2 = [2, 10, 7, 0]

# Find first negative numbers in the lists
result1 = find_first_negative(list1)
result2 = find_first_negative(list2)

# Display the results of first negative numbers found
print(f"First negative in {list1}: {result1}")  # expected output: -1
print(f"First negative in {list2}: {result2}")  # expected output: No negatives
