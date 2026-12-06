#Insertion sort
#Sort [5, 3, 4, 1, 2] using Insertion Sort.
def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr=[5, 3, 4, 1, 2]
print(insertion_sort(arr))

#Sort [8, 4, 6, 2] using Insertion Sort in ascending order.
def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr=[8, 4, 6, 2]
print(insertion_sort(arr))

#ort [10, 5, 3, 8, 2] using Insertion Sort in ascending order.
def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr=[10, 5, 3, 8, 2]
print(insertion_sort(arr))
