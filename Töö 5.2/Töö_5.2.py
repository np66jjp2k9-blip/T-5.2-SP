# coding: utf-8

from MyModule import * # Impordin oma tehtud mooduli

while True: 
    print("\n*** Kasutajate süsteem ***") # Kuvan menüü pealkirja
    print("1 - Registreerimine")
    print("2 - Sisselogimine")
    print("3 - Nime või parooli muutmine")
    print("4 - Unustatud parooli taastamine")
    print("5 - Lõpeta")

    try:  # Alustan veakäsitlust
        valik = int(input("Vali tegevus (1-5) => "))  # Küsin valikut ja teisendan selle täisarvuks
    except ValueError:  # Püüan kinni teisendusvea
        print("Sisesta täisarv 1-5!") # Veateade
        continue # Tagasi tsükli algusesse

    if valik == 1:
        registreerimine() # Käivitan registreerimise
    elif valik == 2: 
        sisselogimine() # Käivitan sisselogimise
    elif valik == 3:
        muutmine() # Käivitan andmete muutmise
    elif valik == 4:
        taastamine() # Käivitan parooli taastuse
    elif valik == 5:
        print("Head aega!") # Näegmist

        break # Lõpetan põhimenüü tsükli

    else: 
        print("Vale valik!")