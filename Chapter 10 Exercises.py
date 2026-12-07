"""scores = [72, 95, 58, 88]
ranked = scores.sort()
print(ranked)
print(scores)

backup = scores
backup.append(100)
print(scores)

#R1
#None
#[72,58, 88,95, 100]

#R2

def initials(name):
    initial = ''
    name = name.split(' ')
    for word in name:
        initial = initial + ((word[0].upper() + '.'))
    return initial

print(initials('sang hoon kim'))   # S.H.K.
print(initials('ola nordmann'))    # O.N.

#R3
def longest_word(text):
    the_word = ''
    text = text.split(' ')
    for word in text:
        if len(word) > len(the_word):
            the_word = word
    return the_word


print(longest_word('Bergen is the rainiest city in Norway'))   # rainiest

#R4
def sum_digits(n):
    if n < 10:
        return n
    else:
        return sum_digits(n//10) + (n%10)

print(sum_digits(2026))   # 10
print(sum_digits(7))      # 7
print(sum_digits(0))      # 0
"""
#drill
"""
d = {'a': 1, 'b': 2}   # create with items
d = {}                 # create empty
d['c'] = 3             # add an item
d['c']                 # look up → 3
"""
"""
#1.1
capitals = {'Norway':'Oslo', 'Sweden':'Stockholm', 'Denmark': 'Copenhagen'}
print(len(capitals))

#1.2
print(capitals['Sweden'])

#1.3
ages = {}
ages['Jon'] = 12
ages['Jan'] = 14
ages['Jun'] = 15
print(ages)

#1.4
print(capitals['Oslo']) #KeyError - Lookup only goes one way, Key to value
"""
"""
d['a'] = 5      # 'a' exists → value replaced
d['a'] += 1     # take the old value, add 1, store it back
"""
"""
stock = {'eple': 10, 'banan': 6}
#2.1
stock['banan'] = 12
print(len(stock)) # 2

#2.2
stock['banan'] += 5
stock['eple'] -= 3
print(stock)

#2.3
""stock['kiwi'] += 1""" # error - Key does not exist yet"""
"""
#2.4
def restock(stock, item, amount): #return not needed when it comes to functions with dictionaries. A Dictionary is mutable.
    stock[item] += amount

restock(stock, 'eple', 3)
print(stock['eple'])    # 10
"""
"""
'a' in d             # is 'a' a key?
5 in d.values()      # is 5 one of the values?"""
"""
menu = {'kaffe': 45, 'bolle': 35, 'te': 40}
#3.1
print('kaffe' in menu) #True
print(45 in menu) #False
print(45 in menu.values()) #True
print('Kaffe' in menu) #False

#3.2
def price_of(item,menu):
    if item in menu:
        return menu[item]
    else:
        return 'not on the menu'

print(price_of('bolle', menu))   # 35
print(price_of('brus', menu))    # not on the menu

#3.3
def add_item(menu, item, price):
    if item in menu:
        return 'already on the menu'
    else:
        menu[item] = price
        
add_item(menu, 'vaffel', 50)
print(add_item(menu, 'kaffe', 99))    # already on the menu
print(menu)                    # kaffe still 45, vaffel added
"""

"""
for key in d:              # keys
for value in d.values():   # values only
for key in d:
    print(key, d[key])     # both
"""
"""
grades = {'Ola': 5, 'Kari': 6, 'Per': 3, 'Lise': 4}

#4.1
for student in grades:
    print(student)
    
#4.2
for student in grades:
    print(student, grades[student])
    
#4.3
def average(grades):
    sheet = 0
    for grade in grades.values():
        sheet += grade
    return (sheet/len(grades))

print(average(grades))

#4.4

def best_student(grades):
    best_name = ''
    best_grade = 0
    for student in grades:
        if grades[student] > best_grade:
            best_name = student
            best_grade = grades[student]
    return best_name
print(best_student(grades))
"""
"""
if key not in d:
    d[key] = 1        # first time seen → start at 1
else:
    d[key] += 1"""       # seen before → add 1""


