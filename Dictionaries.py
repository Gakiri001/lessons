# Dictionaries - Python dictionary is an ordered collection (starting from Python 3.7) of items. It stores elements in key/value pairs. Here, keys are unique identifiers that are associated with each value.

ripeColors = {"banana": "yellow", "coffee": "red", "lemons": "orange"}
print("Ripe fruit colors: ", ripeColors)
# Keys - banana, coffee, lemons
# values - yellow, red, orange

#Add elements in a dictionary
ripeColors["cucumber"]= "green"
print("Updated ripe colors dictionary:", ripeColors)

#Change Value of Dictionary
pocketmoney={"Eric": 1000, "Izoh": 700, "Kwiri": 1500}
print("Current monies -", pocketmoney)
del pocketmoney["Eric"]
pocketmoney["Kwiri"] = 2000
print("Updated Monies", pocketmoney)
# del pocketmoney
# print("update -3 :", pocketmoney)

#Dictionary Membership Test
churchGoers = {"Kimani": 100, "Ichungwa": 133, "kasongo": 199}
print("kasongo" in churchGoers) # - Trues
print(199 in churchGoers) # - false

# Iterating Through a Dictionary
squares = {1:1, 2:4, 3:9, 4:16, 5:25, 6:36}
for index, i in enumerate (squares, start=1):
    print(f"key index {index}: {i}") # Prints the keys
    print(f"value index {index}: {squares[i]}") # Prints the values