#Binary search problems
#Find the index of 30 in [10, 20, 30, 40, 50, 60].
def binary_search(arr,key):
    n=len(arr)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[10, 20, 30, 40, 50, 60]
key=30
print(binary_search(arr,key))

#Find the index of 18 in [5, 10, 15, 20, 25, 30].
def binary_search(arr,key):
    n=len(arr)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[5, 10, 15, 20, 25, 30]
key=18
print(binary_search(arr,key))

#Find the index of 12 in [12, 24, 36, 48, 60].
def binary_search(arr,key):
    n=len(arr)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[12, 24, 36, 48, 60]
key=12
print(binary_search(arr,key))

#Find the index of 66 in [11, 22, 33, 44, 55, 66].
def binary_search(arr,key):
    n=len(arr)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[11, 22, 33, 44, 55, 66]
key=66
print(binary_search(arr,key))

#Find the index of 25 in [25].
def binary_search(arr,key):
    n=len(arr)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[25]
key=25
print(binary_search(arr,key))