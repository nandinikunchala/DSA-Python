#Linear Search
def linear_search(arr,key):
    n=len(arr)
    for i in range(n):
        if arr[i]==key:
            return i
    return -1
arr=[3,8,4,8,1]
key=4
result=linear_search(arr,key)
if result!=-1:
    print("Element found at index:",result)
else:
    print("Element not found")

#Binary search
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
arr=[3,4,5,6,7]
key=6
print(binary_search(arr,key))

#Bubble sort
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[2,6,1,8,3]
print(bubble_sort(arr))

#Selection sort
def selection_sort(arr):
    n=len(arr)
    for i in range(n):
        min_idx=i
        for j in range(i+1,n):
            if arr[j]<arr[min_idx]:
                min_idx=j
        arr[i],arr[min_idx]=arr[min_idx],arr[i]
    return arr
arr=[3,4,1,8,2]
print(selection_sort(arr))

#Insertion sort
def insertion_sort(arr):
    n=len(arr)
    for i in range(n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr=[3,2,5,1,6]
print(insertion_sort(arr))

#Quick sort
def quick_sort(arr):
    n=len(arr)
    if n<=1:
        return arr
    pivot=arr[n//2]
    left=[]
    middle=[]
    right=[]
    for x in arr:
        if x<pivot:
            left.append(x)
        elif x==pivot:
            middle.append(x)
        else:
            right.append(x)
    return quick_sort(left)+middle+quick_sort(right)
arr=[2,6,1,7,3]
print(quick_sort(arr))

