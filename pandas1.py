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

data={
    "name":["Atharv","Abhi","Prithvi"],
    "age":[21,22,20],
    "marks":[99,98,97]
}

df=pd.DataFrame(data)
# print("with default index",df)

df=pd.DataFrame(
    data,
    index=["s1","s2","s3"]

)
# print(df)

# print(df.shape)
# print(df.size)
# print(df.columns)
# print(df.index)
# print(df.dtypes)
# print(df.values)

