#search for size

import string

text = 'The Python String split() method splits all the words in a string separated by a specified separator. This separator is a delimiter string, and can be a comma, full stop, space character or any other character used to separate strings. Usually, if multiple separators are grouped together, the method treats it as an empty string. But if the separator is not specified or is None, and the string consists of consecutive whitespaces, they are regarded as a single separator, and the result will contain no empty strings at the start or end if the string has leading or trailing whitespace. Consequently, splitting an empty string or a string consisting of just whitespace with a None separator results in an empty string.'

def searchforsize(text, size:int):
    if isinstance(size, int):
        for mark in string.punctuation:
            text = text.replace(mark, ' ')
        
        text = text.split()
        for word in text:
            if len(word) == size:
                return word
        return ''

print(searchforsize(text, 10))
        

#find the females

courses = {'IBE152': ['Juan', 'Ana', 'Claudia'], 'IBE500': ['Pedro', 'Linda', 'Maria'], 'HIST01': ['David', 'Laura']}

def find_female(courses):
    fem_name_list = []

    for course in courses:
        for i in range(len(courses[course])):
            if courses[course][i][-1] == 'a':
                fem_name_list.append(courses[course][i])

    return tuple(fem_name_list)

print(find_female(courses))


#Flights

cities = ['Seattle', 'Denver', 'New York', 'Chicago']
flights = [
    [1, 0, 1, 1], # Seattle
    [0, 1, 1, 0], # Denver
    [1, 1, 1, 1], # New York
    [0, 0, 1, 1] # Chicago
]

def direct_flights(city):
    final_list_num = []
    final_list = []
    for i in range(len(cities)):
        if cities[i].lower() == city.lower():
            target = i
            for j in range(len(flights[target])):
                if flights[target][j] == 1:
                    final_list_num.append(j)
            for x in final_list_num:
                if cities[x].lower() != city.lower():
                    final_list.append(cities[x])
    return final_list                    
                        
print(direct_flights('New York'))
            

#forbidden break

list1 = [1, 0, 3, 4, 5, 3]
list2 = [3, 4, 5]
#{3: (5, 0), 4: (3, 1), 5: (4, 2)}

#intersection (s1 & s2)

def find_last_common(list1, list2):
    final_dictionary = {}
    s1 = set(list1)
    s2 = set(list2)
    common_numbers = []
  
    for number in (s1 & s2):
        common_numbers.append(number)

    print(common_numbers)

    list1_occurrence = []
    list2_occurrence = []

    #list1
    for number in common_numbers:
        
        temp_occurrence = []
        for i in range(len(list1)):
            if list1[i] == number:
                temp_occurrence.append(i)
        last_occurrence = (max(temp_occurrence))
        list1_occurrence.append(last_occurrence)
    print(list1_occurrence)

    #list2
    for number in common_numbers:
        
        temp_occurrence = []
        for i in range(len(list2)):
            if list2[i] == number:
                temp_occurrence.append(i)
        last_occurrence = (max(temp_occurrence))
        list2_occurrence.append(last_occurrence)
    print(list2_occurrence)
             
   
    for i in range(len(common_numbers)):
           final_dictionary[common_numbers[i]] = (int(list1_occurrence[i]), int(list2_occurrence[i]))
    
    return final_dictionary

print(find_last_common(list1, list2))


def find_last_common(list1, list2):
    final_dictionary = {}
    common_numbers = set(list1) & set(list2)

    for number in common_numbers:
        last_list1 = 0
        last_list2 = 0

        for i in range(len(list1)):
            if list1[i] == number:
                last_list1 = i
        for i in range(len(list2)):
            if list2[i] == number:
                last_list2 = i
        final_dictionary[number] = (last_list1, last_list2)

    return final_dictionary

print(find_last_common(list1, list2))

#A problematic Trip



egglist1 = [10, 14, 4, 0, 16]

def egg_trip(N, egglist):
    [H1, H2, K, M1, M2] = egglist
    if N >= H1:
        N = min(N, H2, K)
        if M1 <= N <= M2:
            profit = N//3
    return profit

print(egg_trip(10, egglist1))

#Cakes and bottles



