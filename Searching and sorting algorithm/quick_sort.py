def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    # Select a pivot element
    pivot = arr[0]

    # Partition the array
    smaller = [x for x in arr[1:] if x <= pivot]
    greater = [x for x in arr[1:] if x > pivot]

    # Recursively sort the subarrays
    return quick_sort(smaller) + [pivot] + quick_sort(greater)

# Example usage
my_list = [7, 2, 1, 6, 8, 5, 3, 4]
sorted_list = quick_sort(my_list)
print(sorted_list)
