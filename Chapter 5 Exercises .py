"""""
###Part A
def convert_minutes(total_minutes):
    hours = int(total_minutes)//60
    minutes = int(total_minutes)%60
    print(total_minutes , 'minutes is', hours , 'hours and' , minutes , 'minutes.')

convert_minutes(105)
convert_minutes(250)

###Part B

x = 2026

print(x%10)
print(x%100)
print(x%4 == 0)

###Part C

start = 10
duration = 5

print((start+duration)%12)"""

####Part A

"""def describe(x):
    print(x != 0)
    print( 1 <= x <= 99)
    print(x%3==0 or x%5==0)
    print(not x > 50) #not always goes in front of the comparison

describe(15)
print('---')
describe(0)

###Part B

print(type(True)== bool)""" 

###
"""
def is_triangle(a,b,c):
    if a + b < c or a + c < b or b + c < a:
        print('No')
    else:
        print('Yes')

is_triangle(4, 5, 6)    # Yes
is_triangle(1, 2, 3)    # Yes
is_triangle(6, 2, 3)    # No
is_triangle(1, 1, 12)   # No

def grade(score):
    if score >= 90:
        print('A')
    elif score >= 80:
        print('B')
    elif score >= 70:
        print('C')   
    else:
        print('F')

grade(90)
grade(80)
grade(70)
grade(60)

#If the lowest condition threshold is presented first by the use of 'if', the condition is met regardless of whether the score is 90, 80 or 70. It should be the other way around.

def pos_even(x):
    if x > 0 and x % 2 == 0:
        print('positive and even')
    else:
        print('negative or odd')

pos_even(4)
pos_even(3)
pos_even(-2)
"""
###
def countdown_by_two(n):
    if n <= 0:
        print('Blastoff!')
    else:
        print(n)
        countdown_by_two(n - 2)

countdown_by_two(5)

#Part B
def recurse(n, s):
    if n == 0:
        print(s)
    else:
        recurse(n - 1, n + s)

recurse(3, 0)
#3,0
#2,3
#1,5
#0,6
#6
"""
print('#Part C')

def print_digits(n):
    if n < 10:              # base case: n is a single digit
        print(n)
    else:
        print(n%10)       # print the last digit
        print_digits(n//10)  # call again with the rest

#2026

#6 - print 6 - 2026//10 = 202
#2 - print 2 - 202//10 = 20
#0 - print 0 - 20 //10 = 2
#2 - print 2

print_digits(6) #6
print_digits(13) #3 #1
print_digits(127) #7 #2 #1
"""
"""def is_triangle():
    a = int(input('Length 1?\n'))
    if a <= 0:
        print('Lengths must be positive.')
    else:    
        b = int(input('Length 2?\n'))
        if b <= 0:
            print('Lengths must be positive.')
        else: 
            c = int(input('Length 3?\n'))  
            if c <= 0: 
                print('Lengths must be positive.')
            
            elif a + b < c or a + c < b or b + c < a:
                print('Not a triangle!')
            else: 
                print('A triangle!')
    
#is_triangle(4, 5, 6)    # Yes
#is_triangle(1, 2, 3)    # Yes
#is_triangle(6, 2, 3)    # No
#is_triangle(1, 1, 12)   # No

is_triangle()"""

##

def check_age():
    age = int(input('How old are you?\n'))
    if age >= 18:
        print('Adult')
    else:
        print('Minor')

check_age()