import numpy as np
import pandas as pd



# a=np.array([
#     [1,2,34,5,67,65],
#     [25,32,52,54,65,22]])

# zero =np.zeros(10)
# print(zero)

# ones=np.ones(10)
# print(ones)

# ab=np.arange(1,10)
# print(ab)

# d=np.linspace(1,10,5)
# print(d)


# print(a.shape)
# print(a.ndim)
# print(a.size)
# print(a.dtype)


# print(np.max(a))
# print(np.min(a))
# print(np.sum(a))
# print(np.mean(a))
# print(np.std(a))
# print(np.median(a))
# print(np.sort(a))
# print(np.argmax(a))
# print(np.argmin(a))


price=np.array([12,33,22,13,45,66])
quant=np.array([3,1,4,10,22,1])
sales=price*quant
# print(sales)
# print(np.argmax(quant))
# print(np.sort(quant))
# print(price+quant)
# print(price-quant)
# print(price*quant)
# print(price//quant)
# print(price**2)
# print(np.sum(sales))
# print(np.mean(sales))
# print(np.median(sales))
# print(np.std(sales))

# b=np.arange(1,11)
# print(b)
# c=b.reshape(2,5)
# print(c)

# result=price[price>41]
# print(result)


# num=np.arange(1,51)
# even=num[num%2==0]
# odd=num[num %2!=0]
# print(even)
# print(odd)

# marks=pd.Series([99,98,97,96,95,94,93,92,88])
# print(marks)

# marks=pd.Series(
#     [99,88,55],
#     index=["ath","abhi","prithvi"]
# )
# print(marks)


# student=pd.DataFrame({
#     "name":["Atharv","abhi","prithvi"],
#     "marks":[99,88,33],
#     "age":[22,23,21],
#     "city":["sangli","latur","kolhapur"]

# })
# print(student)
# print(student.shape)
# print(student.ndim)
# print(student.size)
# print(np.max(student["marks"]))

df=pd.read_csv("sales.csv")
# print(df.head(10))
# print(df.columns)
# print(df.describe())
# print(df[["Product","Price"]])
print(df.iloc[0:2])