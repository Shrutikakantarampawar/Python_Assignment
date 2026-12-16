lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100
tpl[0] = 100
print(lst, tpl)

#Here line 5 will throw an error because tuples are immutable, meaning their elements cannot be changed after they are created. In contrast, lists are mutable, allowing their elements to be modified.