def merge_arr(left,right):
    mer_count[0]+=1
    result=[]
    i,j=0,0
    ll=len(left)
    lr=len(right)

    while i<ll and j<lr:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    if i<ll:
        while i<ll:
            result.append(left[i])
            i+=1

    while j<lr:
        while j<lr:
            result.append(right[j])
            j+=1

    return result

def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    par_count[0]+=1
    left_arr=arr[:mid]
    right_arr=arr[mid:]
    left=merge_sort(left_arr)
    right=merge_sort(right_arr)
    return merge_arr(left,right)

arr=list(map(int,input("enter array seprated by spaces").split()))
par_count=[0]
mer_count=[0]
sorted=merge_sort(arr)
print(sorted)
print("merge count:",mer_count)
print("partion count:",par_count)