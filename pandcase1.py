import pandas as pd

df=pd.read_csv("sales.csv")
df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

#Q1
# print(df.head(10))

#Q2
# print(df[["Product","Price"]])

#Q3
print(df.iloc[-3:])

#Q4
# print(df[df["Price"]>100])

#Q5
# print(df[df["Category"]=="Furniture"])

#Q6
# print(df["Revenue"].sum())

#Q7
# print(df["Price"].mean())

#Q8
print(df.loc[df["Revenue"].idxmax()])



