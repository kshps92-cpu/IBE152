import datetime
import os
from time import time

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

def erTall (a, b, c):
    """ returnerer True kun hvis alle parametrene er int eller float """
    return (isinstance(a, (int, float))) and (isinstance(b, (int, float))) and (isinstance(c, (int, float)))
      
def innafor (x, tall_1, tall_2):
    """ returner True kun hvis x er mellom fra og til på tallinjen."""
    if erTall(x, tall_1, tall_2) and (tall_1 <= x <= tall_2 or tall_2 <= x <= tall_1):
      print('Tallet er innenfor!')
    else:
      print('Tallet er ikke innenfor!')

def vistreff(søketekst, søkemappe):
    
    startmappe = os.getcwd()
    
  
    os.chdir(søkemappe)
    fil_list = os.listdir()
    funnet = False #flagging, takk co-pilot
    

    for file in fil_list:
      print("Checking:", file)

      if søketekst in file:
        print(os.path.join(os.getcwd(), file)) #Python has a function specifically for joining paths correctly: os.path.join(os.getcwd(), file)) - Thanks copilot!
        funnet = True
      
      if os.path.isdir(file):
        print(file + ' is a folder!')

        funnet_i_undermappe = vistreff(søketekst, file)

        if funnet_i_undermappe:
          funnet = True
   
    os.chdir(startmappe)
    return funnet

def les_logfil(logfil):
  reader = open(logfil)
  linjeteller = 0
  kommandoteller = 0
  for log in reader:
    linjeteller +=1
    felt = log.strip().split()
    
    if len(felt) != 2: #check 2 fields
      print(f'les_logfil: Feil antall felt på linje {linjeteller}')
      continue
    
    try: #check deicmal
      tidspunkt = float(felt[0])
      
    except ValueError as e:
      print(f'feil type i tidspunkt på linje nr. {linjeteller}: {e}')
      continue

    else:
      kommandoteller += 1
      print(f'les_logfil: leste inn linje nr. {linjeteller}: {log}', end='')

  print(f'les_logfil: antall linjer lest inn er {linjeteller} - antall kommandoer lest inn er {kommandoteller}')
  
  reader.close()
    
######################
logfil = 'mittskall.log'

"""Obligatorisk oppgave#4"""
print('Skrevet av Sang Hoon Kim')
print('Velkommen til Mitt Skall v0.04.') #sist oppdatert: 15.10.2026!
print("Tast inn 'hjelp' for å se kommandoene")

les_logfil(logfil)

start = time() #default start is January 1st, 1970

prompt = '> ' 
command = ''
previous_command = ' '

command_count = 0
kmdlog = []

writer = open(logfil, 'a') #'w' for starting anew every time, 'a' for accumulating log

