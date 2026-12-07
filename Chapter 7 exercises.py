#Part A
for letter in 'NHH':
    print(letter, end='-')
#prints N-H-H-

#Part B
def count_vowels(word):
    vowel_count = 0
    for letter in word.lower():
        if letter == 'e' or letter == 'a' or letter == 'o' or letter == 'u' or letter == 'i' or letter == 'æ' or letter == 'ø' or letter == 'å' or letter == 'y': 
            vowel_count += 1
    return vowel_count

print(count_vowels('Bergen'))      # 2
print(count_vowels('blåbærsyltetøy'))   # 6
print(count_vowels('rhythm'))      # 1  (y counts as a vowel here)

#Part C

def even_vowel(word):
    return count_vowels(word)%2 == 0

print(even_vowel('Oslo'))

#Exercise 2
#Part A
def count_vowels(word):
    vowels = 'aeiouæåøy'
    vowel_count = 0
    for letter in word.lower():
        if letter in vowels: 
            vowel_count += 1
    return vowel_count

print(count_vowels('Bergen'))      # 2
print(count_vowels('blåbærsyltetøy'))   # 6
print(count_vowels('ÅØÆ'))      # 3

#Part B
def has_norwegian_letter(word):
    return 'å' in word.lower() or 'æ' in word.lower() or 'ø' in word.lower()

print(has_norwegian_letter('Tromsø'))   # True
print(has_norwegian_letter('ÅLESUND'))  # True
print(has_norwegian_letter('Bergen'))   # False

#Part C
city = 'NHH'
city = city.lower()
print(city)

print('########################################Exercise 3')

##Exercise 3
#Part A
def has_digit(password):
    for char in password:
        if char in '0123456789':
            return True
    return False

print(has_digit('abc1'))    # should be True
print(has_digit('abcd'))    # should be False

#Part B
def is_valid_pin(pin):
    digit = '0123456789'
    if len(pin) != 4:
        return False
    
    for char in pin:
        if char not in digit:
            return False
    return True

print(is_valid_pin('1234'))    # True
print(is_valid_pin('12a4'))    # False
print(is_valid_pin('123'))     # False
print(is_valid_pin('3333'))     # True

#Part C
def first_vowel(word):
    for letter in word.lower():
        if letter in 'aeiouyæåø':
            return letter
        

print(first_vowel('Bergen'))   # e
print(first_vowel('NHH'))      # None
print(first_vowel('Ålesund'))  # å
print(first_vowel('mesund'))  # å


### Exercise 4
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

def is_valid_pin(pin):
    """
    >>> is_valid_pin('1234')
    True
    >>> is_valid_pin('aaaa')
    True"""

    digit = '0123456789'
    if len(pin) != 4:
        return False
    
    for char in pin:
        if char not in digit:
            return False
    return True

run_doctests(is_valid_pin)

def has_upper(word):
    for letter in word:
        if letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ':
            return True
    return False

def check_password(password):
    """
    >>> check_password('Bergen2026')
    True
    >>> check_password('bergen2026')
    False
    >>> check_password('Bergen 2026')
    False
    >>> check_password('Ber2')
    False
    """
    if ' ' in password:
        return False
    elif len(password) < 8:
        return False
    elif not has_digit(password):
        return False
    elif not has_upper(password):
        return False
    return True

run_doctests(check_password)

passwords = ['Bergen2026', 'hunter2', 'NHH Student1', 'Fjord2Fjell', 'PASSORD', 'Tromsø99']
valid_pw = 0
for pw in passwords:
    if check_password(pw):
        valid_pw += 1
print(str(valid_pw) + ' of '+  str(len(passwords)) + ' valid '+ '('+str((valid_pw*100/len(passwords)))+ ' %'+')')
