import numpy as np

marks = np.array([
    [85, 78, 92],
    [67, 88, 75],
    [90, 95, 89],
    [56, 65, 70],
    [78, 82, 80]
])


#Q1
print("marks:",marks)
print("dimensions:",marks.ndim)


#Q2
print("number of student and subject  is ",marks.shape)

#Q3
print("marks obtained by third student is : ",marks[2,:])

#q4
print("dbms marks of all student is : ",marks[:,2])

#Q5
print("total marks obtained by each student : ",marks.sum(axis=1))

#q6
print("average marks in each students: ",marks.mean(axis=0))

#q7
print("highest marks: ",marks.max())
print("lowest marks: ",marks.min())

#Q8
print("after adding 5 grace marks: ",marks+5)

#Q9
print("student who scorred more than 80 marks in python ",marks[marks[:,0]>80])

#q10
print("average marks: ",marks.mean())