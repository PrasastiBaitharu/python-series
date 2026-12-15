#It is a built in datatype that lets us to create immutable sequence of values
#It is same as list but tuple is immutable


student = ("prasasti", 100, "Computer Science")
print(student)
print(student[0])


#To write a single element in tuple we use one comma after the element to identify as tuple
tup = (1,)
print(type(tup))

#If we write this without comma, tuple it is denoted as an integer
tup1 = (1)
print(type(tup1))

#tuple methods
print(student.index(100))
print(student.count(100))