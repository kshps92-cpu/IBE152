###Ordvask###

#1 - check
#2 - check
#3 - check
#4 - 
#5 - check


ordliste = []
ordliste_dict = {}
stoppetegn = ['.', ',', '-', ';', '"', "'", '!']               
              
reader = open('eksamen.txt', encoding='utf-8')
result = reader.read()

for ord in result:
    if ord in stoppetegn:
        result = result.replace(ord, ' ')

result = result.split()

for ord in result:
    ordliste.append(ord.lower())

for i in range(len(ordliste) -1):
    if ordliste[i] == 'seff':
        ordliste[i] = 'selvfølgelig'
    elif ordliste[i] == 'g9':
        ordliste[i] = 'geni'
    elif ordliste[i] == 'egh':
        ordliste[i] = 'kødda'        
    elif ordliste[i][0:4] == 'mega' or ordliste[i][0:4] == 'giga' or ordliste[i][0:4] == 'døds' or ordliste[i][0:4] == 'gørr':
        ordliste[i] = ordliste[i][4: ]
    elif ordliste[i] == 'innmari' or ordliste[i] == 'lol':
        ordliste[i] = ''
    elif (ordliste[i] == 'rein' and ordliste[i+1] == 'biff') or (ordliste[i] == 'even' and ordliste[i+1] == 'tyret') or (ordliste[i] == 'koke' and ordliste[i+1] == 'bøker'):
        ordliste[i] = ordliste[i] + ordliste[i+1]
        ordliste[i+1] = ''
        
while '' in ordliste:
    ordliste.remove('')
    
for ord in ordliste:
    if ord not in ordliste_dict:
        ordliste_dict[ord] = 1
    else:
        ordliste_dict[ord] += 1

antall_ord = sum(ordliste_dict.values())
print(ordliste_dict)
print(f'Antall ord funnet: {antall_ord}')
