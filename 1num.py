import numpy as np

# marks=np.array([10,20,30,40,50])
# # new_marks=marks+5
# # print(new_marks)
# print("dimensions:",marks.ndim)

# a=np.array([
#     [10,20,30],
#     [40,50,60]
# ])
# print(a.ndim)
# print(a)

# a=np.array([
#     [[10,20],[30,40]],
#     [[50,60],[70,80]]
# ])
# print(a.ndim)
# print(a)

# a=np.zeros((2,5))
# print(a)

# o=np.ones(4)
# print(o)

# a=np.arange(1,50,2)
# print(a)

# a=np.full((2,5),3)
# print(a)


# a=np.empty((2,5))
# print(a)

a=np.array([
    [10,20,30],
    [40,50,60]
])
# print(a.ndim)
# print(a.shape)
# print(a.size)
# print(a.dtype)
# print(a.itemsize)


# print(a[0,0])
# print(a[0,2])
# print(a[:,1])

# print(a[0:2,0:2])


# b=np.array([10,20,30,40,50,60,70,80,80])
# c=b.reshape(3,-1)
# print(c)


# a=np.array([
#     [10,20,30],
#     [40,50,60]
# ])
# b=a.flatten()
# print(b)

# a=np.array([10,20,30])
# b=np.array([40,50,60])
# c=np.concatenate((a,b))
# print(c)


# a=np.array([10,20,30,40,50,60])
# b=np.split(a,3)
# print(b)


### mathematical operations ####


# a=np.array([10,20,30])
# b=np.array([1,2,3])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a//b)
# print(a%b)
# print(a**2)


# #comparison operator
# print(a>20)
# print(a==20)
# print(a<30)


# marks=np.array([99,88,87,78,94,92])
# result=marks[marks>90]
# print(result)

a=np.array([10,20,30])
b=np.array([1,2,3])
# print(np.add(a,b))
# print(np.subtract(a,b))
# print(np.multiply(a,b))
# print(np.divide(a,b))
# print(np.power(a,b))
# print(np.mod(a,b))
# print(np.floor_divide(a,b))
# print(np.remainder(a,b))
# print(np.sqrt(a))
# print(np.square(b))


# print(np.greater(a,20))
# print(np.less(a,30))
# print(np.greater_equal(a,20))
# print(np.less_equal(a,30))
# print(np.equal(a,10))
# print(np.not_equal(a,10))


print(np.sum(a))
print(np.mean(a))
print(np.median(a))
print(np.min(a))
print(np.max(a))
print(np.std(a))
# print(np.percentile(a))
print(np.var(a))