while True:
  command = ''.join(input(prompt)).lower()
  original_command = command

  if command.startswith('p '): # Her fikk jeg hjelp fra KI. Det var ikke så intuitivt for meg å finne denne løsningen, rett og slett. 
    try: 
      n = int(command.split()[1])
      if kmdlog[n]:
        command = kmdlog[n][2]

    except ValueError:
      print('N må være et heltall')

    except IndexError:
      print('Ikke nok kommandoer!')

  if command == 'p':
    if previous_command == ' ' or previous_command == 'p': 
      print("Ingen kommandoer fra før av!")
      continue

    else:
      command = previous_command
  
  if command != False:
    time1 = time()
    command_count +=1
    kmd_tuple = (command_count, time1, original_command)
    kmdlog.append(kmd_tuple) ##################
    writer.write(f'{time1} {original_command} \n') 

  if command == 'hjelp':
    print('Kommandoer som støttes: om, vistid, vismappe, byttmappe, visfiler2, vismiljø2')
    print('visbrukernavn, vispath, nyprompt, hvorlenge, kakeplanlegger, p, pnyeste, peldste, statiskboks')
    print('dynamiskboks, rombe, åpenboks, seil, pyramide, innafor, regnut og avslutt')

  elif command == 'avslutt':
    print('Takk og farvel!')
    print(f'La til {command_count} kommandoer i logfilen!')
    writer.close()
    for nummer, tidspunkt, kommando in kmdlog:
      print('Logg: ', nummer-1,tidspunkt, kommando)
    break
  
  elif command == 'pnyeste':
    try:
      n = int(input('n siste kommandoene i kommandohistorikken!'))
    
      if type(n) is int and n > 0:
        for nummer, tidspunkt, kommando in kmdlog[:-1][-n:]:
          print(nummer-1, tidspunkt, kommando)

    except ValueError:
      print('n må være et positivt heltall!')

  elif command == 'peldste':
    try:
      n = int(input('n første kommandoene i kommandohistorikken!'))
    
      if type(n) is int and n > 0:
        for nummer, tidspunkt, kommando in kmdlog[0:n]:
          print(nummer, tidspunkt, kommando)

    except ValueError:
      print('n må være et positivt heltall!')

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


  elif command == 'visfiler2':
    filelist = os.listdir()
    total = len(filelist)
    counter = 0
    avbrutt = False

    for file in filelist:
        counter += 1
        print('Fil#' + str(counter) + ': ' + file)

        if counter % 20 == 0 and counter < total:
            kommando = input(str(counter) + ' av ' + str(total) + ' filer! Fortsett? (Y/N): ').strip().lower()

            if kommando == 'n':
                print('Brukeren avbrøt visningen!')
                avbrutt = True
                break
            elif kommando != 'y':
                print('Trykk Y eller N! Visningen avbrytes!')
                avbrutt = True
                break
            #else er lik å trykke 'Y'

    if not avbrutt:
        print(str(total) + ' av ' + str(total) + ' filer vist!') 
  
  elif command == 'vismiljø2': #Fersk oppdatering til vismiljø2!
    for miljø in os.environ:
        print(miljø, '--', os.environ[miljø])  
   

  elif command == 'visbrukernavn':
    print(os.environ['USERNAME'])
  

  elif command == 'vispath2':  #Fersk oppdatering takket være obligatorisk oppgave#4!
    paths = os.environ['PATH'].split(';')
    for path in paths:
      print(path)


  elif command == 'finn':
    print("Python is currently here:")
    print(os.getcwd())

    print("Things Python can see here:")
    for file in os.listdir():
      print(file)
    
    søketekst = input("Hva vil du finne? ") #tusen takk co-pilot for - Save both inputs in variables first, then call vistreff() only once:
    søkemappe = input("Hvor skal søket starte? ")
    
    resultat = vistreff(søketekst, søkemappe)
    
    if resultat:
        print("Søkemotoren har funnet en fil eller mappe som inneholder søketeksten!")
    else:
        print("Søkemotoren har ikke funnet noe som inneholder søketeksten!")


  elif command == 'finnprogram': #Fersk oppdatering takket være obligatorisk oppgave#4! 
    paths = os.environ['PATH'].split(';')
    programnavn = input('Programnavn?: ')

    for path in paths:
      try:
          filelist = os.listdir(path)

          if programnavn in filelist:
              print(os.path.join(path, programnavn))

      except:
          pass
  
  elif command == 'åpne': #So your "åpne" command can actually be much simpler than "finnprogram".
    filnavn = input('Fil som skal åpnes?: ')
    try:
      os.startfile(filnavn) #måtte bruke byttmappe for å kunne anvende koden.
    except:
      print('Kunne ikke åpne filen!')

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
  
  elif command == 'innafor':
    print('Nå skal du sjekke om tallet "x" er mellom tall_1 og tall_2!')
    x = float(input('Tallet som skal sjekkes(x): '))
    tall_1 = float(input('tall_1: '))
    tall_2 = float(input('tall_2: '))
    innafor(x, tall_1, tall_2)
  
  elif command == 'regnut':
    uttrykk = input('Uttrykk? ')
    try:
        text = eval(uttrykk)
        print(text)
    except:
        print('Noe er galt!')

  else:
    print('Ukjent kommando!') 

  if command != 'p':
    previous_command = command

  for nummer, tidspunkt, kommando in kmdlog:
    tellefraslutt = nummer - 1 - len(kmdlog)
    print('Logg: ', nummer-1, tellefraslutt, tidspunkt, kommando)