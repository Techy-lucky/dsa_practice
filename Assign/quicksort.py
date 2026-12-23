part_count = 0
swap_count = 0

def quick_sort(arr, low, high):
    global part_count
    if low < high:
        p = partition(arr, low, high)
        part_count += 1  
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


def partition(arr, low, high):
    global swap_count
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            swap_count += 1  

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    swap_count += 1  
    return i + 1


arr = list(map(int, input("Enter elements separated by space: ").split()))
quick_sort(arr, 0, len(arr) - 1)

print("Sorted array:", arr)
print("Partitions:", part_count)
print("Swaps:", swap_count)