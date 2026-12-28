arr = [5,9,17,23,25,45,59,63,71,89]
key  = int(input("enter the search value : "))
for i in arr:
    if arr[i] == key:
        print(f"key found {i}")
    