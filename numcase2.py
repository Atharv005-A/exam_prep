import numpy as np

sales=np.array([
    [120,150,180],
    [200,170,190],
    [90,110,130],
    [250,230,270]
])

#Q1
print("dimesnion of sales array is ",sales.ndim)
print("shape of sales array is ",sales.shape)

#q2
print("sales of product for all three months: ", sales[1,:])

#q3
print("total sales of each product: ",sales.sum(axis=1))

#q4
print("total sales of each month: ",sales.sum(axis=0))

#Q5
print("average sales of each product : ", sales.mean())

#Q6
print("maximum sales in each month is : ",sales.max(axis=0))

#Q7
print("increase sales by 10 %:",sales*1.10)

#Q8
print("all sales value greter than 180: ",sales[np.greater(sales,180)])

#Q9
print("sorted first product sales: ",np.sort(sales[0]))

#Q10
total=sales.sum(axis=1)
print("total sales is : ",total)
print("product with highest total sale is ",np.argmax(total)+1)