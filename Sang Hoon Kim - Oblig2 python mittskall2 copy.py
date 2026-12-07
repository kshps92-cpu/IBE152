import datetime
import os
from time import time

"""Obligatorisk oppgave#2"""
print('Skrevet av Sang Hoon Kim')
print('Velkommen til Mitt Skall v0.02.')
print("Tast inn 'hjelp' for å se kommandoene")

###Funksjoner####

def tegnstatiskboks():
    print('*'*4)
    print('*'*4)
    print('*'*4)
    print('*'*4)

def tegnboks(tegn, x: int):
    for i in range(x):
      print(tegn*x)

def tegnrombe(tegn, høyde:int, bredde:int):
    for i in range(høyde):
      print(" "*i+(tegn)*bredde) #print() puts a space between its arguments by default.

def tegnåpenboks(tegn, høyde:int, bredde:int):
    for i in range(høyde):
      if i == 0:
        print(tegn*bredde)
      elif i == høyde - 1:
        print(tegn*bredde) #fjerner tegn i alle etasjer unntatt den første og den siste
      else:
        print(tegn+" "*(bredde-2)+tegn)

def tegnseil(tegn, høyde):
    for i in range(høyde):
      print(tegn*(i+1))

def tegnpyramide(tegn, høyde: int):
    for i in range(høyde):
        print(" "*((høyde-i+1)//2)+tegn*(i+1))

###Funksjoner

start = time()

prompt = '> ' 
command = ''
previous_command = ' '

while True:
  command = ''.join(input(prompt)).lower()

  if command == 'p':
    if previous_command == ' ' or previous_command == 'p': 
      print("Ingen kommandoer fra før av!")
      continue

    else:
      command = previous_command

  if command == 'hjelp':
    print('Kommandoer som støttes: om, vistid, vismappe, byttmappe, visfiler, vismiljø')
    print('visbrukernavn, vispath, nyprompt, hvorlenge, kakeplanlegger, p, statiskboks')
    print('dynamiskboks, rombe, åpenboks, seil, pyramide og avslutt')

  elif command == 'avslutt':
    print('Takk og farvel!')
    break

  elif command == 'om':
    print('mittskall2.py Sang Hoon Kim A/S, v.0.02 September 2026, Lisens: SHK')
    

  elif command == 'vistid':
    now = datetime.datetime.now()
    print(now.strftime('%Hh %Mm %Ss %A %Z %B %d %Y'))


  elif command == 'vismappe':
    print(os.getcwd())


  elif command == 'byttmappe':
    print('.. betyr ett nivå oppover')
    folder = input(prompt)
    if folder:
       os.chdir(folder)
    print('New working location', os.getcwd())


  elif command == 'visfiler':
    filelist = os.listdir()
    print(filelist)
   


  elif command == 'vismiljø':
    print(os.environ)
   


  elif command == 'visbrukernavn':
    print(os.environ['USERNAME'])
  


  elif command == 'vispath':
    print(os.environ['PATH'])


  elif command == 'nyprompt':
    prompt= input('Oppgi ny prompt:')
    print('Ny prompt:', prompt)
  

  elif command == 'hvorlenge':

    nåtid = time()

    forløp = round(nåtid - start)

    timer = forløp//3600
    minutter = (forløp%3600) // 60
    sekunder = forløp% 60


    print('Forløpt tid:', timer, 'timer', minutter, 'minutter', sekunder, 'sekunder')
   

  elif command == 'kakeplanlegger':
    gjester = int(input('Hvor mange gjester kommer i dag?'))
    print(gjester, 'gjester kommer!')

    kakestykker = int(input('Hvor mange kakestykker per kake?'))
    print(kakestykker, 'kakestykker per kake!')

    print('Vi må kjøpe',(gjester + kakestykker - 1) // kakestykker, 'kaker!')

  elif command == 'statiskboks':
    tegnstatiskboks()

  elif command == 'dynamiskboks':
    tegn = input('Oppgi tegn')
    N = input('Oppgi N')
    tegnboks(tegn,int(N))

  elif command == 'rombe':
    tegn = input('Oppgi tegn')
    høyde = input('Oppgi høyde')
    bredde = input('Oppgi bredde')
    tegnrombe(tegn, int(høyde), int(bredde))

  elif command == 'åpenboks':
    tegn = input('Oppgi tegn')
    høyde = input('Oppgi høyde')
    bredde = input('Oppgi bredde')
    tegnåpenboks(tegn, int(høyde), int(bredde))

  elif command == 'seil':
    tegn = input('Oppgi tegn')
    høyde = input('Oppgi høyde')
    tegnseil(tegn,int(høyde))

  elif command == 'pyramide':
    tegn = input('Oppgi tegn')
    høyde = input('Oppgi høyde')
    tegnpyramide(tegn, int(høyde)) 
    
  else:
    print('Ukjent kommando!') 

  if command != 'p':
    previous_command = command