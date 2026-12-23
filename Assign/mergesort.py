part_count = 0
comp_count = 0

def merge_sort(arr):
    global part_count
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    part_count += 1  

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    global comp_count
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        comp_count += 1  
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

arr = [28, 17, 44, 5, 10, 81, 11]
sorted_arr = merge_sort(arr)

print("Original array:", arr)
print("After Merge Sort:", sorted_arr)
print("Partitions:", part_count)
print("Comparisons:", comp_count)