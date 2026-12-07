#Intheritance - Ability to define a new class that is a modified version of an existing class. 
#encode 

##
import random

#random.seed(3)


class Card:
    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'

    def __eq__(self, other):
        return self.suit == other.suit and self.rank == other.rank

    def to_tuple(self):
        return (self.suit, self.rank)

    def __lt__(self, other):
        return self.to_tuple() < other.to_tuple()

    def __le__ (self, other):
        return self.to_tuple() <= other.to_tuple()

class Deck:
    
    def __init__(self, cards):
        self.cards = cards
    
    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2,15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    def take_card(self):
        return self.cards.pop()

    def put_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def sort(self):
        self.cards.sort()

    def move_cards(self, other, num):
        for i in range(num):
            card = self.take_card()
            other.put_card(card)

class Hand(Deck): #Hand inherits from deck, which means that Hand objects can access methods defined in Deck
    def __init__(self, label=''):
        self.label = label
        self.cards = []

#Child should have all attributes of the parent
#Child should have all methods of the parent
#If a child class overrides a method from the parent class, the new method should take the same paraemeters and reutrn a compatible result

class BridgeHand(Hand):
    hcp_dict ={
        'Ace':4,
        'King':3,
        'Queen':2,
        'Jack':1
    }

    def high_card_point_count(self):
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            count += BridgeHand.hcp_dict.get(rank_name, 0)
        return count



print(Card.suit_names)
print(Card.suit_names[0]) #Clubs
print(Card.rank_names[11]) #Jack

#######
queen = Card(1,12)
print(queen.suit, queen.rank)
print(queen.suit_names[0]) #clubs
print(queen)

queen2 = Card(1,12)
print(queen2)
print(queen == queen2)

six = Card(1,6)
print(six)

print(queen == six)

print(queen.to_tuple()) #1, 12
print(queen >= six) #True
#######

cards = Deck.make_cards()
deck = Deck(cards)
print(len(deck.cards)) #52

small_deck = Deck([queen, six])
print(str(small_deck))
print(small_deck)
####

card = deck.take_card()
print(card)
print(len(deck.cards))
##

deck.shuffle()
for card in deck.cards[:4]:
    print(card)

##
deck.sort()

for card in deck.cards[:4]:
    print(card)

##
hand = Hand('player 1')
print(hand.label)

##

deck = Deck(cards)
card = deck.take_card()
hand.put_card(card)
print(hand)

##
rank = 12 #queen
rank_name = Card.rank_names[rank]
score = BridgeHand.hcp_dict.get(rank_name, 0)

print(rank_name, score)

cards = Deck.make_cards()
deck = Deck(cards)

#random.seed(3)

hand = BridgeHand('player 2')

deck.shuffle()
deck.move_cards(hand, 5)
print(hand)

print(hand.high_card_point_count())

def find_defining_class(obj, method_name):
    """Find the class where the given method is defined."""
    for typ in type(obj).mro():
        if method_name in vars(typ):
            return typ
    return f'Method {method_name} not found.'

hand = BridgeHand('player 3')
print((find_defining_class(hand, 'hcp_dict')))

class Trick(Deck):
    """Trick in contract Bridge."""
    def find_winner(self):
        leadrank = cards[0].rank
        leadsuit = cards[0].suit
        winner = cards[0]

        for card in cards:
            if card.suit == leadsuit and card.rank > leadrank:
                leadrank = card.rank
                winner = card
                
        return winner

cards = [Card(1, 3),
         Card(1, 10),
         Card(1, 12),
         Card(2, 13)]
trick = Trick(cards)
print(trick)

print('##')

print(trick.find_winner())

