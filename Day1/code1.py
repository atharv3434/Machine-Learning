import re
data1 = "He-is-doing-well-40-30-20-10"
total = 0
list1= data1.split("-")
total = sum(int(i) for i in data1.split("-")[4:])
print("Using Comprehenssion: ",total)
total = 0
total = sum(map(int, data1.split("-")[4:]))
print("Using Map: ",total)

total = 0
for i in list1:
    if i.isdigit():
        total += int(i)
print("Using isdigit function: ", total)

total = 0
for i in list1:
    if i.isnumeric():
        total += int(i)
print("Using isnumeric function: ", total)


data2 = "I-like-20-cakes-for-my-20-birthday"
total1 =0
total1 = sum(int(i) for i in data2.split("-") if i.isnumeric())
print("Numbers in between: ",total1)


data3 = "arun-cse-math=10,sci=20,sci=30"

pattern = r"\d+" 
num = re.findall(pattern, data3)  
total2 = 0
total2 = sum(int(i) for i in num)
print("Using Comprehenssion: ", total2)

total3 = 0
total3 = sum(map(int , num))
print("Using Map: ",total3)

total4 = 0
for i in num:
    total4 += int(i)
print("Using normal loop:", total4)


print("--------------------------------------------------------------------------------------------------")
print()
a = {
   "north" : {"loc": "Delhi", "vals" : [10,20]},
   "south" : {"loc": "BLR", "vals" : [30,40]},
   "east" : {"loc": "Mumbai", "vals" : [50,60]},
   "west" : {"loc": "Kols", "vals" : [70,80]}
 }

print(a)

print("---------------------------------------------------")
print("Example 6")

# 6.1 (Max Value of Zone)
# Maximum value and zone
max_zone = max(a, key=lambda k: max(a[k]["vals"]))
max_value = max(a[max_zone]["vals"])

# 6.2 (Minimum Value of Zone)
min_zone = min(a, key=lambda k: min(a[k]["vals"]))
min_value = min(a[min_zone]["vals"])
print("Maximum:", max_zone)
print("Minimum:", min_zone)

# 6.3) Find the sum of each zone.
result = {k: sum(v["vals"]) for k, v in a.items()}
print(result)

# 6.4) Display all city names having exactly 3 letters.
result1 = [v["loc"] for v in a.values() if len(v["loc"]) == 3]
print(result1)

# Add a new member called total
for v in a.values():
    v["total"] = sum(v["vals"])
print(a)

print("---------------------------------------------------")
print("Example 7")

# Ex7 – List of Dictionaries
a = [
    {"name": "alpha", "sales": {"q1": 10, "q2": 54}},
    {"name": "beta",  "sales": {"q1": 25, "q2": 32, "q3": 45, "q4": 65}},
    {"name": "delta", "sales": {"q1": 15, "q2": 62, "q3": 43}},
    {"name": "omega", "sales": {"q1": 55, "q2": 22, "q3": 75, "q4": 150}}
]

# 7.1) Find the best sales quarter in each.
result2 = {
    x["name"]: max(x["sales"], key=lambda k: x["sales"][k])
    for x in a
}

print(result2)


# 7.2) Find total sales of each.
result3 = {
    x["name"]: sum(x["sales"].values())
    for x in a
}

print(result3)

# 7.3) Convert names to uppercase.
result4 = [x["name"].upper() for x in a]

print(result4)

# 7.4) Find the best name based on Q1 sales.
result5 = max(a, key=lambda x: x["sales"]["q1"])
print(result5["name"])

# 7.5) Sort them based on total sales.
result6 = sorted(a, key=lambda x: sum(x["sales"].values()))

for x in result6:
    print(x["name"], sum(x["sales"].values()))

print("---------------------------------------------------")
print("Example 8")
# Ex8 – Row Sum, Row Max, Column Sum, Column Max

data1 = [
    "arun-blr-10,40,3",
    "ravi-mum-40,50,60",
    "hari-chn-70,80,90",
    "john-del-10,50,40"
]

data = [
    list(map(int, x.split("-")[2].split(",")))
    for x in data1
]

print(data)

# 8.1) Row Sum
result7 = [sum(x) for x in data]
print(result7)

# 8.2) Row Maximum
result8 = [max(x) for x in data]
print(result8)

# 8.3) Column Sum
result9 = [sum(x) for x in zip(*data)]
print(result9)

# 8.4) Column Maximum
result10 = [max(x) for x in zip(*data)]
print(result10)

print("---------------------------------------------------")
print("Example 9")
# Ex9 – Linear Search
data3 = [
    "arun-blr-10,40,30",
    "ravi-mum-40,50,60",
    "hari-chn-70,80,90",
    "john-del-10,50,40"
]
print(data3)

name1 = input("Enter the student name: ")

result11 = next(
    (x for x in data3 if x.split("-")[0] == name1),
    None
)

if result11:
    x = result11.split("-")

    print("Result = FOUND")
    print("City   =", x[1])
    print("Total  =", sum(map(int, x[2].split(","))))

else:
    print("Result = Not FOUND")

print("---------------------------------------------------")
print("Example 10")

data4 = [
    "arun=60",
    "sunil=80",
    "ravi=75",
    "manoj=88",
    "elan=70",
    "hari=5"
]

result12 = sorted(data4, key=lambda x: int(x.split("=")[1]))

for x in result12:
    print(x)