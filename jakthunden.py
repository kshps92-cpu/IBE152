import os
print(os.getcwd())

from datetime import datetime

#Functions
def lagre(oversikt):
  writer = open('test.txt', 'w')
  
  linjer = []

  for idnr, value in oversikt.items():
    values = []
    values.append(f'{idnr:08d}')
    for subvalue in value.values(): 
        values.append(str(subvalue))

    tekst = ', '.join(values)
    linjer.append(tekst)

  for text in linjer:
    writer.write(text + '\n')
  
  writer.close() 
  
def lesInnHunder(hundeliste, dicto, dicto_specs):
  reader = open(hundeliste)
  dicto = {}
  
  for line in reader:
    dicto_specs = {}

    line = line.strip('\n')
    data = line.split(',')
    
    ID = int(data[0].strip())
    navn = data[1].strip()
    fødselsdato = data[2].strip() 
    kjønn = data[3].strip()
    eier = data[4].strip()
    far = data[5].strip()
    
    mor = data[6].strip()

    dicto[ID] = dicto_specs
    
    dicto_specs['navn'] = navn
    dicto_specs['fødselsdato'] = fødselsdato
    dicto_specs['kjønn'] = kjønn
    dicto_specs['eier'] = eier
    dicto_specs['far'] = far
    dicto_specs['mor'] = mor

  reader.close()

  return dicto

#enkel
def visAlleHunder(oversikt):
    for idnr in sorted(oversikt, key=lambda idnr: oversikt[idnr]['navn']):
      print('ID:', idnr, end=' ')
      for kategori in oversikt[idnr]:
        print(kategori + ':', oversikt[idnr][kategori], end=' ')
      print()

def sjekkHunder(oversikt): #virker!
  resultat = {}
  for idnr in oversikt:
    if int((oversikt[idnr]['mor'])) == -1 or int((oversikt[idnr]['far'])) == -1 :
      resultat[idnr] = oversikt[idnr]['navn']
  for idnr in sorted(resultat, key = lambda idnr: resultat[idnr]):
    print("ID:", idnr, resultat[idnr])
#Middels

