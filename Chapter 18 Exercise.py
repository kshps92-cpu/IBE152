import random

class Card:
    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5','6','7','8','9','10','Jack','Queen','King', 'Ace']

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'

class Deck:
    def __init__(self, cards):
        self.cards = cards

    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2,15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def shuffle(self):
        random.shuffle(self.cards)

    def pop_card(self):
        return self.cards.pop()

    def add_card(self,card):
        self.cards.append(card)

class Hand(Deck):
    def __init__(self, label=''):
        self.label=label
        self.cards=[]

##
s1 = set()
s1.add('a')
s1.add('b')
s1.add('c')
s1.add('abc')

print(s1)

s2 = set('abcdef')
print(s2)

print(set('banana'))

def has_duplicates(t):
    d= {}
    for x in t:
        d[x] = True
        print(d)
    return len(d) < len(t)

def has_duplicates_1(t):
    s = set(t)
    return len(s) < len(t)

word_counter = {'word': 1, 'bull':1}
word_list = ['word']
word_set = set(word_list)

word_set.add('banana')

print(set(word_counter) - set(word_list))

print(word_set)

s3 = set(['joke'])
print(s3)

s4 = set({'joke': 1})
print(s4)

print(s3 < s4)

def uses_only(word, available):
    return set(word) <= set(available) #For sets, this is more than just arithmetic

print(uses_only('joke', 'xtnh'))

from collections import Counter
counter = Counter('banana')
print(counter)

def is_anagram(word1, word2):
    return Counter(word1) == Counter(word2)


print(is_anagram('joker', 'rekoj'))

print(counter.most_common())

counter2 = Counter('bans')
print(counter + counter2)

from collections import defaultdict

d = defaultdict(list)
print(d)

t = d['new key']
t
print(t)

print(d)

t.append('banana')
print(t)
print(d)

def all_anagrams(filename):
    d = defaultdict(list)
    for line in open(filename):
        word = line.strip().lower()
        t=signature(word)
        d[t].append(word)
    return d

d = defaultdict(list)
key = ('into', 'the')
d[key].append('woods')
print(d[key])
print(d)

import math
x=-1

if x > 0:
    y = math.log(x)
else:
    y = float('nan')

print(y)

x = 100
y = math.log(x) if x > 0 else float ('nan')
print(y)

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

def factorial(n):
    return 1 if n == 0 else n*factorial(n-1)

class Kangaroo:

    def __init__(self, name, contents=None):
        self.name = name
        self.contents = [] if contents is None else contents


title = 'monty python and the holy grail'
t = []
for word in title.split():
    t.append(word.capitalize())

' '.join(t)
print(t)

t=[word.capitalize() for word in title.split()]
' '.join(t)
print(t)

print(sum([1/2**n for n in range(10)]))

print(sum(1/2**n for n in range(10)))

print(any([False, False, True]))

any(letter == 't' for letter in 'monty')

sentence = 'The brown cat is on the fence looking at the bird who is tamed by the samurai who has been banished by the empire which was founded by the late Japanese shogun Tokugawa Iyeasu who killed is own father to claim the throne of the island.'

print([(word == 'the' for word in sentence.strip().lower().split())])

def uses_none(word, forbidden):
    return not any(letter in forbidden for letter in word)

print(uses_none('banana', 'xyz'))
print(uses_none('apple', 'efg'))


def uses_all(word, forbidden):
    return all(letter in forbidden for letter in word)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}, {self.y})'

from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
p = Point(2,4)
print(p)

print(p==Point(2,4))

print(p.x, p.y)
print(p[0], p[1])

x, y = p
print(x, y)

def mean(*args):
    return sum(args) / len(args)

print(mean(2,3,5))

def mean(*args, **kwargs):
    return sum(args, **kwargs) / len(args)

d = dict(x=1, y=2)
Point(**d)

def add(a,b):
    return a + b

from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(add)

from unittest import TestCase

class TestExample(TestCase):
    def test_add(self):
        result = add(2,2)
        self.assertEqual(result, 4)

    def test_add_broken(self):
        result = add(2,2)
        self.assertEqual(result, 4)
import unittest

def run_unittest():
    unittest.main(argv=[''], verbosity = 0, exit = False)

run_unittest()

def uses_none(word, forbidden):
    if set(word) & set(forbidden) == set():
        return True
    else:
        return False

print(uses_none('banana', 'ban'))