"""
class Time:

    def print_time(self):
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        print(s)
    
    def time_to_int(time):
        minutes = time.hour * 60 + time.minute
        seconds = minutes * 60 + time.second
        return seconds

    def int_to_time(seconds):
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return make_time(hour, minute, second)

    def add_time(self, hours, minutes, seconds):
        duration = make_time(hours, minutes, seconds)
        seconds = Time.time_to_int(self) + Time.time_to_int(duration)
        return Time.int_to_time(seconds) 

    def is_after(self, other):
        assert self.is_valid(), 'self is not a valid Time'
        assert other.is_valid(), 'other is not a valid Time'
        return self.time_to_int() > other.time_to_int()

    def __str__(self):
            s= f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
            return s
    
    def __init__ (self, hour=0, minute=0, second=0):
        self.hour = hour
        self.minute = minute
        self.second = second

    def __add__(self, other):
        seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(seconds)

    def is_valid(self):
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute >= 60 or self.second >= 60:
            return False
        if not isinstance(self.hour, int) or not isinstance(self.minute, int):
            return False
        return True
    
    def subtract_time(self, other):
            return time_to_int(self) - time_to_int(other)

    def is_after(t1, t2):
        return time_to_int(t1) > time_to_int(t2)

def make_time(hour, minute, second):
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time
    
start = make_time(9,40,0)

Time.print_time(start)
start.print_time()

print(start.time_to_int())

start = Time.int_to_time(34800)
start.print_time()

end = start.add_time(1, 32, 0)
end.print_time()

print(end.is_after(start))

print(end.__str__())
print(str(end))
print(end)

time = Time(9,40,0)
print(time)

time = Time()
print(time)

time= Time(9)
print(time)

time = Time(9,45)
print(time)

duration = Time(1, 32)
end = start + duration
print(end)
"""



class Date:
    """Year, month and day."""

    """def make_date(year:int, month:int, day:int):
        if month > 12 or day > 31:
            print('Month can be up to 12, and day up to 31!')
        date = Date()
        date.year = year
        date.month = month
        date.day = day
        return date"""#replaced by __init__
    
    def __str__(self): #date should be make_date(date)
            return (f'{self.year:04d}-{self.month:02d}-{self.day:02d}')

    def date_to_int(self):
            result = self.year * 10000 + self.month * 100 + self.day
            return result

    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
    
    def is_after(self, other):
            if self.date_to_int() > other.date_to_int():
                return True
            else:
                return False
                
print('#############################################')

birthday = Date(1992,2,20)
birthday1 = Date(1995,1,21)

print(birthday.__str__())

print(birthday.is_after(birthday1))