def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """

    # Create a new list to store results
    new_lst = []

    # Iterate through each item in the original list
    for item in lst:
        # Check if the item matches the value to find
        if item == find_val:
            # If it matches, append the replacement value
            new_lst.append(replace_val)
        else:
            # Otherwise, append the original item
            new_lst.append(item)

    # Return the new modified list
    return new_lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

# Initialize lists and replacement parameters
list1, value_to_find1, value_to_replace1 = [1, 2, 3, 4, 2, 2], 2, 5
list2, value_to_find2, value_to_replace2 = ["apple", "banana", "apple"], "apple", "orange"

# Replace all occurrences of value_to_find with value_to_replace in the list
result1 = find_and_replace(list1, value_to_find1, value_to_replace1)
result2 = find_and_replace(list2, value_to_find2, value_to_replace2)

# Display the list before and after performing the replacement
print(f"Before replacing {value_to_find1} with {value_to_replace1}: {list1}")
print(f"After replacing {value_to_find1} with {value_to_replace1}:  {result1}\n")  # expected output: [1, 5, 3, 4, 5, 5]

print(f"Before replacing {value_to_find2} with {value_to_replace2}: {list2}")
print(f"After replacing {value_to_find2} with {value_to_replace2}:  {result2}\n")  # expected output: ['orange', 'banana', 'orange']