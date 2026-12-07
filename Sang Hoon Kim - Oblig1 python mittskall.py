import datetime
import os
from time import time

"""Obligatorisk oppgave#1"""
print('Student: Sang Hoon Kim')
print('Velkommen til Mitt Skall v0.01.')
print("Tast inn 'hjelp' for å se kommandoene")

start = time()

prompt = '> '
command = ' '

while command:
  command = input(prompt)

  if command == 'hjelp':
    print('Kommandoer som støttes: om, vistid, vismappe, byttmappe, visfiler, vismiljø, visbrukernavn, vispath, nyprompt, hvorlenge, kakeplanlegger, avslutt')

  elif command == 'avslutt':
    print('Takk og farvel!')
    break

  elif command == 'om':
    print('mittskall.py Sang Hoon Kim A/S, v.0.01 August 2026, Lisens: SHK')
    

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
    print(os.environ['USER'])
  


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

  else:
    print('Ukjent kommando!')
    command = input(prompt)
  
  