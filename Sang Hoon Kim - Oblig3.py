# ---------------------- deloppgave 1
def erTall (a, b, c):
    """ returnerer True kun hvis alle parametrene er int eller float """
    return (isinstance(a, (int, float))) and (isinstance(b, (int, float))) and (isinstance(c, (int, float)))

print ("test av erTall:")
print(erTall(2, 4.0, 5.0)) #True
print(erTall('Yay', 4.0, 5.0)) #False
print(erTall(1, 4, 10)) #True
print ("Slutt test")

def innafor (x, fra, til):
    """ returner True kun hvis x er mellom fra og til på tallinjen."""
    return erTall(x, fra, til) and (fra <= x <= til or til <= x <= fra) #learned something new: short circuit. Checks from left to right. 

print ("test av innafor:")
print (innafor(50,40,80))         # skal gi True i dette eksempelet
print (innafor(50,70,30))         # skal gi True i dette eksempelet
print (innafor(50,50,50))           # skal gi True uansett verdi av x
print (innafor(50,50-0.1,50-0.2))   # skal gi False uansett verdi av x
print (innafor(50,2*50,0.5*50))     # skal gi True uansett verdi av x
print (innafor("50",2*50,0.5*50))   # skal gi False uansett verdi av x
print ("Slutt test")

#------------------------- slutt deloppgave 1

# ---------------------- deloppgave 2
def countdown(n): # original fra boka
    """ skriver ut heltallene fra n til 0"""
    if n == 0:
        print(n,'\nNedtelling er ferdig!')
    else:
        print(n)
        countdown(n-1)
print ("test countdown(6):")
countdown(6)

#-------------

def countdownOdde(n):
    """skriver ut oddetallene fra n ned til 1"""
    if not isinstance(n, (int, float)) or n <= 0 or n%1 != 0:
        print('n må være et positivt heltall!')
    elif n == 1:
        print('1\nNedtelling er ferdig!')  
        
    elif n%2 == 0:
        countdownOdde(n-1)
    else:
        print(int(n))
        countdownOdde(n-2)
    
print("test countdownOdde:")
countdownOdde(-1.1) #n må være et positivt heltall!
countdownOdde(-1) #n må være et positivt heltall!
countdownOdde(0) #n må være et positivt heltall!
countdownOdde(1) #1 Nedtelling er ferdig
countdownOdde(2) #1 Nedtelling er ferdig
countdownOdde(3) #3 1 Nedtelling er ferdig
countdownOdde(4) #3 1 Nedtelling er ferdig
countdownOdde(5) #5 3 1 Nedtelling er ferdig
countdownOdde(5.0) #5 3 1 Nedtelling er ferdig
countdownOdde(5.4) #n må være et positivt heltall!
countdownOdde('hei') #n må være et positivt heltall!

#-------------

def countdownPar(n):
    """skriver ut partallene fra n ned til 0"""
    if not isinstance(n, (int, float)) or n < 0 or n%1 != 0:
        print('n må være et ikke-negativt heltall!')
    elif n == 0:
        print('0\nNedtelling er ferdig!')  
        
    elif n%2 != 0:
        countdownPar(n-1)
    else:
        print(int(n))
        countdownPar(n-2)

print ("test countdownPar(6):")
countdownPar(6) # 6 4 2 0 nedtelling er ferdig!
countdownPar(5) # 4 2 0 nedtelling er ferdig!
countdownPar(3) # 2 0 nedtelling er ferdig!
countdownPar(2) # 2 0 nedtelling er ferdig!
countdownPar(1) # 0 nedtelling er ferdig!
countdownPar(-10) #n må være et ikke-negativt heltall!
countdownPar(1.1) #n må være et ikke-negativt heltall!
countdownPar(4.0) # 4 2 0 nedtelling er ferdig!
countdownPar('hei') #n må være et ikke-negativt heltall!

#-------------------

def countdown2(n, parFlagg): 
    """ skriver ut heltallene fra n til 0. 
        hvis parFlagg er True skrives kun partallene, ellers kun oddetallene"""
    if not isinstance(n, (int, float)) or n < 0 or n%1 != 0:
        print('n må være et ikke-negativt heltall!')

    elif parFlagg:
        if n == 0:
            print(n,'Nedtelling er ferdig!')  #Claude tells me to always have the base case on the top
        elif n%2 !=0:
            countdown2(n-1, True) #stepdown
        else:
            print(int(n))
            countdown2(n-2, True)
    
    else:
        if n == 0:
            print(n,'Nedtelling er ferdig!')
        elif n == 1:
            print(int(n), 'Nedtelling er ferdig!') 
        elif n%2 !=0:
            print(int(n))
            countdown2(n-2, False)
        else:
            countdown2(n-1, False)
    
print ("test countdown2")


countdown2(10, True) # 10 8 6 4 2 0 
countdown2(0, False) # nedtelling er ferdig
countdown2(0, True) # nedtelling er ferdig
countdown2(10, False) # 9 7 5 3 1
countdown2(1, False) # 1 
countdown2(2, True) # 2 0 
countdown2(-2, True) # n må være et ikke-negativt heltall!

#------------deloppgave 2 slutt

#------------deloppgave 3

def boksInnenfor (a,b,c,x,y,z):
    """ a,b,c er dimensjon på boks (usortert) x,y,z er maksmålet (x >= y >= z) 
        svarer True hvis boks får plass innenfor maksmålet """

    if not (isinstance(a, (int, float))) or not (isinstance(b, (int, float))) or not (isinstance(c, (int, float))) or not (isinstance(x, (int, float))) or not (isinstance(y, (int, float))) or not (isinstance(z, (int, float))):
        print('Verdiene må være tall!') #checked
        return False
    elif a < 0 or b < 0 or c < 0:
        print('Verdiene kan ikke være negative') #checked
        return False
    elif x <= 0 or y <= 0 or z <= 0:
        print('Maksmålene må være positive.') #checked
        return False
    elif not (x >= y >= z):
        print('Maksmålene må oppgis i rekkefølge: x >= y >= z!')
        return False
    else:
        størst = max(a,b,c) #new learning: variables can also be stored within local conditional branches within a given function
        minst = min(a,b,c) #this avoids the function storing strings in variables, for instance
        midterst = a + b + c - størst - minst
        return størst <= x and midterst <= y and minst <= z

print('Test boksInnenfor')

print(boksInnenfor(30,30,30,60,20,30)) #Maksmålene må oppgis i rekkefølge! false
print(boksInnenfor(-10,30,30,60,40,30)) #Verdiene kan ikke være negative false
print(boksInnenfor(20,30,30,-30,40,30)) #Maksmålene må være positive. false
print(boksInnenfor('20',30,30,70,40,30)) #Verdiene må være tall. false
print(boksInnenfor(0,30,30,60,40,30)) #True
print(boksInnenfor(1000,30,30,60,40,30)) #false

#--------------deloppgave 3 slutt