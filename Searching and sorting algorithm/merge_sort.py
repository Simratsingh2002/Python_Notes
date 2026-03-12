def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Recursively sort each half
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    # Merge the sorted halves
    result = merge(left_half, right_half)
    result.reverse()
    return result


def merge(left, right):
    merged = []
    final=[]
    i = j = 0

    # Compare elements from left and right halves and merge them
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append remaining elements from either left or right half
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged




# Example usage
a=[1,3,5,4,2,0]
print(merge_sort(a))