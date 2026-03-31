"""THREE ways to work with a dict — know all three:
THREE ways to work with a dict — know all three:
d = {"id": 1, "status": 200, "body": "ok"}

for key in d:           # gives: "id", "status", "body"
for val in d.values():  # gives: 1, 200, "ok"
for k,v in d.items():   # gives: ("id",1), ("status",200), ("body","ok")

# Check key exists:
'body' in d        # True
'body' in d.keys() # same thing, longer

for key in d:           # gives: "id", "status", "body"
for val in d.values():  # gives: 1, 200, "ok"
for k,v in d.items():   # gives: ("id",1), ("status",200), ("body","ok")

# Check key exists:
'body' in d        # True
'body' in d.keys() # same thing, longer"""


d = {"id": 1, "status": 200, "body": "ok"}

for key,values in d.items():
    print(key,values)

for key in d:
    print(key)

for val in d.values():
    print(val)