def nyHund(oversikt):
  idnr = (input('Tast inn idnr! : ')).strip()
  
  if not idnr.isdigit() or len(idnr) != 8:
    print('idnr må være 8-sifret tall!')
    return
    
  elif int(idnr) in oversikt:
    print('idnr er allerede i bruk!')
    return

  else:
    idnr = int(idnr) #####
    print('idnr registrert!')

  navn = input('Tast inn navn! : ').strip() 
  if navn == '':
    print('Hunden må ha et navn!')
    return
  
  tallliste = [0,1,2,3,4,5,6,7,8,9]
  for tall in tallliste:
    if str(tall) in navn:
      print('Navnet kan ikke bestå av tall!')
      return

  else:
    print('Navn er registrert!')  ####

  år = input('Tast inn fødselsdato! - år : ').strip()
  if not år.isdigit():
    print('År må være et tall!')
    return
  else:
    år = int(år)
    print('Fødselsår er registrert!')

  måned = input('Tast inn fødselsdato! - måned : ')
  if not måned.isdigit() or int(måned) == 0 or int(måned) >12: #short-circuit from left to right
    print('Måned må være mellom 1 og 12!')
    return

  else:
    måned = int(måned)
    print('Fødselsmåned er registrert!')

  måned_31 = [1,3,5,7,8,10,12]
  måned_30 = [4,6,9,11]
  februar = 2

  if måned in måned_31:
    dag = (input('Tast inn fødselsdato! - dag : '))
    if not dag.isdigit() or int(dag) == 0 or int(dag) > 31: #short-circuit from left to right
      print('Dag må være et tall mellom 1 og 31!')
      return
    else:
      dag = int(dag)
      print('Fødselsdag er registret')

  if måned in måned_30:
    dag = (input('Tast inn fødselsdato! - dag : '))
    if not dag.isdigit() or int(dag) == 0 or int(dag) > 30: #short-circuit from left to right
      print('Dag må være et tall mellom 1 og 30!')
      return
    else:
      dag = int(dag)
      print('Fødselsdag er registret')

  if måned == februar:
    dag = (input('Tast inn fødselsdato! - dag : '))
    if not dag.isdigit() or int(dag) == 0 or int(dag) > 28: #short-circuit from left to right
      print('Du har oppgitt februar som fødselsmåneden! Dag må være et tall mellom 1 og 28!')
      return
    else:
      dag = int(dag)
      print('Fødselsdag er registret')

  fødselsdato = f'{dag:02d}-{måned:02d}-{år:04d}'
  print(f'Følgende fødselsdato er registrert! : {fødselsdato}')
  
  hund_dato = datetime.strptime(fødselsdato, '%d-%m-%Y') #%y for 2 digit, %Y for 4 digit year format
  print(hund_dato)

  kjønn = (input('Tast inn kjønn! : ' ).lower()).strip()
  if kjønn not in ('hann', 'hunn'):
    print('Kjønnet må være enten hann eller hunn!')
    return
  else:
    print('Kjønn er registrert!')

  eier = input('Tast inn informasjon om eier! : ').strip()
  if eier == '':
    print('Eieren må ha et navn!')
    return
  
  for tall in tallliste:
    if str(tall) in eier:
      print('Navnet kan ikke bestå av tall!')
      return
  else:
    print('Informasjon om eier er registrert!')
  
  far = (input('Tast inn idnr til hundens far(-1 hvis ukjent)! : ')).strip()
  if far == '-1':
    print('Du har oppgitt at idnr til hundens far er ukjent!')
    print('idnr til hundens far er registrert!')  
    far = int(far)

  elif not far.isdigit() or len(far) != 8:
    print('idnr må være 8-sifret tall!')
    return
  
  elif int(far) == idnr:
    print('Hunden kan ikke være sin egen far!')
    return
    
  elif int(far) in oversikt:
    far_dato = datetime.strptime(oversikt[int(far)]['fødselsdato'], '%d-%m-%Y')
    print('Du har identifisert en eksisterende hund som hundens far.','\n' 
          'Følgende er informasjon om hunden som gjelder.')
    print(oversikt[int(far)])
        
    if (oversikt[int(far)]['kjønn']) == 'hunn':
      print('Denne hunden er en hunn! Ugyldig idnr!')
      return
   
    elif hund_dato <= far_dato:
      print('Hunden kan ikke være eldre enn faren sin!')
      return

    elif (hund_dato - far_dato).days < 730:
      print('Faren er for ung til å være hundens far!')
      return
    
    elif (hund_dato - far_dato).days > 3650:
      print('Faren er for gammel til å være hundens far!')
      return
    
    else:
      far = int(far) #####
      print('idnr til hundens far er registrert!')

  else:
    far = int(far) #####
    print('idnr til hundens far er registrert!')

  mor = (input('Tast inn idnr til hundens mor(-1 hvis ukjent)! : ')).strip()

  if mor == '-1':
    print('Du har oppgitt at idnr til hundens mor er ukjent!')
    print('idnr til hundens mor er registrert!')  
    mor = int(mor)

  elif not mor.isdigit() or len(mor) != 8:
    print('idnr må være 8-sifret tall!')
    return
  
  elif far != -1 and far == int(mor):
    print('Samme hund kan ikke registreres som både far og mor!')
    return
  
  elif int(mor) == idnr:
    print('Hunden kan ikke være sin egen mor!')
    return
    
  elif int(mor) in oversikt:
    mor_dato = datetime.strptime(oversikt[int(mor)]['fødselsdato'], '%d-%m-%Y')
    print('Du har identifisert en eksisterende hund som hundens mor.','\n' 
          'Følgende er informasjon om hunden som gjelder.')
    print(oversikt[int(mor)])
        
    if (oversikt[int(mor)]['kjønn']) == 'hann':
      print('Denne hunden er en hann! Ugyldig idnr!')
      return
   
    elif hund_dato <= mor_dato:
      print('Hunden kan ikke være eldre enn moren sin!')
      return

    elif (hund_dato - mor_dato).days < 730:
      print('Moren er for ung til å være hundens mor!')
      return
    
    elif (hund_dato - mor_dato).days > 3650:
      print('Moren er for gammel til å være hundens mor!')
      return
    
    else:
      mor = int(mor) #####
      print('idnr til hundens mor er registrert!')

  else:
    mor = int(mor) #####
    print('idnr til hundens mor er registrert!')
  
  oppsummering = (f'idnr: {idnr}', f'navn: {navn}', f'fødselsdato: {fødselsdato}',
                f'kjønn: {kjønn}', f'eier: {eier}', f'far: {far}', f'mor: {mor}')
  print(f'Oppsummering av registreringen: {oppsummering}')
  
  svar = input('Vil du fullføre registreringen? (J / N): ').lower()
  if svar == 'j':
    oversikt[idnr] = {'navn': navn,
    'fødselsdato': fødselsdato,
    'kjønn': kjønn,
    'eier': eier,
    'far': far,
    'mor': mor
    }
    print('Registreringen er fullført! Takk for at du er medlem av Norsk Jakthundklubb!')
    return
  elif svar == 'n':
    print('Registreringen er avbrutt! Takk for at du er medlem av Norsk Jakthundklubb!')
  else:
    print('Ugyldig svar! Vennligst start registreringen på nytt!')

