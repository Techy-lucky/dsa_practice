# # arr = [10,20,30,40,50]
# # key = 40

# # # mid = 30
# # # mid = 40

# # def binerysearch(arr,key):
# #     low = 0
# #     high = len(arr) - 1

# #     while low<=high:
# #         mid = (low + high) // 2 
# #         if arr[mid] == key:
# #             return mid
# #         elif key > arr[mid]:
# #             low = mid + 1
# #         else:
# #             high = mid -1 

# # print(binerysearch(arr,key))

# arr = [1,2,3,4,6]
# key = 4

# def binerysearch(arr,key):
#     low = 0
#     high = len(arr) - 1

#     while low <= high:
#         mid = (low + high)//2
#         if arr[mid] == key:
#             return mid
#         elif key > arr[mid]:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return -1

# print(binerysearch(arr,key))

arr = [3,5,6,7,8,9]
key = 6

def binarysearch(arr,key):
    low = 0
    high = len(arr) -1

    while low<=high:
        mid = (low + high)//2
        if arr[mid] == key:
            return mid
        elif key > arr[mid]:
            low = mid +1
        else:
            high = mid -1
    return -1

print(binarysearch(arr,key))