class PokerHand(Hand):

    def get_suit_counts(self):
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key,0) + 1
        return counter

    def get_rank_counts(self):
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key,0) + 1
        return counter

    def has_flush(self):
        
        counter = self.get_suit_counts()
        for count in counter.values():
            if count >= 5:
                return True
            else:
                return False

    def has_straight(self, n=5):
        """Checks whether this hand has a straight with at least `n` cards."""
        counter = self.get_rank_counts()
        if 1 in counter or 14 in counter:
            aces = counter.get(1, 0) + counter.get(14, 0)
            counter[1] = aces
            counter[14] = aces
        
        counter = sorted(counter)

        straight_count = 1
        for i in range(len(counter) -1):
            if counter[i+1] == counter[i] + 1:
                straight_count += 1
            else:
                straight_count = 1
            if straight_count >= n:
                return True
        else:
            return False

    def has_straightflush(self):
        same_suit = {}
        for card in self.cards: #hand goes in, and 
            if card.suit not in same_suit:
                same_suit[card.suit] = []
            same_suit[card.suit].append(card)

        for cards in same_suit.values():
            ranks = []
            for card in cards:
                ranks.append(card.rank)

            if 1 in ranks: 
                ranks.append(14)
            if 14 in ranks:
                ranks.append(1)

            ranks.sort()
  
            straight_count = 1
            for i in range(len(ranks)-1):
                if ranks[i+1] == ranks[i]+1:
                    straight_count += 1
                else:
                    straight_count = 1
                if straight_count >= 5:
                    return True
        
        return False
    


    def has_pair(self):
        count = self.get_rank_counts()
   
        for number_of_cards in count.values():
            if number_of_cards == 2:
                return True
        else:
            return False

    def has_triple(self):
        count = self.get_rank_counts()
    
        for number_of_cards in count.values():
            if number_of_cards == 3:
                return True
        else:
            return False

    """def check_sets(self, *need_list):
        counts = self.get_rank_counts()
    
        set_list = sorted(counts.values(), reverse = True)
      
   
        for need, have in zip(need_list, set_list):
            if need > have:
                return False
        return True

    def has_pair(self):
        return self.check_sets(2)
"""
    def has_full_house(self):
        count = self.get_rank_counts()
        triple = False
        pair = False
        for number_of_cards in count.values():
            if number_of_cards == 3:
                triple = True
            if number_of_cards == 2:
                pair = True
        if triple and pair:
            return True
        else:
            return False
 


good_hand = PokerHand('good_hand')
suit = 0 #clubs
for rank in range(10, 15):
    card = Card(suit, rank)
    good_hand.put_card(card)

print(good_hand.has_straightflush())
print(good_hand)
"""
cards = [Card(0, 2),
         Card(0, 3),
         Card(2, 4),
         Card(3, 5),
         Card(0, 7),
        ]

bad_hand = PokerHand('bad hand')
for card in cards:
    bad_hand.put_card(card)
    
print(bad_hand)

from copy import deepcopy

straight_and_flush = deepcopy(bad_hand)
straight_and_flush.put_card(Card(0, 6))
straight_and_flush.put_card(Card(0, 9))

pair = deepcopy(bad_hand)
pair.put_card(Card(1, 2))
print(pair)


triple = deepcopy(pair)
triple.put_card(Card(1, 7))
triple.put_card(Card(2, 7))
print(triple)


boat = deepcopy(pair)
boat.put_card(Card(2, 2))
boat.put_card(Card(2, 3))
print(boat)

print(good_hand.has_full_house() )"""


print('###########################')
print('###########################')
print('###########################')
print('###########################')
print('###########################')
print('###########################')
print('###########################')
print('###########################')

class Kangaroo:
    """A Kangaroo is a marsupial."""
    
    def __init__(self, name, contents=[]):
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents.
        """
        self.name = name
        self.contents = contents

    def __str__(self):
        """Return a string representaion of this Kangaroo.
        """
        t = [ self.name + ' has pouch contents:' ]
        for obj in self.contents:
            s = '    ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        """Adds a new item to the pouch contents.

        item: object to be added
        """
        self.contents.append(item)

kanga = Kangaroo('Kanga')
roo = Kangaroo('Roo')


kanga.put_in_pouch('wallet')
kanga.put_in_pouch('car keys')
kanga.put_in_pouch(roo)

print(kanga)