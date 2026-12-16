# Set is the collection of the unordered items
# Each element in the set must be unique & immutable

collection = {1,2,3,3,4,5, "hello", "world", "world"}
print(collection)  #It ignores duplicate values and prints unordered 

collection0 = {}
print(type(collection0)) # This will how dictionary
#Correct way to print the dictionary
collection1 = set()
print(collection1)

#set is mutable but sets element is immutable
collection1.add(1)
collection1.add(2)
collection1.add(2)
collection1.add((1,2,3,))
collection1.remove(2)
print(collection1)
collection1.clear()
print(collection1)

#set.union() #combine both set values and return new
#set.intersection() #combines common values & return new 