import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales.csv")
# print(df.head(5))
# print(df.isna().sum())
# mean_price=df["Price"].mean()
# df["Price"]=df["Price"].fillna(mean_price)
# print(df.isna().sum())

# high_50=df[df["Price"]>50]
# # print(high_50)

# # re=df[df["Category"]=="Electronics"]
# # print(re)

# result=df[
#     (df["Price"]>50)&
#     (df["Quantity"]>1)
# ]
# # print(result)

df["Revenue"]=df["Price"]*df["Quantity"]
# # print(df.head())


# ab=df.sort_values("Price",ascending=False)
# # print(ab)


# # df["rank"]=df["Revenue"].rank(ascending=False)
# # print(df.sort_values("rank"))

# df["rank"]=df["Price"].rank(ascending=False)
# print(df.sort_values("rank"))

# print(df["Price"].max())
# print(df["Price"].min())

# ind=df["Price"].idxmax()
# print(df.loc[ind])

# print(df.groupby("Category")["Revenue"].sum())
# print(df.groupby("Category")["Price"].mean())


# print(df.groupby("Category")["Revenue"].max())

# print(df.groupby("Category")["Revenue"].min())

# print(df.describe())
# print(df.groupby("Category")["Revenue"].agg(["sum","max","min","mean","median","count"]))


# print(df["Category"].value_counts())

# plt.bar(df["Category"],df["Revenue"])
# plt.xlabel("category")
# plt.ylabel("revenue")
# plt.title("category vs Revenue")
# plt.grid()
# plt.show()

# ree=df.groupby("Category")["Revenue"].sum()
# plt.bar(ree.index,ree.values,color="purple")
# plt.xlabel("Category")
# plt.ylabel("revenue")
# plt.title("category vs revenue")
# plt.show()


# plt.scatter(df["Quantity"],df["Price"])
# plt.xlabel("quantity")
# plt.ylabel("price")
# plt.title("quantity vs price")
# plt.grid()
# plt.show()

# plt.plot(df["Quantity"],df["Revenue"],color="purple")
# plt.xlabel("quantity")
# plt.ylabel("revenue")
# plt.title("quantity vs revenue")
# plt.grid()
# plt.show()

# ab=df["Category"].value_counts()
# plt.pie(ab.values,labels=ab.index)
# # plt.xlabel("category")
# # plt.ylabel("count")
# plt.show()

# marks=[99,10,77,5,74,44,23,98,56]
# plt.hist(marks,bins=4)
# plt.show()