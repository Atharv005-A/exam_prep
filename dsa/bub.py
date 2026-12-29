swap=0
def buuble_sort(arr):
    global swap
    n=len(arr)
    for i in range(n-1,-1,-1):
        for j in range(0,i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap+=1

arr=list(map(int,input("array").split()))
buuble_sort(arr)
print(arr)
