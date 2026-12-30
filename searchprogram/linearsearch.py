# arr = [1,2,56,7,34,56,734,56]
# key = int(input("enter the search variable : "))

# def linearsearch(arr,key):
#     for i in range(len(arr)):
#         if arr[i] == key:
#             print(f"{key} is found at {i} index")
#     return -1

# linearsearch(arr,key)


arr = [4,6,6,7,8,9]
key = 7

def linersearch(arr,key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

print(linersearch(arr,key))