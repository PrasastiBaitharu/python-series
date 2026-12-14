#Dictionary store the value in the format of key and value
#key can be anything but not list and dict becoz they both are mutable, and shouldn't be mutable
#Dictionary is mutable, unordered, and don't allow duplicate key

info = {
    "name" : "Pragyan",
    "age" : 19,
    "subjects": ["Python", "C", "Java"],
    "topics" : ("Dict", "set"),
    "is_adult" : True,
    "marks" : 98.05
}

print(info)
info["name"] = "Pragyanmayee" # We can change the value of the key in the dictionary
info["surname"] = "Moharana"  #We can add the new key value pair in the dictionary
print(info["name"])
print(info["surname"])


#Nested dictionary
student = {
    "name" : "Pragyan",
    "subject_marks" : {
        "phy" : 98,
        "chem" : 97,
        "math" : 90
    }
}

print(student)
print(student["subject_marks"])
print(student["subject_marks"]["phy"]) #Accessing the nested dictionary value


# Dictionary methods
print(student.keys())
print(list(student.keys())) # Typecasting to list
print(student.values())
print(student.items())
print(student.get("name2")) # If key doesn't exist it returns none while student["name2"] gives the error
student.update({"city": "Sambalpur"})
print(student)