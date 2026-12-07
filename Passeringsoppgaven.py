"""
##Bilnumrene skal bestå av 2 bokstaver (stor A til stor Z) etterfulgt av minst 5 tall på rad.  Første passering ligger på første linje, 
andre passering på andre linje, og så videre. Det kan forekomme tomme linjer, disse skal ignoreres. 
Et bilnummer kan av og til ha blanke foran og etter seg. Enkelte nummer kan være feil avlest. 
Av de 5 linjene under er det feil i linje 1, 3 og 4.  Linje 1 har for få tall, mens linje 3 og 4 inneholder ulovlige tegn.

Deloppgave 1 (enklest)
Lag den boolske funksjonen erRegnr(x) som sjekker om x er et gyldig bilnummer.  Lag en funksjon visUgyldige(f) som leser inn bilnummer fra fil 
med filnavn f, og skriver ut (på skjerm) alle bilnummer som ikke er gyldig. Tomme linjer skal ignoreres.

Deloppgave 2 (middels)
Skriv funksjonen finnpass(f,n) som returnerer det første bilnummeret som har n passeringer på rad i filen med filnavn f.  
Den svarer "ingen" ved ingen treff.

Lag funksjonen testfinn(f) som med ei forløkke påkaller finnpass(f, x) med x lik 0, 1, 2, 3, 4, 5 og 
skriver ut "<regnr> har <x> på rad" eller "ingen har <x> på rad".

Deloppgave 3 (vanskeligst)
Lag den boolske funksjonen erPalindromisk(x) som sjekker om bilnummer x har en talldel som er palindromisk. Eksempel

EE12321 gir True
AB989989 gir True
UR12344327 gir False
Funksjonen skal benytte seg av det Downey kaller "solving by reducing to a previously solved problem".  
Altså skal den løse problemet ved å kalle på en annen funksjon, i dette tilfelle isreverse, slik vist i boka.

Lag funksjonen visPalindromer(f) som viser alle palindromiske bilnummer i filen f.  
Til sist vil den skrive "Antall palindromiske passeringer i fil <f>: <antall> av <totalt antall passeringer>, som utgjør <prosent> prosent".

(slutt)
"""

text = """UR121
   XV32770 
EE1999%1 
RJ23 78 
EF10093""" 
"""
writer = open('passeringen.txt', 'w')
writer.write(text)
writer.close() 
"""
def get_bilnummer(filnavn):
    bilnumrene = []
    reader = open(filnavn)
    for bilnummer in reader:
        bilnummer = bilnummer.strip()
        bilnummer = bilnummer.replace(' ','')

        if bilnummer != '':
            bilnumrene.append(bilnummer)
    
    reader.close()
    return bilnumrene

def erRegnr(x):
    x = x.replace(' ','')
    if x[:2].isalpha() and x[:2].isupper():         #isalpha() - checks whether a string is alphabet
        if len(x) >=7:
            if x[2:].isdigit(): #isdigit() - checks whether a string is a number
                return True
    return False

def erRegnr_liste(liste):
    for bilnummer in liste:
        print(erRegnr(bilnummer))

def visUgyldige(f):
    liste = get_bilnummer(f)
    for bilnummer in liste:
        if not erRegnr(bilnummer):
            print(bilnummer + ' er ikke et gyldig bilnummer!')

def finnpass(f,n):
    if n <= 0:
        return 'ingen'
    
    på_rad_teller = 1
    bilnumrene = get_bilnummer(f)
    if n == 1:
        for bilnummer in bilnumrene:
            if erRegnr(bilnummer):
                return bilnummer
        return 'ingen'

    for i in range(len(bilnumrene)-1):
        if erRegnr(bilnumrene[i]):
       
            if bilnumrene[i] == bilnumrene[i+1]:
                på_rad_teller += 1
            else:
                på_rad_teller = 1       
        else:
            på_rad_teller = 1

        if på_rad_teller == n:
            return bilnumrene[i+1]

    return 'ingen'

def testfinn(f):
    for x in range(6):
        bilnummer = finnpass(f, x)
        print(bilnummer + ' har ' + str(x) + ' på rad.')

def isreverse(x):
    if erRegnr(x):
        if x[2:] == ''.join(reversed(x[2:])): #in order to use reversed(), do not forget ''.join
            return True
    return False

def erPalindromisk(x):
    return isreverse(x)

def visPalindromer(f):
    palindromer = []
    bilnumrene = get_bilnummer(f)
    for bilnummer in bilnumrene:
        if erPalindromisk(bilnummer):
            palindromer.append(bilnummer)

    print('Palindromer: ' + str(palindromer))
    print('Antall palindromiske passeringer i fil' + f + ': ' + str(len(palindromer)))
    print(str(len(palindromer))  + ' av ' + str(len(bilnumrene)) + ' som utgjør ' + str((len(palindromer)/len(bilnumrene))*100) + ' prosent ')


bilnumrene = get_bilnummer('passeringen.txt')
erRegnr_liste(bilnumrene)


(testfinn('passeringen.txt'))

visPalindromer('passeringen.txt')