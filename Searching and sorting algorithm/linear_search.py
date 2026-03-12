def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Found the target, return the index

    return -1  # Target not found


# Example usage
my_list = [5, 2, 9, 1, 7]
target_value = 9
result = linear_search(my_list, target_value)
if result != -1:
    print("Target found at index", result)
else:
    print("Target not found in the list.")
