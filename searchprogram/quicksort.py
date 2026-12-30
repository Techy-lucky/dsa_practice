# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     pivot = arr[0]
#     left = []
#     right = []

#     for i in range(1, len(arr)):      # start from 1, 0 is the pivot
#         if arr[i] <= pivot:
#             left.append(arr[i])       # small goes left
#         else:
#             right.append(arr[i])      # big goes right

#     return quick_sort(left) + [pivot] + quick_sort(right)

# print(quick_sort([50, 30, 10, 20]))   # [10, 20, 30, 50]

# def quicksort(arr):

#     if len(arr)<=1:
#         return arr
    
#     pivot = arr[0]
#     left = []
#     right = []

#     for i in range(1,len(arr)):
#         if arr[i] <= pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])

#     return quicksort(left) + [pivot] + quicksort(right)

# print(quicksort([5,6,7,9,4,2]))

def quick(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[0]
    left = []
    right = []

    for i in range(1,len(arr)):
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick(left) + [pivot] + quick(right)

print(quick([6,8,4,3,5]))