#5.1
"""
def letter_counts(word):
    letters = {}
    for letter in word:
        if letter not in letters:
            letters[letter] = 1
        else:
            letters[letter] += 1
    return letters
            
print(letter_counts('bergen'))   # {'b': 1, 'e': 2, 'r': 1, 'g': 1, 'n': 1}

#5.2
counts = letter_counts('bergen')
print(counts.get('e', 0))
print(counts.get('z', 0))
print(counts.get('z'))

#5.3

def letter_counts1(word):
    letters = {}
    for letter in word:
        letters[letter] = letters.get(letter, 0) + 1
    return letters

print(letter_counts1('bergen'))   # {'b': 1, 'e': 2, 'r': 1, 'g': 1, 'n': 1}

#5.4
def word_counts(text):
    counter = {}
    text = text.lower().split(' ') 
    for word in text:
        counter[word]= counter.get(word, 0) + 1
        
    return counter

print(word_counts('Hei hei du du Du'))

#Block 6
#6.1
counts = word_counts('the cat and the dog and the bird')
menu = {'kaffe': 45, 'bolle': 35, 'te': 40, 'vaffel': 50}

def repeats(counts):
    result = []                     # 1. empty list
    for word in counts:             # 2. loop over the keys: 'the', 'cat', ...
        if counts[word] > 1:        # 3. look up that word's count
            result.append(word)     #    keep the word
    return result                   # 4. after the loop

print(repeats(counts))   # ['the', 'and']

#6.2
def once(counts):
    result = []
    for word in counts:
        if counts[word] == 1:
            result.append(word)
    return result

print(once(counts))

#6.3

def cheap(menu, limit):
    newlist = []
    for item in menu:
        if menu[item] <= limit:
            newlist.append(item)
    return newlist

print(cheap(menu, 55))

#Block 7

orders = ['kaffe', 'te', 'kaffe', 'bolle', 'kaffe', 'te', 'vaffel']
prices = {'kaffe': 45, 'bolle': 35, 'te': 40, 'vaffel': 50}

#7.1
def count_orders(orders): 
    order_list = {}
    for item in orders:
        if item not in order_list:
            order_list[item] = 1
        else:
            order_list[item] += 1
    return order_list 

print(count_orders(orders)) #{'kaffe': 3, 'te': 2, 'bolle': 1, 'vaffel': 1}

#7.2
def total_income(counts, prices):
    total = 0
    for item in counts:
        total += prices[item] * counts[item]
    return total

counts = count_orders(orders)
print(total_income(counts, prices))   # 300

#7.3
def bestseller(counts):
    best_baked = ''
    best_count = 0
    for item in counts:
        if counts[item] > best_count:
            best_baked = item
            best_count = counts[item]
            
    return best_baked

print(bestseller(counts)) #kaffe

#7.4
def popular(counts, minimum):
    sell_count = []
    for item in counts:
        if counts[item] >= minimum:
            sell_count.append(item)
    return sell_count
    
print(popular(counts, 2)) #['kaffe', 'te']


#Memos

#M1
def ways(n):
    if n == 0 or n == 1:
        return 1
    else:
        return ways(n-1) + ways(n-2)

print(ways(4))    # 5
print(ways(10))   # 89

#M2
#print(ways(35))

#M3

known = {0 :1, 1:1}
def ways_memo(n):
    if n in known:
        return known[n]
    else:
        known[n] = ways_memo(n-1) + ways_memo(n-2)
        return known[n]
    
#print(ways_memo(35))    # 14930352, instantly
#print(ways_memo(100))   # 573147844013817084101, instantly

#M4

ways_memo(10)

print(known)
print(len(known))
"""
"""
#Extra Practice
#P1

def has_duplicates(text):
    ark = {}
    for letter in text:
        if letter in ark:
            return True
        ark[letter] = 1
    return False

print(has_duplicates('bergen'))
print(has_duplicates('pyton'))

#P2

monday  = {'kaffe': 3, 'te': 2}
tuesday = {'kaffe': 1, 'bolle': 4}
def add_counters(c1, c2):
    result = dict(c1)                  # photocopy of c1 (Monday)
    for item in c2:                    # walk Tuesday's items
        if item in result:
            result[item] += c2[item]   # already there → add Tuesday's count
        else:
            result[item] = c2[item]    # new item → start with Tuesday's count
    return result

monday  = {'kaffe': 3, 'te': 2}
tuesday = {'kaffe': 1, 'bolle': 4}
print(add_counters(monday, tuesday))   # {'kaffe': 4, 'te': 2, 'bolle': 4}
print(monday)                          # {'kaffe': 3, 'te': 2}

#P2Q

#Q1
shelf = {'eple': 5, 'pære': 2}
delivery = {'eple': 4, 'kiwi': 6}

new_shelf = dict(shelf)
new_shelf['banan'] = 3

print(new_shelf)
print(shelf)

#Q2
new_shelf = dict(shelf)
for fruit in delivery:
    if fruit in new_shelf:
        new_shelf[fruit] += delivery[fruit] 
    else:
        new_shelf[fruit] = delivery[fruit]

print(new_shelf)
print(shelf)

#Q3
week1 = {'Ola': 2, 'Kari': 1}
week2 = {'Kari': 3, 'Per': 1}

def combine(c1, c2):
    result = dict(c1)
    for name in c2:
        if name in result:
            result[name] += c2[name] 
        else:
            result[name] = c2[name] 
    return result

print(combine(week1, week2))   # {'Ola': 2, 'Kari': 4, 'Per': 1}
print(week1)                   # {'Ola': 2, 'Kari': 1}


#Q4
shelf = {'eple': 5, 'pære': 2}
sold = {'eple': 2, 'pære': 2}

def sell(shelf,sold):
    result = dict(shelf)
    for fruit in sold:
        result[fruit] -= sold[fruit]
    return result

print(sell(shelf, sold))   # {'eple': 3, 'pære': 0}
"""
"""
#Ex.1
def count_words(text):
    dictionary = {}
    text = text.split(' ')
    for words in text:
        words = words.lower()
        if words not in dictionary:
            dictionary[words] = 1
        else:
            dictionary[words] += 1
    return dictionary

print(count_words('to be or not to be'))
print(count_words('The bomb is the best'))

#Ex.2.1
grades = {
    "Alice": 85,
    "Bob": 72,
    "Charlie": 91,
    "Dana": 68
}

def average(report):
    sum = 0
    headcount = 0
    for value in report.values():
        sum += value
        headcount += 1
    return sum/headcount

print(average(grades))

#Ex.2.2
def highest(report):
    best_student = ''
    for grades in report:
        if best_student == '':
            best_student = grades
        elif report[grades] > report[best_student]:
            best_student = grades
    return best_student

print(highest(grades))

#Ex.2.3
def least_80(report):
    student_80 = []
    for grades in report:
        if report[grades] >= 80:
            student_80.append(grades)
    return student_80

print(least_80(grades))

print(grades['Alice'])
"""
"""
#Exex 1
words = ["Apple", "ant", "Banana", "boat", "Cat"]
def count_letter_grades(words):
    result = {}
    for word in words:
        if word:
            if (word.lower()[0]) not in result:
                result[(word.lower()[0])] = 1
            else:
                result[(word.lower()[0])] += 1
    return result

print(count_letter_grades(words)) #{'a': 2,'b': 2,'c': 1}

#Exex 2
wordss = ["cat", "dog", "apple", "tree", "hi"]
def count_word_lengths(wordss):
    result = {}
    for word in wordss:
        if word:
            if len(word) not in result:
                result[len(word)] = 1
            else:
                result[len(word)] += 1
    return result

print(count_word_lengths(wordss))
"""
#Exex 3
"""
words = ["Apple", "Ant", "Boat", "banana", "Cat"]
def group_by_first_letter(words):
    result = {}
    for word in words:
        if word:
            if (word.lower()[0]) not in result:
                result[(word.lower()[0])] = [word]
            else:
                result[word.lower()[0]].append(word)
    return result

print(group_by_first_letter(words))"""

#Exex 4
"""
words = ["cat", "dog", "cat", "bird", "Dog", "dog"]
def find_duplicates(words):
    result = {}
    result_1 = {}
    for word in words:
        if word:
            if word.lower() not in result:
                result[word.lower()] = 1
            elif word.lower() in result:
                result[word.lower()] += 1
    for animal in result:
        if result[animal] >= 2:
            result_1[animal] = result[animal]         
            
    return result_1

print(find_duplicates(words))
"""
#Exex 6
"""
words = ["Apple", "dog", "Banana", "cat", "Apricot", "boat", "ant"]

def collect_long_words(words):
    result = {}
    for word in words:
        if len(word) <= 4:
            continue

        if word.lower()[0] not in result:
            result[word.lower()[0]] = [word]
        else:
            result[word.lower()[0]].append(word)

    for key in result:
        result[key].sort()

    return result

print(collect_long_words(words))"""