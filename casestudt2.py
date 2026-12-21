import numpy as np
import pandas as pd

df=pd.read_csv("sales.csv")

#1
# print(df.head())

#2
# print(df.tail())

#3
# print(df[["Product","Category","Price"]])

#4
# print(df.shape)

#5
# print(df.describe())

#6
# print(df["Product"][df["Price"]>50])

#7
# print(df[df["Category"]=="Electronics"])

#8
# print("total quantity sold: ",df["Quantity"].sum())

#9
# print(df["Price"].mean())

#10
df["Revenue"]=df["Quantity"]*df["Price"]
# print(df["Revenue"].max())

#11
# print(df["Revenue"].sum())

#12
# print(df.sort_values(by="Price",ascending=False))

#13
# print(df.groupby("Category")["Revenue"].sum())

#14
# print(df.groupby("Category")["Revenue"].sum().idxmax())

#15
# print(df.groupby("Category")["OrderID"].count())


#16
# print(df.isna())

#17
# print(df[(df["Quantity"]>2)&(df["Price"]<50)])

#18
df["Discount_price"]=df["Price"]*0.90
# print(df)

#19
# print(df.sort_values(by="Revenue",ascending=False).head(3))

#20
# print(df.loc[df["Revenue"].idxmin()])

#21
df["rank"]=df["Revenue"].rank(ascending=False)
# print(df)

#22
print(df.groupby("Category")["Price"].mean())



