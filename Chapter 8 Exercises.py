###Exercise 1
###Part A
""""
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)"""
"""
def mask_card(number):
   
    stars = '*' * (len(str(number))-4)          # '****'
    last_four = str(number)[-4:]  # '5432'  ← from index -4 to the end
    number = stars + last_four
    return number

print(mask_card(1234567777))

run_doctests(mask_card)
"""
###Part B

#typeError: 'str' object does not support item assignment
#you cannot assign an indexed string as a variable which can store another value
#but this is possible
#Strings are immutable. Once a string exists, its characters cannot be changed.
"""city = 'bergen'
x = city[0]
print(x)"""

"""city = 'bergen'
city = 'B' + city[1:] #to include the last character, leave the second index out
print(city)

print('###Part C')
def reverse(text):
    if len(text) <= 1:
        return text
    else:
        return text[-1:] + reverse(text[:-1])


print(reverse('NHH'))       # HHN

print('Part#D')

def same_position(word1, word2):
    if isinstance(word1, (int,float)) or isinstance(word2, (int,float)): 
        print('Input cannot be numbers!')
        return 0
    elif len(word1) != len(word2):
        print('Input must be 2 words with the same length!')
        return 0
    else:
        counter = 0 
        for i in range(len(word1)):
            if word1[i] == word2[i]:
                counter += 1
        return counter
                    
print(same_position('MOWER', 'TRIED'))    # 1  (E at index 3)
print(same_position('BERGEN', 'BERGEN'))  # 6
print(same_position('ABC', 'XYZ'))        # 0
print(same_position(12345, 'TRIED'))    # 
"""
###Exercise 2
#When comparing strings, the following rules apply:
#between two numerical strings, the one with the higher value is considered greater.
#between to text strings:
    #lowercase is considered greater (further down the line)
    #alphabets closer to z are considered greater  

print('Part A')
"""
def first_alphabetically(word1, word2):
    if isinstance(word1, (int,float)) or isinstance(word2, (int,float)):
        print('Input must be text strings!')
        return False
    elif word1.lower() == word2.lower():
        return word1
    elif word1.lower() < word2.lower():
        return word1
    else:
        return word2


print(first_alphabetically('banana', 'apple'))      
print(first_alphabetically('Pineapple', 'banana'))   
print(first_alphabetically('Oslo', 'oslo'))"""

""""
def file_type(filename):
    if filename.lower().endswith('.py'):
        return 'Python'
    elif filename.lower().endswith('.txt'):
        return 'Text'
    elif filename.lower().endswith('.ipynb'):
        return 'Notebook'
    else:
        return 'Unknown'
        
        
print(file_type('chapter8.py'))       # Python
print(file_type('NOTES.TXT'))         # Text
print(file_type('review.ipynb'))      # Notebook
print(file_type('photo.jpg'))         # Unknown
print(file_type('happy'))         # Unknown
"""
"""
reviews = ['Bergen is rainy. Very rainy.',
           'Oslo is sunny',
           'Rainy Bergen, rainy day']

rainy_count = 0
for line in reviews:
    rainy_count += line.lower().count('rainy')
    print(line.lower().replace('rainy', 'wet'))

print(rainy_count)"""


"""writer = open('test.txt', 'w')
writer.write('Bergen')
writer.write('Oslo')
writer.write('\n')
writer.write('Tromsø\n')
writer.close()

#Bergen Oslo
#Tromsø

import os
print(os.getcwd())

def write_numbered(filename, items):
    writer = open(filename, 'w')
    for i in range(len(items)):
        writer.write(str(i+1) + '. ' + items[i] + '\n')
    writer.close()

write_numbered('shopping.txt', ['milk', 'eggs', 'bread'])


def write_lines(filename, lines):
    writer = open(filename, 'w')
    for line in lines:
        writer.write(line + '\n')
    writer.close()

receipt = ['REMA 1000',
           'Date: 04.10.2026',
           '=== ITEMS',
           'milk 22',
           'eggs 39',
           'bread 35',
           '=== TOTAL',
           '96 kr']

write_lines('receipt.txt', receipt)

def is_marker(line):
    return line[:3] == '==='

def extract_items(input_file, output_file):
    reader = open(input_file)
    writer = open(output_file, 'w')

    for line in reader:           # loop 1: skip the header
        if is_marker(line):
            break                # stop at '=== ITEMS'

    for line in reader:           # loop 2: starts right after '=== ITEMS'
        if is_marker(line):
            break                # stop at '=== TOTAL'
        writer.write(line)       # copy the item line

    reader.close()
    writer.close()

extract_items('receipt.txt', 'items.txt')

for line in open('items.txt'):
    print(line.strip())


def head(filename,n):
  
    counter = 0
    reader = open(filename)

    for line in reader:
        if counter >= n:
            break
        print(line.strip('\n'))
        counter += 1
 
    reader.close()
        

head('receipt.txt', 3)
head('receipt.txt', 0)     # prints nothing
head('receipt.txt', 11)"""

import re
"""
notes = ['Lecture at NHH on Monday',
         'Dinner with Mina',
         'Exam at Norges Handelshøyskole',
         'Price: 96 kr']"""

"""result = re.search('NHH', notes[0])"""

"""print(result.group())
print(result.span())"""

#8.4.1
def find_first(pattern, notes):
    for line in notes:
        if re.search(pattern, line) != None:
            return line
            
"""
print(find_first('Mina', notes))     # Dinner with Mina
print(find_first('Oslo', notes))     # None
print(find_first('NHH|Norges Handelshøyskole', notes))"""

#8.4.2

"""notes = ['Group meeting at NHH, room 14', #line1
         'Exam: BUS401, Friday 09:00', #2
         'Lunch at Norges Handelshøyskole cafeteria: 89 kr', #3
         'Remember Exam registration', #4
         'Bus card top-up 500 kr', #5
         'We travelled to Bergen last week', #6
         'She traveled to Oslo'] #7

print(find_first('NHH|Norges Handelshøyskole', notes)) #line 1
print(find_first('^Exam', notes)) #line2
print(find_first('Exam$', notes)) #none
print(find_first('kr$', notes)) #line3

#Fix the pattern
#? makes v optional
#trael
#travell?ed
"""

#8.4.C
#8.4.C.1
spelling = ['My favourite colour is blue',
            'The sky is grey today',
            'Meet me at the city centre',
            'What color is your car?',
            'A gray cat sat on the mat',
            'Nothing to fix here']

def write_lines(filename, lines):
    writer = open(filename, 'w')
    for line in lines:
        writer.write(line + '\n')
    writer.close()

write_lines('spelling.txt',spelling)

#8.4.C.2

def count_in_file(pattern, filename):
    reader = open(filename)
    counter = 0
    for lines in reader:
        if re.search(pattern, lines):
            counter += 1
    reader.close()
    return counter

print(count_in_file('colou?r', 'spelling.txt'))    # 2
print(count_in_file('gr(e|a)y', 'spelling.txt'))   # 2
    
#8.4.C.3
reader = open('spelling.txt')
writer = open('american.txt','w')
for line in reader:
    line = re.sub('colour', 'color', line)
    line = re.sub('grey', 'gray', line)
    line = re.sub('centre', 'center', line)
    writer.write(line)
reader.close()
writer.close()

reader = open('american.txt')

for line in reader:
    print(line.strip('\n'))
