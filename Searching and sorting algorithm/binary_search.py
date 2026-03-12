def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid  # Found the target, return the index
        elif arr[mid] < target:
            low = mid + 1  # Target value is in the upper half
        else:
            high = mid - 1  # Target value is in the lower half

    return -1  # Target not found

# Example usage
my_list = [1, 2, 5, 7, 9]
target_value = 5
result = binary_search(my_list, target_value)
if result != -1:
    print("Target found at index", result)
else:
    print("Target not found in the list.")
