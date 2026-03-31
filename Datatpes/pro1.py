
name = " ford_test_TC001_PASS "
New=name.strip()
print(New)
new=New.split("_")
print(new)
print(new[2])
print(new[3])

def extend_list(val, lst=[]):
    lst.append(val)
    return lst

print(extend_list(1))
print(extend_list(2))
print(extend_list(3, []))

my_list = [3, 1, 4, 1, 5, 9, 2, 6, 5]
new=set(my_list)
print(new)

def unique_number(lst):
    unique_set=set()
    for i in lst:
        unique_set.add(i)
    return unique_set
num=[3,1,2,2,3,4,5,2,3,3]
print(unique_number(num))