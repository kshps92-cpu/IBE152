from time import time
from datetime import datetime
import os

kommando = True
forrige_kommando = None

kommando_liste = ['hjelp', 'vistid', 'avslutt', 'admin', 'ikkeadmin', 'lesfil', 'vis', 'viselengde', 'ny', 'slett', 'angre', 'søk', 'lagre', 'p']
brukt_kommando_liste = {}
ukjent_kommando_liste = []
prompt = '< '

maksforsøk = 0
karantene_tid = int(30)
tilatte_passord = ('jack', 'john', 'james')

nåtid = time()

målinger = []
vislinje = 20
endring = False
lagring = False


#Functions

def karantenetid_fil():
    writer = open('karantenetid.txt', 'w')
    writer.write(str(nåtid))
    writer.close()

def erTidsstempel(x):
    if type(x) == float and len(str(x)) == 18:
        return True
    else:
        return False

def erMålernummer(y):
    if type(y) == int and 1 <= y <= 10:
        return True
    else:
        return False
        

def erMåleverdi(z):
    if type(z) == float and -50.0 <= z <= 20.0:
        return True
    else:
        return False

def lesfil(filnavn):
    
        reader = open(filnavn, 'r')
        tidsstempelfeil = 0
        målernummerfeil = 0
        måleverdifeil = 0

        forrige_verdi = 0

        for line in reader:
        
            line = line.strip()
            x, y, z = line.split(',')

            try:
                x = float(x)
            except ValueError:
                tidsstempelfeil += 1
                continue
            try:
                y = int(y)
            except ValueError:
                målernummerfeil += 1
                continue

            try:
                z = float(z)
            except ValueError:
                måleverdifeil += 1
                continue

            if erTidsstempel(x) is False or float(x) < forrige_verdi:
                tidsstempelfeil += 1
            elif erMålernummer(y) is False:
                målernummerfeil += 1    
            elif erMåleverdi(z) is False:
                måleverdifeil += 1
        
            elif erTidsstempel(x) and erMålernummer(y) and erMåleverdi(z):
                t = (x, y, z)
                if t not in målinger:
                   målinger.append(t)
                   målinger.sort()

            forrige_verdi = float(x)

        reader.close()
        return (tidsstempelfeil, målernummerfeil, måleverdifeil)

def vis(x, N):
    for i in range(len(x)):
        print(x[i])
        if i+1 == len(x):
            print(f'Har vist {len(x)} målinger.')
        elif (i+1)%N == 0:
            svar = input(f'Har vist {i+1} av totalt {len(x)} målinger.\nTrykk en tast for å gå videre eller "x"for å avslutte visningen.')
            if svar == '':
                continue
            elif svar == 'x':
                return None

def lagre_målinger():
    filnavn = input('Oppgi ønsket filnavn: ')
    if os.path.exists(filnavn):
        svar = input('Filnavnet finnes allerede. Skal filen overskrives? (j/n) ').lower()

        if svar == 'j':
            writer = open(filnavn, 'w')
            for i in range(len(målinger)):
                line = ','.join(map(str,målinger[i]))
                if i == len(målinger) - 1:
                    writer.write(line)
                else:
                    writer.write(line + '\n')
            writer.close()

        elif svar == 'n':
            print('Lagring avbrutt!')
            return None

        else:
            print('Lagring avbrutt!')
            return None
    else:
        writer = open(filnavn, 'w')
        for i in range(len(målinger)):
            line = ','.join(map(str,målinger[i]))
            if i == len(målinger) - 1:
                writer.write(line)
            else:
                writer.write(line + '\n')
        writer.close()


