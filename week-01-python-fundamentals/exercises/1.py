#remove duplicates from a list and get the result in sorted order 

list1 = [1,2,3,2,1,4,5,4]
list2 = []

# Method 1
l = len(list1)
i=0
while i < l:
    x = list1.pop()
    if x in list2:
        pass
    else: list2.append(x)
    i=i+1
list2.sort()
print(list2)

# Method 2 
list2 = sorted(set(list1))
print(list2)

# Method 3 
list2 = list(dict.fromkeys(list1))
print(list2)