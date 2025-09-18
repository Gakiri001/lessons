#Sets - A set is a collection of unique data. That is, elements of a set cannot be duplicated.
#for example,
#Suppose we want to store information about student IDs. Since student IDs cannot be duplicated, we can use a set.

nationalID = {1234, 5656, 7878, 1234}
print("National Id sets", nationalID)

vowels = {"a", "e", "i", "o", "u", 5}
print("Vowels", vowels)

# In Python, set is an unordered collection of unique elements.

# This means Python does not preserve the order in which you added elements.

# When you print a set, Python arranges its elements in whatever order it finds efficient (depending on hashing).

# Hashing -  print(hash("a")) - Hashing is a process of converting data (like a number, string, or object) into a fixed-size value called a hash using a hash function. A hash function takes input (say "apple") and produces a number (like 93284732)

# Add and Update Set Items in Python - Sets are mutable. However, since they are unordered, indexing has no meaning. We cannot access or change an element of a set using indexing or slicing. Set data type does not support it.

#Add
africa = {"kenya", "uganda", "Tanzania"}
print("Before appending(adding)", africa)
africa.add("nigeria")
print("After appending(adding)", africa)

#Update
companies = {"Joy Millers", "Fugo", "Kienyeji"}
techComapies = {"Global Junction", "Teach2Give", "Jitu", "Teach2Give"}
companies.update(techComapies)
print("Kampuni's - ", companies)

#Remove an Element from a Set - discard()
cities = {"Nairobi", "Mombasa", "Kisumu", "Eldoret"}
print(f"Initial set {cities}")
cities.discard("Eldoret")
print(f"Updated set {cities}")

#iterate
for index, city in enumerate(cities, start=1):
    print(f"City no {index}: {city}")

#Find Number of Set Elements
oddNumbers = {1,3,5,7,9}
print("The Odd numbers", oddNumbers)
print("The Length is", len(oddNumbers))

#Python Set Operations - Python Set provides different built-in methods to perform mathematical set operations like union, intersection, subtraction, and symmetric difference.

#1. Union of Two Sets - We use the | operator or the union() method to perform the set union operation.
form2West = {10,20,30}
form2East = {10, 22, 33}

print("Joining ising '|': ",form2West | form2East)