def catering(guests):
    if guests % 6 == 0:
        cake = guests//6
    else:
        cake = (guests//6) + 1

    if guests % 5 == 0:
        cham = guests//5
    else:
        cham = (guests//5) + 1

    return f'{cake}, {cham}'

print(catering(4))

#A writing Game

target = 'Here'

def insert_str(target_word, word, placement):
    target_word = target_word[:placement] + ' ' + word + target_word[placement:]
    return target_word

target=insert_str (target, "the", 4)
print(target)

target=insert_str(target, "comes", 4)
print(target)

target=insert_str(target, "duck", 14)
print(target)

#seven-segment display

display_list = [
    (0, "1111110"),
    (1, "1100000"),
    (2, "1011011"),
    (3, "1110011"),
    (4, "1100101"),
    (5, "0110111"),
    (6, "0111111"),
    (7, "1100010"),
    (8, "1111111"),
    (9, "1110111")
]


def seven_segment(integer):
    answer_list = []
    if int(integer) <= 31: 
        ones = integer%10
        tens = integer//10

    for number in display_list:
            if tens == number[0]:
                answer_list.append(number[1])
            if ones == number[0]:
                answer_list.append(number[1])
    return answer_list

print(seven_segment(0))
    
#seasons
"""
Season  Start  End
Spring  21/09  20/12
Summer  21/12  20/03
Autumn  21/03  20/06
Winter  21/06  20/09
"""

def season(date:str):
    try:
        month = int(date[3:5])
        day = int(date[0:2])

    except ValueError:
        return 'Wrong format? Check again!'
    
    if month == 9:
        if 21 <= day <= 30:
            return 'Spring'
    if 10 <= month <= 11:
        return 'Spring'
    if month == 12 and day <= 20:
        return 'Spring'

    if month == 12:
        if 21 <= day <= 30:
            return 'Summer'
    if 1 <= month <= 2:
        return 'Summer'
    if month == 3 and day <= 20:
        return 'Summer'

    if month == 3:
        if 21 <= day <= 30:
            return 'Autumn'
    if 4 <= month <= 5:
        return 'Autumn'
    if month == 6 and day <= 20:
        return 'Autumn'

    if month == 6:
        if 21 <= day <= 30:
            return 'Winter'
    if 7 <= month <= 8:
        return 'Winter'
    if month == 9 and day <= 20:
        return 'Winter'

    else:
        return 'Wrong date? Check again!'

print(season('01/10/2000'))
print(season('01/01/2050'))
print(season('21/06/2000'))
print(season('21/06/2000'))
print(season('21/0/2000'))

#last even

def lasteven(lst: list):
    even_num = -1
    for i in range(len(lst)):
        if (lst[i])%2 == 0:
            even_num = i
    if even_num == -1:
        return -1
    else:
        return even_num

print(lasteven([3,5,4,11]))
print(lasteven([3,5,1,13]))
print(lasteven([3, 5, 0, 11]))

#secret message

text = 'Batman will try'

def secret(paragraph, pairs):
    string = ''
    for pair in pairs:
        for number in pair:
            string += paragraph[int(number)]
    return string

print(secret('Batman will try', [[0,1], [9,10]]))

#course list
the_list = [("First grade", ["Peter", "Tom", "Anna"]),
 ("Second grade", ["George", "Laura"]),
 ("Third grade", ["Mathias"])]


def course(a_list):
    longest_name = 'a'
    for grade in a_list:
        for i in range(len(grade[1])):
            if len(grade[1][i]) > len(longest_name):
                longest_name = grade[1][i]
    return longest_name

print(course(the_list))

#duke_qin

plan = {"marguerite": 15, "sunflower": 30, "zinnia": 24,
 "dahlia": 16, "ageratum": 10, "peonies": 7, "tulips": 33}

#return {"marguerite": 1, "sunflower": 3, "zinnia": 3, 
# "dahlia": 2, "ageratum": 1, "peonies": 0, "tulips": 4}

def flowers_per_wife(heads, flowers):
    for flower in flowers:
        flowers[flower] = flowers[flower] // heads

    return flowers

print(flowers_per_wife(8, plan))

#set search
def search(liste, sett):
    if len(liste) == 0:
        return -1

    if liste[0] in sett:
        return liste[0]
    
    return search(liste[1:], sett)

print((search([1,2,3,4], {5,6,3,4})))

#accumulate
the_list = [("First grade", ["Peter", "Tom", "Anna"]),
 ("Second grade", ["George", "Laura"]),
 ("Third grade", ["Mathias"])]


def accm(classes):
    final = []
    for classroom in classes:
        for i in range(len(classroom[1])):
            final.append(classroom[1][i])
    return len(final)
print(accm(the_list))

#dictionaries

one = {"Norway":1, "Cuba": 2, "Turkmenistan": 6}
two = {"Cuba": 1, "Turkmenistan": 3}
def add_countries(player1, player2):
    for country in player2:
        if country in player1:
            player1[country] += player2[country]
    return player1

print(add_countries(one, two))

#filter
listone = [1, 2, 5, 2, 6, 3, 5]
setone = {3, 2, 6, 7}
def filt(list1, list2):
    final = []
    for number in list1:
        if number not in list2:
            final.append(number)
    return final

print(filt(listone, setone)) 

#train departures

overview = [["00:11", "Rome"], ["11:00", "Rome"], ["20:11","Moscow"]]

def time_departure(lst, dest):
    if dest == lst[0][1]:
        return (lst[0][0])
    else:
        return time_departure(lst[1:], dest)
        

print(time_departure([["00:11", "Rome"], ["11:00", "Rome"], ["20:11","Moscow"]], 'Rome'))
