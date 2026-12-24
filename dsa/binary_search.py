def binary_search(arr,key):
    low=0
    high=len(arr)-1

    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            print("element found at ",mid)
            return

        elif key>arr[mid]:
            low=mid+1
        else:
            high=mid-1
    print("element not found")
binary_search(arr,2)