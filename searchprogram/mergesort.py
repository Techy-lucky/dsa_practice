# # def merge_sort(arr):
# #     if len(arr) <= 1:
# #         return arr
# #     mid = len(arr) // 2
# #     left = merge_sort(arr[:mid])
# #     right = merge_sort(arr[mid:])

# #     result = []
# #     i = j = 0
# #     while i < len(left) and j < len(right):
# #         if left[i] <= right[j]:
# #             result.append(left[i])
# #             i += 1
# #         else:
# #             result.append(right[j])
# #             j += 1
# #     return result + left[i:] + right[j:]

# # print(merge_sort([50, 30, 10, 20]))

# def merge(arr):
#     if len(arr) <=1:
#         return arr

#     mid = len(arr) //2
#     left = merge(arr[:mid])
#     right = merge(arr[mid:])

#     result =[]
#     i =j =0
#     while i<len(left) and j<len(right):
#         if left[i]<= right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     return result + left[i:] + right[j:]

# print(merge([45,75,23,42]))

def merge(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = merge(arr[:mid])
    right = merge(arr[mid:])

    result = []
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    return result + left[i:] + right[j:]

print(merge([56,78,34,13,6]))