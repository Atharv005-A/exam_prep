import numpy as np
import pandas as pd

# # data={
# #     "Name":["Atharv","Abhi","Prithvi","Samyak"],
# #     "Age":[21,22,np.nan,21],
# #     "Marks":[99,98,97,np.nan]
# # }

# # df=pd.DataFrame(data)
# # # print(df)

# # # print(df.isnull())
# # # print(df.notnull())
# # # print(df.isnull().sum())
# # # print(df.dropna())
# # df["Age"]=df["Age"].fillna(df["Age"].mean())

# # df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
# # print(df)

# df=pd.read_csv("sales.csv")
# # print(df.sort_values(by="Price",ascending=False))

# # print(df.sort_values(by=["Category","Price"],ascending=[False,True]))


# data={
#     "name":["Atharv","Abhi","Prithvi"],
#     "Marks":[99,98,77]
# }

# df=pd.DataFrame(data,index=[3,1,2])
# # print(df)
# # print(df.sort_index())
# print(df.sort_index(ascending=False))


# marks=pd.Series([85,92,76,92,60])
# # print(marks.rank())
# # print(marks.rank(ascending=False))
# print(marks.rank(method="min"))


# s1=pd.Series([10,20,30],index=["A","B","C"])
# s2=pd.Series([5,15,25],index=["B","C","D"])
# print(s1.add(s2,fill_value=0))
# print(s1.sub(s2,fill_value=0))
# print(s1.mul(s2,fill_value=0))
# print(s1.div(s2,fill_value=1))

# df1=pd.DataFrame(
#     {
#     "Math":[80,90],
#     "Science":[70,85]},
# index=["A","B"])


# df2=pd.DataFrame({
#     "Math":[10,20],
#     "English":[15,25]
# },
# index=["A","C"])

# print(df1+df2)


# df1=pd.DataFrame({
#     "Name":["Atharv","Abhi"],
#     "Marks":[99,98]
# })

# df2=pd.DataFrame({
#     "Name":["Prithvi","Samyak"],
#     "Marks":[88,78]
# })

# result=pd.concat([df1,df2],ignore_index=True)
# print(result)


# df1=pd.DataFrame({
#     "Name":["Atharv","Abhi"]
# })

# df2=pd.DataFrame({
#     "age":[21,22]
# })

# result=pd.concat([df1,df2],axis=1)
# print(result)


# stud=pd.DataFrame({
#     "Studid":[1,2,3],
#     "Name":["Atharv","Abhi","Anvit"]
# })

# mark=pd.DataFrame({
#     "Studid":[1,2,4],
#     "Marks":[68,78,90]
# })

# result=pd.merge(stud,mark,on="Studid",how="outer")
# print(result)


sales=pd.DataFrame({
    "Product":["Mouse","Keyboard","Monitor"],
    "Price":[500,1500,10000]
})

supplier=pd.DataFrame({
    "Product":["Mouse","Monitor"],
    "Supplier":["ABC","XYZ"]
})

result=pd.merge(sales,supplier,on="Product",how="outer")
print(result)