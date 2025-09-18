print("oyah")

num1 = 55
num2 = 5.3
print(num1) #55
print(num2) #5.3


#LIST
chan = ["Kenya", "Uganda", "Tanzania", 3]
chan[1] = "Angola" #update
chan.append("Nigeria") #add
print(chan)
print(chan[0]) #Kenya

#TUPLES
chan2024 = ("kenya", 1, "uganga", 22, "Tanzania", 345)
print(chan2024)
print(chan2024[0])

#Python Set Data Type
studentID = {112, 113, 114, 114, "mut"} #Does NOT allow duplicates (automatically removes them).
studentID.add(115)
studentID.remove("mut")
#print(studentID[0]) - Unordered (no index access).
print(studentID)

#Dictionary
citiesInAfrica = {"kenya": "Nairobi, Mombasa", "Uganda": "Kampala"}
citiesInAfrica["Tanzania"] = "Dodoma" 
print(citiesInAfrica)

#Python Operators
# 1. Arithmetic operations.
sub = 10 - 5 # 5
print(sub)

#2. Python Assignment operators
x=9
x+=1
print(x)

#3. Python Comparison Operators
compare = 1 == 1
greater = 6 > 1
greaterOrEqualto = 9 >= 1
lesser = 1 >= 9
print("lesser -> ", lesser)
print("greater ->", greater)
print("greaterOrEqualto -> ", greaterOrEqualto)
print("compare -> ", compare)

#4. Python Logical Operators
y=1
logicAnd = y < 5 and y == 1
logicOr = y < 2 or y == 3
logicNot = not(1==1)
print("logicAnd -> ", logicAnd)
print("logicOr -> ", logicOr)
print("logicNot ->", logicNot)

