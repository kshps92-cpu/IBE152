########Exercise 1##########

def describe_number(number:int):

    
    print('Number:', number)

    print('Doubled:', number*2) 

    print('Squared:', number**2)

describe_number(5)

print("""Exercise complete""")

########Exercise 2##########
def multiplication_table(number):
    for i in range(10):
        print(number, 'x', i+1 , '=' , number*(i+1))

        break 
multiplication_table(2)
print("""Exercise complete""")

########Exercise 3##########
def sum_squares(n):
    total = 0
    for i in range(n+1):
        total += i**2
    return total

total = sum_squares(3)
print(total)

########Exercise 3##########
def average_squares(n):
    total = sum_squares(n)
    return total/n

result = average_squares(5)
print(result)

########Exercise 4##########

def compare_averages(a, b):
    AA = average_squares(a)
    BB = average_squares(b)

    if AA > BB :
        print(AA)
    elif AA == BB:
        print('Equal!')
    else:
        print(BB)

compare_averages(3,3)

########Exercise 5##########
def analyze_numbers(n):
    sum = sum_squares(n)
    average = average_squares(n)

    print(sum)
    print(average)

    if average > 10:
        print('Average is greater than 10.')
    else:
        print('Average is 10 or less.')

analyze_numbers(3)