###
print('Welcome to Program!')
while kommando:
    
    kommando = (input(prompt).lower().replace(' ',''))
    nåtid = time()

    reader = open('karantenetid.txt', 'r')
    line = reader.readline()
    reader.close()
    
    try:
        if (float(nåtid) - float(line)) >= float(karantene_tid):
            maksforsøk = 3
            open('karantenetid.txt', 'w').close()
            print('Karantenetid ferdig! Prøv på nytt!')

    except ValueError:
        pass

    er_p = False

    if kommando == 'p':
        er_p = True
        if 'p' not in brukt_kommando_liste:
            brukt_kommando_liste['p'] = 1
        elif kommando == 'p':
            brukt_kommando_liste['p'] += 1
        if forrige_kommando is None or forrige_kommando == 'p':
            print('Vi har ingen tidligere kommandoer å utføre.')
        else:
            kommando = forrige_kommando
        
    if kommando in kommando_liste and er_p == False:
        if kommando not in brukt_kommando_liste:
            brukt_kommando_liste[kommando] = 1
        else:
            brukt_kommando_liste[kommando] += 1

    elif kommando not in kommando_liste:
        if kommando not in ukjent_kommando_liste:
            ukjent_kommando_liste.append(kommando)

    forrige_kommando = kommando

    if kommando == 'hjelp':
        print(f'Tilgjengelige kommandoer: {kommando_liste}')

    elif kommando == 'vistid':
        print(nåtid)

    elif kommando == 'avslutt':
        if endring == True:
            svar = input('Du har endringer som ikke er lagret. Ønsker du å avslutte likevel uten lagring (skriv "avslutt"), eller ønsker du å lagre først (skriv "lagre"), eller ønsker du å ikke avslutte (skriv "fortsett")?')

            if svar == 'lagre':
                lagre_målinger()
                lagring = True
                endring = False

            elif svar == 'fortsett':
                None
            
            elif svar == 'avslutt':  
                for brukt_kommando in brukt_kommando_liste:
                    if brukt_kommando_liste[brukt_kommando] == 1:
                        print(f'{brukt_kommando}: {brukt_kommando_liste[brukt_kommando]} gang')
                    else:
                        print(f'{brukt_kommando}: {brukt_kommando_liste[brukt_kommando]} ganger')
                ukjent_kommando_liste = ', '.join(ukjent_kommando_liste)
                print(f'ukjente kommandoer: {ukjent_kommando_liste}')
                break
        else:
            for brukt_kommando in brukt_kommando_liste:
                if brukt_kommando_liste[brukt_kommando] == 1:
                    print(f'{brukt_kommando}: {brukt_kommando_liste[brukt_kommando]} gang')
                else:
                    print(f'{brukt_kommando}: {brukt_kommando_liste[brukt_kommando]} ganger')
            ukjent_kommando_liste = ', '.join(ukjent_kommando_liste)
            print(f'ukjente kommandoer: {ukjent_kommando_liste}')
            break        

    elif kommando == 'admin':
        
        reader = open('karantenetid.txt', 'r')
        line = reader.readline()
        reader.close()
                    
        if maksforsøk == 0:
            if line == '':
                maksforsøk = 3
                open('karantenetid.txt', 'w').close()
            
        if maksforsøk > 0:        
            print(f'Antall innloggingsforsøk igjen: {maksforsøk}')
            passord = input('Tast inn passord: ')
            if passord not in tilatte_passord:
                maksforsøk -=1
                print(f'Antall innloggingsforsøk igjen: {maksforsøk}')
                if maksforsøk == 0:
                    print('Ingen forsøk igjen! Karantene innført!')
                    karantenetid_fil()
            else:
                print('Administrator modus!')
                maksforsøk = 3
                prompt = 'ADMIN> '

        else:
            print(f'Karantenetid! {round(karantene_tid - (float(nåtid) - float(line)))} sekunder igjen!')

    elif kommando == 'ikkeadmin':
        prompt = '< '

    elif kommando == 'lesfil':
        feil = (lesfil(input('Oppgi filnavnet: ')))
        print(f'Leste inn {len(målinger) + sum(feil)} nye målinger. Totalt:{len(målinger)} målinger.\nAntall linjer som ble ignorert på grunn av feil:{(sum(feil))}')

    elif kommando == 'vis':
        if len(målinger) == 0:
            print('Ingen data funnet!')
        else:
            (vis(målinger, vislinje))

    elif kommando == 'viselengde':
        vislinje = int(input('Tast inn nytt antall linjer som skal vises før pause: '))
        vis(målinger, vislinje)
        vislinje = 20

    elif kommando == 'ny':
        if prompt == 'ADMIN> ':
            y = int(input('Målenummer: '))
            if erMålernummer(y):
                z = float(input('Måleverdi: '))
                if erMåleverdi(z):
                    x = nåtid
                    ny = (x, y, z)
                    print(ny)

                    målinger.append(ny)
                    målinger.sort()
                    print('Ny måling lagt til!')
                    backup_målinger = []
                    endring = True

                else:
                    print('Feil i måleverdi. Må være en verdi mellom -50.0 og 20.0.')
            else:
                print('Feil i målenummer. Må væren en verdi mellom 1 og 10.')
        else:
            print('Kan ikke utføre dette, da du ikke har admintilgang.')

    elif kommando == 'slett':
        if prompt == 'ADMIN> ':
            svar = input('Tast inn "ja" for å slette alle målinger: ').lower()
            if svar == 'ja':
                backup_målinger = målinger
                målinger = []
                endring = True
            else:
                print('Sletting avbrutt!')
        
        else:
            print('Kan ikke utføre dette, da du ikke har admintilgang.')

    elif kommando == 'angre':
        if prompt == 'ADMIN> ':
            svar = input('Tast inn "ja" for å angre sletting: ').lower()
            if svar == 'ja':
                målinger = backup_målinger
                endring = False
            else:
                print('Angring avbrutt!')
        else:
            print('Kan ikke utføre dette, da du ikke har admintilgang.')

    elif kommando == 'søk':
        svar = input('1 for målernummer, 2 for temperatur ')
        if svar == '1':
            x = int(input('målernummer x: '))
            templiste = []
            for data in sorted(målinger):
                if data[1] == x:
                    templiste.append(data)
            vis(templiste, vislinje)
            templiste = []

        if svar == '2':
            x = int(input('temperatur x: '))
            templiste = []
            for data in sorted(målinger):
                if data[2] >= x:
                    templiste.append(data)
            vis(templiste, vislinje)
            templiste = []

    elif kommando == 'lagre':
        lagre_målinger()
        lagring = True
        endring = False

    elif kommando not in kommando_liste or forrige_kommando not in kommando_liste:
        print('Ukjent kommando!')


