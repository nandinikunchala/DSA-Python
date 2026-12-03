#Bubble sort
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[3,5,4,9,2,10]
result=bubble_sort(arr)
print(result)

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
arr=[30,2,25,10]
print(selection_sort(arr))  

#Insertion sort
def insertion_sort(arr):
    for i in range(1,len(arr)):
            key=arr[i]
            j=i-1
            while j>=0 and arr[j]>key:
                arr[j+1]=arr[j]
                j-=1
            arr[j+1]=key
    return arr
arr=[5,3,4,2,1]
print(insertion_sort(arr))

