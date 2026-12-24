def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            print("element is found at ",i)
            return
    print("element not found")

arr=[1,34,56,3,6,8,3]
linear_search(arr,0)