def endreHund(oversikt):
  hund_idnr = []
  for idnr in oversikt:
    hund_idnr.append(idnr)
  
  print(hund_idnr)

  idnr = (input('Tast inn idnr til hunden som behøver informasjonsendring!: '))
  if not idnr.isdigit() or len(idnr) != 8:
    print('idnr må være 8-sifret tall!')
    return

  idnr = int(idnr)
  if idnr not in oversikt:
    print('Systemet har ikke funnet idnr!')
    return
  
  print(oversikt[idnr])
  print('Vær obs. på formatteringen!')
    
  kategori = input('Tast inn kategorien som du ønsker å endre!: ')
  if kategori in oversikt[idnr]:
    print(oversikt[idnr][kategori])
    endring = input('Tast inn ny data!: ')
      
    endre_data(oversikt, idnr, kategori, endring)

  else:
    print('Kategorien finnes ikke!')
    return

def endre_data(oversikt, idnr, kategori, endring):
  if kategori not in ['navn', 'fødselsdato', 'kjønn', 'eier']: 
    if kategori == 'far' or kategori == 'mor':
      if endring == '-1':
        oversikt[idnr][kategori] = int(endring)
      
      elif endring.isdigit() and len(endring) == 8:
        if int(endring) != idnr:
          oversikt[idnr][kategori] = int(endring)
        else:
          print('Ugyldig verdi!')
    
    else:
      print('Ugyldig verdi!')
  
  else:
    oversikt[idnr][kategori] = endring

def slettHund(oversikt):
  hund_idnr = []
  for idnr in oversikt:
    hund_idnr.append(idnr)
  print(hund_idnr)

  slettet_idnr = input('Tast inn idnr til hunden som du ønsker å slette!: ')
  if not slettet_idnr.isdigit() or len(slettet_idnr) != 8:
    print('idnr må være 8-sifret tall!')
    return
  
  slettet_idnr = int(slettet_idnr)
  if slettet_idnr not in oversikt:
    print('Systemet har ikke funnet idnr!')
    return

  else:
    slettet_hund_data = oversikt.pop(slettet_idnr)
    visAlleHunder(oversikt)
    print('Oppdatert oversikt!')
    print(f'Hunden ({slettet_idnr} : {slettet_hund_data['navn']}) er nå slettet fra databasen!')
    return (slettet_idnr, slettet_hund_data)

def angreSlett(oversikt, slettet_hund):
  if slettet_hund is None:
    print('Det finnes ingen sletting å angre!')
    return None
  
  slettet_idnr = slettet_hund[0]
  slettet_hund_data = slettet_hund[1]
  
  print(f'Vil du angre sletting av {slettet_hund}?')
  
  svar = input('J / N: ' ).lower().strip()
  if svar == 'j':
    oversikt[slettet_idnr] = slettet_hund_data
    print('Slettingen er angret! Hunden er tilbake i databasen!')
    slettet_hund = None
    return None
  
  elif svar == 'n':
    print('Slettingen er ikke angret!')
    return slettet_hund
  
  else:
    print('Ugyldig svar! Vennligst start på nytt!')
    return slettet_hund
    
