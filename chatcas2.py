import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("hospital_appointments_case_study.csv")
# print(df.head())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.describe())
# print(df["Department"].unique())
# print(df.groupby("City")["AppointmentID"].count())
# print(df["Age"].mean())
# print(df.groupby("City")["Age"].mean())


# print(df.isna().sum())
med_age=df["Age"].median()
df["Age"]=df["Age"].fillna(med_age)
# print(df.isna().sum())

mis_vis=df["Visits"].mean()
df["Visits"]=df["Visits"].fillna(mis_vis)
# print(df.isna().sum())

df["City"]=df["City"].fillna("unknown")
# print(df.isna().sum())

df["DiscountPercent"]=df["DiscountPercent"].fillna(0)
# print(df.isna().sum())


nage=df["Age"].to_numpy()
nfee=df["ConsultationFee"].to_numpy()
# print(nage)
# print(nfee)

# print(np.mean(nage))

# print("max",np.max(nfee))
# print("min",np.min(nfee))
# print(np.argmax(nage))
# print(df.head(20))

# print(df[df["ConsultationFee"]>1500])

df["GrossRevenue"]=df["Visits"]*df["ConsultationFee"]
df["NetRevenue"]=(df["GrossRevenue"]*(1-df["DiscountPercent"]/100))

# print(df.groupby(["Department","City"])["NetRevenue"].sum())

# print(df.groupby("Department")["NetRevenue"].max())

# print(df.groupby("AppointmentID")["NetRevenue"].sum().nsmallest(5))

# ab=df.groupby("Department")["NetRevenue"].sum()
# plt.bar(ab.index,ab.values,color="purple")
# plt.xlabel("Department")
# plt.ylabel("NetRevenue")
# plt.title("department vs NetRevenue")
# plt.show()

# gen_count=df["Gender"].value_counts()
# plt.pie(gen_count,labels=gen_count.index,autopct="%1.1f%%",startangle=45)
# plt.show()

# plt.hist(df["NetRevenue"],bins=5,color="purple",edgecolor="black")
# plt.title("distribution of netrevenue")
# plt.show()


plt.scatter(df["City"],df["Age"])
plt.show()
