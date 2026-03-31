"""Create variables of every basic datatype — int, float, str, bool, list, tuple, set, dict. Print each one along with its type using type().

Think: what makes a tuple different from a list?"""

a=9
b=3.14
c="hello"
d=True
a1=[1,2,3,4]
b2=(1,2,3,4)
c1={1,2,3,2,3}
d1={"animal":"dog","colot":"brown"}
print(type(d))
# c[0]="H" #this will give an error strings are immutable
# b2.append(8) #this will give an type error(Attribute error)
d1.get("animal")
# print(d1.get("breed"))#none
# print(d1["breed"])#key error

"""Challenge 4 — Dict operations
Create a dict of 3 employees {name: salary}. Then:

Add a new employee
Update an existing salary
Delete one employee using del
Loop through and print every name and salary"""

dict1={"Alice":50000,"Bob":60000,"Charlie":55000}
ddict1={"Alice":50000,"Bob":60000,"Charlie":55000}ict1["james"]=4000
dict1.update({"james":9000})
del dict1["Bob"]
dict1.get("king")
for i,j in dict1.items():
    print(i,j)
    print(i)
"""Create this structure and print the second student's second subject mark:"""
students = {
    "Alice": {"marks": [88, 92, 76], "city": "Toronto"},
    "Bob":   {"marks": [55, 67, 80], "city": "Vancouver"}
}
print(students["Bob"]["marks"][1])
"""using loop"""

for student,details in students.items():
    print(student)
    for i,j in details.items():
        print(i,j)
"""from the above i want to take the marks of the second subject and do average"""
for student,details in students.items():
    print(student)
    for i,j in details.items():
        sum=0
        if i=="marks":
products = {
                "laptop": 75000,
                "mobile": 30000,
                "tablet": 45000,
                "monitor": 15000,
                "keyboard": 2000
            }

user = int(input("enter the price"))
found = False
for i, j in products.items():
    if j == user:
        print(i)
        found = True
if not found:
    print("not found")

"""merge two dicts"""
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"d": 4, "e": 5, "f": 6}
merged={}
for i,j in dict1.items():
    merged[i]=j
for i,j in dict2.items():
    merged[i]=j
print(merged)

"""Merge Dictionaries but Add Values if Keys Repeat"""

dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 5, "c": 15, "d": 40}
merged={}
for i,k in dict1.items():
    merged[i]=k
for i,j in dict2.items():
    if i in merged:
        merged[i]+=j
    else:
        merged[i]=j
print(merged)

"""Convert dict → list of tuples and list of tuples → dict"""
data = {"x": 10, "y": 20, "z": 30}
new=[]
for i,j in data.items():
    new.append((i,j))
print(new)
s=[("x", 10), ("y", 20), ("z", 30)]
new={}
for i, j in s:
    new[i]=j
print(new)
"""frequency count of characters in a string using dict"""
s1 = "mississippi"
freq = {}
for ch in s1:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
print(freq)

sentence = "the sun rises in the east and the sun sets in the west"
words = sentence.split()
new = {}
for word in words:
    if word in new:
        new[word] += 1
    else:
        new[word] = 1
print(new)

s22 = "mississippi"
max_key = ""
count = 0
freq = {}
for ch in s22:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

for i, j in freq.items():
    if j > count:
        count = j
        max_key = i
print(max_key, count)

