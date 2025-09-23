# list slicing program

l1=[]
for i in range(1,11):
    l1.append(i)
print(l1)
# extract first five element from the list

print(l1[0:5:])
print(l1[4: :-1])

'''
first_five=l1[ : 5]
rev_five=first_five[ : :-1]
print(first_five)
print(rev_five)'''