def visetterkommere(oversikt, idnr=None):    

    if idnr is None:
      idnr = input('Tast inn idnr til hunden!: ')
      
      if not idnr.isdigit() or len(idnr) != 8:
        print('idnr må være 8-sifret tall!')
        return
      
      elif int(idnr) not in oversikt:
        print('Systemet har ikke funnet idnr!')
        return
      
    idnr = int(idnr)
    funnet = False
    for hund in oversikt:
      if (idnr) == int(oversikt[hund]['far']):
        funnet = True
        print(f'Hunden {idnr} er faren til hunden {hund}!')
        visetterkommere(oversikt, hund)
          
      elif (idnr) == int(oversikt[hund]['mor']):
        funnet = True
        print(f'Hunden {idnr} er moren til hunden {hund}!')
        visetterkommere(oversikt, hund)
        
    if not funnet:
      print(f'Hunden {idnr} har ingen etterkommere.')

def visAner(oversikt, idnr=None):    

  if idnr is None:
    idnr = input('Tast inn idnr til hunden!: ')
      
    if not idnr.isdigit() or len(idnr) != 8:
      print('idnr må være 8-sifret tall!')
      return
      
    elif int(idnr) not in oversikt:
      print('Systemet har ikke funnet idnr!')
      return
      
  idnr = int(idnr)

  far_liste = []
  mor_liste = []
  
  if oversikt[idnr]['far'] != '-1':
    far_linje = int(oversikt[idnr]['far'])
                    
    if far_linje in oversikt:
      far_liste.append(far_linje)

      nye_fedre, nye_mødre = visAner(oversikt, far_linje)

      far_liste += nye_fedre
      mor_liste += nye_mødre

  if oversikt[idnr]['mor'] != '-1':
    mor_linje = int(oversikt[idnr]['mor'])

    if mor_linje in oversikt:
      mor_liste.append(mor_linje)

      nye_fedre, nye_mødre = visAner(oversikt, mor_linje)

      far_liste += nye_fedre
      mor_liste += nye_mødre

  return far_liste, mor_liste


  
  
#####################################

hunder = {}
hunder_specs = {}

#####################################

hundeoversikt = (lesInnHunder('test.txt', hunder, hunder_specs)) #hovedoversikten
hund_idnr = []
for idnr in hundeoversikt:
    hund_idnr.append(idnr)
print(hund_idnr)
slettet_hund = False

print(f'Har lest inn {len(hundeoversikt)} hunder fra filen!')
print('Velkommen til Norsk Jakhundklubb sitt dataprogram!','\n'
      'Tilgjengelige komandoer: vis, sjekk, ny, endre, slett, angre, ' \
      'vis etterkommere, ' \
      'vis aner, lagre, avslutt')

prompt = 'Skriv inn hva du ønsker: ' 
command = ' '

#########Forsøksterminal
lagre(hundeoversikt)
#########Forsøksterminal

while command:
  command = (input(prompt).lower()).strip()

  if command == 'vis':
    visAlleHunder(hundeoversikt)

  elif command == 'avslutt':
    if slettet_hund:
      print('Du har slettet en hund fra databasen!','\n'
            'Vil du avslutte programmet allikevel?')
      print(slettet_hund)
      svar = input('J / N: ' ).lower().strip()
      if svar == 'j':
        print('Takk for at du bruker datasystemet vårt!')
        break
        
      elif svar == 'n':
        print('Slettingen er ikke angret!')
  
      else:
        print('Ugyldig svar! Vennligst start på nytt!')
    else:
        print('Takk for at du bruker datasystemet vårt!')
        break      
      
  elif command == 'sjekk':
    print('Hunder uten data om sin mor eller far: ')
    sjekkHunder(hundeoversikt)

  elif command == 'ny':
    visAlleHunder(hundeoversikt)
    nyHund(hundeoversikt)
    
  elif command == 'endre':
    endreHund(hundeoversikt)

  elif command == 'slett':
    slettet_hund = slettHund(hundeoversikt)
  
  elif command =='angre':
    slettet_hund = angreSlett(hundeoversikt, slettet_hund)

  elif command == 'vis etterkommere':
    hund_idnr = []
    for idnr in hundeoversikt:
      hund_idnr.append(idnr)
    print(hund_idnr)
    visetterkommere(hundeoversikt)

  elif command == 'vis aner':
    far_liste, mor_liste = visAner(hundeoversikt)
    print('Fedre:', far_liste)
    print('Mødre:', mor_liste)  

  elif command == 'lagre':
    lagre(hundeoversikt)
    print('Oppdatert oversikt lagret som .txt fil!')
    
  else:
    print('Kommandoen finnes ikke!')