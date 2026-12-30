# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n - 1):
#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#     return arr

# print(bubble_sort([50, 30, 10, 20]))

# def bubblwsort(arr):
#     n = len(arr)
#     for i in range(n -1):
#         for j in range(n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#     return arr

# print(bubblwsort([23,54,12,65]))

# def bubble(arr):
#     n= len(arr)
#     for i in range(n -1):
#         for j in range(n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#     return arr

# print(bubble([14,64,2,5]))

def bubble(arr):
    n = len(arr)
    for i in range(n-1):
        for j in range(n - 1-i):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]

    return arr

print(bubble([5,6,3,1]))