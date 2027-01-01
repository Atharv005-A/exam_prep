import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("retail_sales_case_study.csv")
# print(df.head())
# print(df.tail())
# print("rows",df.shape[0])
# print("columns",df.shape[1])
# print(df.dtypes)
# print(df.describe())
# print(df["Category"].nunique())


# print(df.isna().sum())
me=df["Quantity"].mean()
df["Quantity"]=df["Quantity"].fillna(me)
# print(df.isna().sum())

med=df["UnitPrice"].median()
df["UnitPrice"]=df["UnitPrice"].fillna(med)


df["DiscountPercent"]=df["DiscountPercent"].fillna(0)

df["City"]=df["City"].fillna("unknown")
# print(df.isna().sum())

arr=df["Quantity"].to_numpy()
# print(arr)

# print(np.sum(arr))

# print("maximum",np.max(arr))
# print("minimum",np.min(arr))

# print(np.argmax(arr))

# print((df["Quantity"]>5))



df["GrossSales"]=df["Quantity"]*df["UnitPrice"]
df["NetSales"]=(df["GrossSales"]*(1-df["DiscountPercent"]/100))

# print("total gross",df["GrossSales"].sum())
# print("total net sales",df["NetSales"].sum())

# print(df.groupby("Category")["GrossSales"].sum())

# city_sales=df.groupby("City")["NetSales"].sum()
# # print(city_sales.idxmax())

# prod_sales=df.groupby("Product")["NetSales"].sum()
# # print("top 5 products based on net sales ",prod_sales.nlargest(5))

# avg_sales=df.groupby("Category")["NetSales"].mean()
# print(avg_sales)

# tot_sales=df.groupby("Category")["NetSales"].sum()
# plt.bar(tot_sales.index,tot_sales.values,color="purple")
# plt.xlabel("Category")
# plt.ylabel("netsales")
# plt.show()

plt.scatter(df["Quantity"],df["NetSales"])
plt.xlabel("quantity")
plt.ylabel("netsales")
plt.grid()
plt.show()

# plt.hist(df["NetSales"],bins=5)
# plt.show()