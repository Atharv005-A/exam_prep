# import pandas as pd
# import numpy as np

# data={
#     "name":["Atharv","Abhi","Anvit","Abhi"],
#     "marks":[98,97,96,97]
# }

# df=pd.DataFrame(data)
# # print(df.duplicated())
# # print(df.drop_duplicates())
# # print(df.duplicated(keep="first"))
# # print(df.duplicated(keep=False))
# # print(df.duplicated(subset=["marks"]))
# # print(df.drop_duplicates(subset=["marks"]))
# print(df.drop_duplicates(inplace=True))