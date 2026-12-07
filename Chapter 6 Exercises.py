"""def convert_minutes(total_minutes):
    hours = int(total_minutes)//60
    minutes = int(total_minutes)%60
    print(hours , 'hours and' , minutes , 'minutes')
    return (str(hours) + ' hours and ' + str(minutes) + ' minutes')

message = convert_minutes(105)
print('Result:',message)
print(len(message))"""

"""message = convert_minutes(105)
print('Result:', message)
print(len(message))"""

###Part B

"""def sign(x):
    if x > 0:
        return 'positive'
    if x < 0:
        return 'negative'
    else:
        return 'zero'

print(sign(5))
print(sign(-3))
print(sign(0))"""


"""def grade(score):
    if score >= 50:
        return 'pass'
    else:
        return 'fail'

print(grade(49))"""

# 50kr to start
# 15kr per km
# 5 ker per minute
# 20% surcharge at night
"""""
def taxi_fare(km, minutes, night):
    
    final_fare = 50 + 15*km + 5*minutes
    if night:
        final_fare = final_fare*1.2
   
    return round(final_fare)


print(taxi_fare(10, 20, True)//4,(taxi_fare(10, 20, True)%4))
print(taxi_fare(10, 20, True)- (taxi_fare(10, 20, False)))
"""

""""
#Part A
def is_divisible(x,y):
    return x%y == 0

#Part B
def is_leap_year(year):
    return is_divisible(year,4) and (not is_divisible(year,100) or is_divisible(year,400)) 

print(is_leap_year(2024))   # True
print(is_leap_year(2026))   # False
print(is_leap_year(1900))   # False  (divisible by 100, but not by 400)
print(is_leap_year(2000))   # True   (divisible by 400)
print(is_leap_year(4004))   # True   (divisible by 4)

##Part C###
for year in range(1896,1913):
    if is_leap_year(year):
        print(year)"""

###Part D
"""def is_teen(age):
    return 13 <=age <= 19
        
if is_teen(15):
    print('teenager')"""
        
"""def sum_digits(n):
    if n < 10:
        return n 
    else:
        return n%10 + sum_digits(n//10)
    
print(sum_digits(2026))"""
""""
def power(base, exp):
    if not isinstance(exp, int):
        print('exp must be a positive integer')
        return None
    elif exp < 0:
        print('exp cannot be negative')
        return none
    elif exp == 0:
        return 1
    else:
        return base * (power(base, exp-1))

print(power(2,2))"""
"""
def mystery(n):
    if n == 1:
        return 1
    else:
        return n * 2 + mystery(n - 1)

print(mystery(1)) #1
print(mystery(2)) #1+4
print(mystery(3)) #6+4+1 
print(mystery(4)) #8+6+4+1
"""
""""
def count_digits(n):
    if n < 10:
        return 1
    else:
        return 1 + count_digits(n//10)

print(count_digits(333))"""

def savings(amount, years):
    interest = 0.05
    if years == 0:
        return round(amount)
    else:
        return savings((amount + amount*interest), (years-1))

print(savings(1000, 0)) #1000
print(savings(1000, 1)) #1000 + 1000*0.05, 
print(savings(1000, 2))
print(savings(1000, 3))            