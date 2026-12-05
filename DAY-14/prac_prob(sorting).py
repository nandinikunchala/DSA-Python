#Linear search
def linear_search(arr,key):
    n=len(arr)
    for i in range(n):
        if arr[i]==key:
            return i
    return -1
arr=[2,4,6,9]
key=4
result=linear_search(arr,key)
if result!=-1:
    print("Element found at index:",result)
else:
    print("Element not found")

#Bubble sort
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[9,5,1,8,2,6,4]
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
arr=[4,8,6,2,9,1]
print(selection_sort(arr))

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
arr=[7,3,9,1,6,2]
print(quick_sort(arr))

#Binary search
def binary_search(arr,key):
    low,high=0,len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[10,20,30,40,50,60,70]
key=60
result=binary_search(arr,key)
if result!=-1:
    print("Element found at index:",result)
else:
    print("Element not found")