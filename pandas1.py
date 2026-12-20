import pandas as pd 

###### Series #############

# marks=pd.Series([85,78,92,67,88])
# print(marks)

# marks=pd.Series(
#     [95,92,96],
#     index=["py","dbms","dsa"]
# )
# print(marks["py"])
# print(marks["dbms"])

# print(marks.index)
# print(marks.values)
# print(marks.dtype)
# print(marks.size)
# print(marks.shape)

# print(marks.iloc[0])
# print(marks.iloc[2])



#### Data Frame ######

# data={
#     "name":["Atharv","Abhi","Prithvi"],
#     "age":[21,22,20],
#     "marks":[99,98,97]
# }

# df=pd.DataFrame(data)
# print("with default index",df)

# df=pd.DataFrame(
#     data,
#     index=["s1","s2","s3"]

# )
# print(df)

# print(df.shape)
# print(df.size)
# print(df.columns)
# print(df.index)
# print(df.dtypes)
# print(df.values)



df=pd.read_csv("sales.csv")
# print(df)
# print(df.head())
# print(df.tail())
# print(df.loc[0])
# print(df.shape)
# print(df.ndim)
# print(df.index)
# print(df.columns)
# print(df.info)
# print(df.describe())
# print(df[["Product","Price"]])
# print(df.iloc[0:5])

# print(df[df["Price"]>50])
# print(df[df["Category"]=="Electronics"])

# print(
#     df[
#         (df["Category"]=="Electronics")&
#         (df["Price"]>50)
#     ])

df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

df["Discount"]=df["Revenue"]*0.10
df["FinalAmount"]=df["Price"]-df["Discount"]

# print(df)

# print(df["Quantity"].sum())
print(df["Price"].mean())
print(df["Price"].min())
print(df["Price"].max())
print(df["OrderID"].count())
print(df["Category"].unique())
print(df["Category"].value_counts)