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


s1=pd.Series([10,20,30],index=["A","B","C"])
s2=pd.Series([5,15,25],index=["B","C","D"])
print(s1+s2)
