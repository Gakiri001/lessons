age = [20, 33, 88, 99, 102, 133, 77]

print("Ages -", age)

#slicing
print(age[-2])

#List slicing in python
print("Age[2:5] - ",age[2:5])
print("Age[2:] - ", age[2:])
print("Age[:] - ",age[:] )

# Add elements to a python list
# 1. using append()
countries = ["kenya", "uganda", "tanzania"]
countries.append("djibouti")
print("countries - ", countries)

#2. Using extend() - Add lists together
murangaSubCounties = ["Kiharu", "kangema"]
kiambuSubCounties = ["gatundu", "thika"]
kirinyagaSubCounties = ["kerugoya", "mwea"]
murangaSubCounties.extend(kiambuSubCounties)
print("Muranga Sub-Counties ->", murangaSubCounties)

#Change list Items
girlfriends = ["Njoki", "Wanjiku", "Nyokabi"]
girlfriends[1] = "Naomi"
print(f"My Girlfriends - {girlfriends}")

# Removing Items from a list using del for 'delete'
del girlfriends[0]
print(f"My current girlfriends - {girlfriends}" )

# Iterating through List
languages = ["java", "javascript", "c", "c++"]

for (index, i) in enumerate (languages, start=1):
    print(f"Language {index} - {i}")

#Python List Comprehension
number = [number * number for number in range(1,6)]
print("Number (1-6) squared:", number)

##TUPLES - A tuple in Python is similar to a list. The difference between the two is that we cannot change the elements of a tuple once it is assigned whereas we can change the elements of a list.


greetins1 = ("hello")
print("Variable type for greetins1 - ",type(greetins1))

greetins2 = ("hello",)
print("Variable type for greetins2 - ",type(greetins2))

chan2024 = ("kenya", 1, "uganga", 22, "Tanzania", 345)
print("chan2024 - ",chan2024)
#chan2024[0] = "nigeria" - Immutable(cannot be changed after they are created)!!!
print("Fist element in the tuple: ",chan2024[0])

#Python Tuple Methods
#1. count()
#2. index()
kitchen = ("mug", "plate", "spoon", "mug")
print("How many 'mugs' -",kitchen.count("mug"))
print("spoon index", kitchen.index("spoon"))