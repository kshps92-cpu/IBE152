#Markov Analysis Drill
"""
words = 'i like tea i like cake i want tea'.split()

#Part 1
#K1
successor_map = {}

first = 'i'
second = 'like'

successor_map[first] = [second]

#K2
successor_map[first].append('want')


#Part2
#K3
def add_pair(first, second):
    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)

successor_map = {}
add_pair('i', 'like')
add_pair('i', 'want')
add_pair('like', 'tea')
print(successor_map)   # {'i': ['like', 'want'], 'like': ['tea']}

#Part3
#K4
successor_map = {} #reset
for n in range(len(words)-1):
    add_pair(words[n], words[n+1])

print(successor_map)

#Part4
#K5
import random

word = 'i'
for n in range(7):
    word = random.choice(successor_map[word])
    print(word, end=' ')
"""

