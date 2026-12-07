"""week1 = [12, 8, 15]
week2 = [10, 20]

all_sales = week1 + week2
all_sales.sort()

print(all_sales)


print(sum(all_sales))
print(min(all_sales))
print(max(all_sales))

print(20 in all_sales)

zeros = [0]*5
print(zeros)"""

######################
"""sentence = 'python is fun to learn'
date = '26-09-2026'

words = sentence.split() #split with no argument splits on spaces
print(words)
parts = date.split("-")
print(parts)
print("_".join(words))

print(list('abc'))"""
##########################

"""cheeses = ['Cheddar', 'Edam', 'Gouda']
s = 'pining for the fjords'

for i in cheeses:
    print(i)

for i in s.split():
    print(i,len(i))

lengths =[]
for i in s.split():
    lengths.append(len(i))

print(lengths)"""

############
"""
scramble = ['c', 'a', 'b']
word = 'listen'

in_order = sorted(scramble)
print(in_order)
print(scramble)
print(sorted(word))
print(''.join(sorted(word)))
"""
###sorted does not change the original list, where as .sort() can change the original list.
######
"""a = [1,2,3]
b = [1,2,3]

print(a is b)   # False → not identical (two separate objects)
print(a == b)   # True  → equivalent (same values)"""
#####
"""a = [1,2,3]
b = a
print(a == b)
b[0] = 5

print(a)"""""

###

"""def add_bonus(lst):
    lst.append(100)

scores = [70, 85]
add_bonus(scores)
print(scores)"""
###

"""word_list = []

lines = ['apple\n', 'banana\n', 'cherry\n']
text = 'apple banana cherry'

for line in lines:
    word = line.strip() #.strip() removes spaces and \n from both ends
    word_list.append(word)

print(word_list)
print(len(word_list))

word_list2 = text.split()
print(word_list2)

print('banana' in word_list)
print('mango' in word_list)
"""
#####
"""fruits = ['cherry', 'mango', 'apple']

fruits.remove('mango')
fruits.sort()

print(fruits)"""



