class time:
    """Represents a time of day"""

lunch = time
lunch.hour = 1
lunch.minute = 30
lunch.seconds = 2

print(lunch.hour) #11

total_minutes = (lunch.hour * 60) + lunch.minute

print(total_minutes)


print(f'{lunch.hour:02d}:{lunch.minute:02d}:{lunch.seconds:02d}')


def print_time(time):
    s = (f'{time.hour:02d}:{time.minute:02d}:{time.seconds:02d}')
    print(s)

print_time(lunch)

Girl1 = 'Jenni'
Girl2 = 'Silje'

class Size:
    """For Three Size"""

def three_size(bust, waist, hip):
    size = Size()
    size.bust = bust
    size.waist = waist
    size.hip = hip
    return size

size = three_size(42, 30, 41)
print(size)

def print_three_size(size):
    s = f'She has size {size.bust} - {size.waist} - {size.hip}.'
    print(s)

print_three_size(three_size(42,30,42))

print('############################')

Girl5_size = (three_size(40, 31, 41))
print_three_size(Girl5_size)

Girl5_size.bust += 1
Girl5_size.waist += 3
Girl5_size.hip += 2

print_three_size(Girl5_size)

def plastic_surgery(size, bust, waist, hip):
    size.bust += bust
    size.waist += waist
    size.hip += hip

    if size.hip >= 45:
        difference_hip = size.hip - 45
        size.hip -= difference_hip
        size.waist += difference_hip

    if size.waist >= 35:
        difference_waist = size.waist - 35
        size.waist -= difference_waist
        size.bust += difference_waist
    

Girl4_size = three_size(39, 29, 38)
plastic_surgery(Girl4_size, 1, 2, 3)
print_three_size(Girl4_size)


from copy import copy

Girl6_size = three_size(20, 30, 40)
clone_Girl6_size = copy(Girl6_size)

print(Girl6_size)
print(clone_Girl6_size)

print(Girl6_size is clone_Girl6_size) #not the same object
print(Girl6_size == clone_Girl6_size) #not the same, even though they contain same data. For programmer defined classes, == works the same away as is.


def clone_plastic_surgery(size, bust, waist, hip):
    clone_size = copy(size)    
    plastic_surgery(clone_size, bust, waist, hip)
    return clone_size

clone_Girl6_size = clone_plastic_surgery(Girl6_size, 5, 10, 10)
print_three_size(clone_Girl6_size) # 35 - 35 - 45
print_three_size(Girl6_size)


print(type(size))
print(type(clone_Girl6_size))

print(isinstance(Girl6_size, Size))
print(hasattr(Girl6_size, 'bust'))

print(vars(Girl6_size))

from doctest import run_docstring_examples


class Date:
    """Year, month and day."""

def make_date(year:int, month:int, day:int):
    if month > 12 or day > 31:
        print('Month can be up to 12, and day up to 31!')
    date = Date()
    date.year = year
    date.month = month
    date.day = day
    return date

make_date(1992, 2, 20)

birthday1 = make_date(1933, 6, 22)
birthday2 = make_date(1933, 9, 17)

def print_date(date): #Date should be make_date(x,y,z)
    print(f'{date.year:04d}-{date.month:02d}-{date.day:02d}')

print_date(make_date(123,2,2))
    
def date_to_int(date):
    result = date.year*10000 + (date.month*100) + date.day
    return result

print(date_to_int(make_date(1992,2,20)))

def is_after(d1, d2):
    if date_to_int(d1) - date_to_int(d2) > 0:
        return True
    else:
        return False

print(is_after(birthday1, birthday2))
print(is_after(birthday2, birthday1))    


