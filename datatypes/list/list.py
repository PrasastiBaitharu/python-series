#List can store different type of elements 
#It is a built in datatype to store set of values
#List is mutable in python - We can access the value and also we can change the value

marks = [20,10,50,30,40,60]
print(marks)
print(marks[0])
print(marks[1])
print("Length of marks are: ", len(marks))

student = ["Prasasti", 100, "Computer science"]
print(student)
student[0] = "Harry"
print(student)

#List Slicing
print(marks[1:6])

#List methods doesn't return anything, It return None
marks.append(70)
marks.sort() #marks.sort(reverse=True) Sorts in decending order
marks.reverse()
marks.insert(3,80)
marks.remove(10)
marks.pop(0)
print(marks)