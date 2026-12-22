def buuble_sort(arr):
    n=len(arr)
    for i in range(n-1,-1,-1):
        for j in range (0,i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    print(arr)

arr=[5,1,6,8,2,4,9]
buuble_sort(arr)