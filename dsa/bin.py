def binary_search(arr,key):
    low=0
    high=len(arr)-1

    while low<high:
        mid=(high+low)//2

        if arr[mid]==key:
            print("found at",mid)
            return

        elif key>arr[mid]:
            low=mid+1
        else:
            high=mid-1
    print("not found")

arr=[1,2,3,4,5,6,7,8,9,10]
binary_search(arr,9
              )