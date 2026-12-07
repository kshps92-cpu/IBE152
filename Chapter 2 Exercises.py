#=========Exercise 1

name = 'Sang Hoon'
age = 34
height = '1.64 meters'

print('My name is', name, 'I am', age, 'years old, and I am', height, 'meters tall.')

#=========Exercise 2

price = 500
quantity = 3
discount = 0.10

print(price*quantity*(1-discount))

#===========Exercise 3

length = 10
width = 5

print(length*width)
print(2*(length+width))

#==========Exercise 4

x = 10

x = x+5
print(x)

x = x*2
print(x)


#=======Exercise 5
first_name = "Sang"
last_name = "Hoon"

full_name = first_name +' '+ last_name
print(full_name)

#======Exercise 6
attendees = 137
ticket_price = 280
venue_cost = 12500
food_per_person = 95

ticket_revenue = attendees*ticket_price
print(ticket_revenue)

food_cost = attendees*food_per_person
print(food_cost)
total_cost = venue_cost + food_cost
print(total_cost)

profit = ticket_revenue - total_cost
print(profit)

average_revenue =  ticket_revenue/attendees
print(average_revenue, 'here')

full_tables = (attendees // 8)
print(full_tables)
remaining_people = (attendees % 8) 
print(remaining_people)

tables_needed = (attendees + 8 - 1) // 8
print(tables_needed)

total_capacity = tables_needed*8
print(total_capacity)

empty_seats = total_capacity - attendees
print(empty_seats)

empty_percentage = round(empty_seats/total_capacity*100, 2)
print(empty_percentage)

print(type(ticket_revenue))
print(type(average_revenue))
print(type(full_tables))
print(type(remaining_people))
print(type(empty_percentage))
