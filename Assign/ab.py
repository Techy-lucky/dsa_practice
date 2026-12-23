def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def Binary_Search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1


    return -1

arr = list(map(int, input("Enter elements separated by space: ").split()))

Bubble_Sort(arr)
print("Sorted array:", arr)

key = int(input("Enter element to search: "))
pos = Binary_Search(arr, key)

if pos != -1:
    print(key, "found at index", pos)
else:
    print(key, "not found in the array")

