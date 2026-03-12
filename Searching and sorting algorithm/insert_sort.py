def insertion_sort(arr):
    for i in range(1, len(arr)):
        current_value = arr[i]
        j = i - 1

        # Move elements greater than current_value one position to the right
        while j >= 0 and arr[j] > current_value:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert the current_value at its correct position
        arr[j + 1] = current_value

# Example usage
my_list = [2, 5, 9, 1, 7]
insertion_sort(my_list)
print(my_list)  # Output: [1, 2, 5, 7, 9]
