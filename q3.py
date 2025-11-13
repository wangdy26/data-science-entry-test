def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    
    # Check if the key exists in the dictionary
    if key in dct:
        # Display current and new value for the key
        print(
            f"Key '{key}' exists. "
            f"Original: {{'{key}': {dct[key]}}}, "
            f"updating to: {{'{key}': {value}}}"
        )
    else:
        # Display message for new key-value pair
        print(
            f"Key '{key}' does not exist. "
            f"Adding new key-value: {{'{key}': {value!r}}}"
        )
    
    # Update the dictionary with the new value
    dct[key] = value
    
    # Return the updated dictionary
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

# Initialize dictionaries
dict1 = {}
dict2 = {"age": 25}

# Update dictionaries with new key-value pairs
updated_dict1 = update_dictionary(dict1, "name", "Alice")
updated_dict2 = update_dictionary(dict2, "age", 26)

# Display the dictionary after the update
print(f"Updated dictionary: {updated_dict1}") # expected output: {'name': 'Alice'}
print(f"Updated dictionary: {updated_dict2}") # expected output: {'age': 26}