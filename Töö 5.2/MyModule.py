# coding: utf-8

import random # Impordin mooduli juhuslike märkide valimiseks

kasutajad = [] # Loon kasutaja nimede listi
paroolid = [] # Loon paroolide listi

def salasõna(): # Loon parooli genereerimise funktsiooni
    """Tagastab 12 märgi pikkuse juhusliku parooli."""
    juhus = random.SystemRandom() # Loon juhuarvude generaatori
    numbrid = "0123456789" # Määran kasutatavad numbrid
    väiketähed = "abcdefghijklmnopqrstuvwxyz" # Määran väiketähed
    suurtähed = väiketähed.upper() # Muudan tähed suureks
    erimärgid = "!_#%&*+-" # Määran erimärgid
    kõik_märgid = numbrid + väiketähed + suurtähed + erimärgid # Ühendan kõik määratud omavahel

    parooli_märgid = [] # Parooli märkide list
    parooli_märgid.append(juhus.choice(numbrid))  # Lisan juhusliku numbri
    parooli_märgid.append(juhus.choice(väiketähed))  # Lisan juhusliku väiketähe
    parooli_märgid.append(juhus.choice(suurtähed))  # Lisan juhusliku suurtähe
    parooli_märgid.append(juhus.choice(erimärgid))  # Lisan juhusliku erimärgi

    for i in range(8): # Kordan kaheksa korda
        parooli_märgid.append(juhus.choice(kõik_märgid)) # Lisan juhusliku märgi

    juhus.shuffle(parooli_märgid) # Segan märkide järjekorra
    return "".join(parooli_märgid) # Ühendan märgid ja tagastan parooli 

def parooli_kontroll(parool): # Loon parooli kontrollimise funktsiooni
    """tagastab listi paroolist puuduvatest märgitüüpidest"""
    puuduvad = [] # Püüduvate märgitüüpide list
    number = False # Numbrit pole veel leitud
    väiketäht = False # Väiketähte pole veel leitud 
    suurtäht = False # Suurttähte pole veel leitud 
    erimärk = False # Erimärke pole veel leitud'

    for märk in parool: # Läbin parooli märgid
        if märk.isdigit(): # Kontrollin kas märk on number
            number = True # Märgin leituks
        elif märk.islower(): # Kontrollin kas märk on väike täht
            väiketäht = True
        elif märk.isupper(): # Kontrollin kas märk on suurtäht.
            suurtäht = True
        elif not märk.isalnum() and not märk.isspace(): # Kontrollin erimärki, välistan tühimärgid
            erimärk = True

    if not number: # Kui number puudub
        puuduvad.append("number") # Lisan listi sõne number
    if not väiketäht: # Kui väike täht puudub
        puuduvad.append("väiketäht") # Lisan listi sõne väike täht
    if not suurtäht: 
        puuduvad.append("suurtäht")
    if not erimärk:
        puuduvad.append("erimärk")

    return puuduvad # Tagastan puuduvate märgitüüpide listi

def küsi_kasutajanimi(): # Loon kasutaja nime küsimise funktsiooni
    """Tagastab vaba kasutajanime või katkestamisel none """
    while True: # Kordan nime küsimist
        nimi = input("Sisesta uus kasutajanimi (0 - tagasi) => ").strip() # Küsin uut kasutajanime

        if nimi == "0": # Kontrollin katkestamise valikut
            return None # Tagastan katkestamisel none 
        elif nimi == "": # Kontrollin kas nimi on tühi 
            print("Kasutajanimi ei tohi olla tühi!") # Kuvan vea teate
        elif nimi in kasutajad: # Kontrollin nime olemasolu listis
            print("See kasutaja nimi on juba olemas!") # Ütlen, et nimi on kasutusel
        else: # Kui nimi on vaba
            return nimi # Tagastan kasutaja nime

def uus_parool(): # Loon parooli küsimise funktsiooni 
    """Tagastab nõuetele vastava parooli või katkestamisel None."""
    while True: # Kordan parooli küsimist
        parool = input("Sisesta uus parool (0 - tagasi) => ") # Küsin uut parooli
        
        if parool == "0": # Kontrollin katkestamise valikut
            return None # Tagastan katkestamisel None

        puuduvad = parooli_kontroll(parool) # Salvestan kontrolli tulemuse

        if not puuduvad: # Kontrollin, kas list on tühi
            return parool # Tagastan sobiva parooli 
        print("Paroolist on puudu:", ", ".join(puuduvad)) # Kuvan puuduvad märgitüübid

def registreerimine(): # Loon registreerimise funktsiooni
    """Lisab uue kasutaja nime ja parooli vastavatesse listidesse"""
    nimi = küsi_kasutajanimi() # Küsin vaba kasutaja nime

    if nimi is None: # Kontrollin, kas sisestamine katkestati
        return # Katkestan registreerimise

    while True: # Kordan parooli valimise menüüd
        print("A - Arvuti loob parooli") # Kuvan automaatse loomise valiku
        print("B - Loon parooli ise") # Käsitsi sisestuse valik
        print("0 - Tagasi") 

        valik = input("Tee valik => ").strip().upper() # Küsin valikut ja muudan tähed suureks

        if valik == "A": # Kontrollin valikut
            parool = salasõna() # Juhuslik parool
            print("Sinu parool:", parool) # Kuvan loodud parooli 
            break # Väljun valiku tsüklist

        elif valik == "B": 
            parool = uus_parool() # Küsin kasutajalt parooli

            if parool is None: # Kontrollib kas sisestamine katkestati
                return # Katkestan registreerimise
            break

        elif valik == "0": 
            return # Katkestan registreerimise

        else: # Vale valiku korral
            print("Vale valik!")

    kasutajad.append(nimi) # lisan kasutajate nime listi
    paroolid.append(parool) # Lisan parooli listi
    print("Kasutaja on registreeritud!")

def kontrolli_kasutajat(nimi, parool): # Loon kasutaja kontrollimise funktsiooni
    """Tagastab õigete andmete korral kasutaja indeksti, muidu -1"""
    if nimi in kasutajad: # Kontrollin nime olemasolu listis
        indeks = kasutajad.index(nimi) # Leian kasutajanime indeksi

        if paroolid[indeks] == parool: # Võrdlen sisestatud ja salvestatud parooli 
            return indeks # Tagastan kasutaja indeksi
    return -1 # Valede andmete puhul tagastan -1

def sisselogimine():  # Loon sisselogimise funktsiooni
    """Kontrollib kasutaja andmeid ja kuvab sisselogimise tulemuse."""
    nimi = input("Sisesta kasutajanimi => ").strip()  # Küsin kasutajanime
    parool = input("Sisesta parool => ")  # Küsin parooli
    indeks = kontrolli_kasutajat(nimi, parool)  # Salvestan kasutaja indeksi või -1

    if indeks != -1:  # Kontrollin, kas andmed sobivad
        print("Sisselogimine õnnestus!") 
    else:  # Valede andmete korral
        print("Vale kasutajanimi või parool")  

def muutmine(): # Loon andmete muutmise funktsiooni
    """Lubab pärast andmete kontrollimist muuta nime või parooli"""
    nimi = input("Sisesta praegune kasutajanimi => ").strip() # Küsin praegust kasutajanime 
    parool = input("Sisesta praegune parool => ") # Küsin parooli
    indeks = kontrolli_kasutajat(nimi, parool) # Salvestan kasutaja indeksi või -1

    if indeks == -1: # Kontrollin kas andmed on valed
        print("Vale kasutaja nimi või parool")
        return # Lõpetan funktsiooni 

    while True: # Kordan muutmise menüüd
        print("1 - Muuda kasutajanime")
        print("2 - Muuda parool")
        print("0 - Tagasi") 

        valik = input("Tee valik => ").strip() # Küsin kasutaja valikut

        if valik == "1": # Kontrolli nime muutmise valikut
            uus_nimi = küsi_kasutajanimi() # Küsin uut kasutaja nime

            if uus_nimi is not None: # Kontrollin kas sai uue nime
                kasutajad[indeks] = uus_nimi # Asendan vana nime uuega
                print("Kasutajanimi muudetud!")

            return # Lõpetan funktsiooni

        elif valik == "2": # Kontrollin valikut
            parool = uus_parool() # küsin uut parooli

            if parool is not None: # Kontrollin kas sai uue parooli
                paroolid[indeks] = parool # Asendan
                print("Parool on muudetud!") # kinnitan parooli muutmise

            return

        elif valik == "0":
            return # Tagasimineku nupp

        else:
            print("Vale valik!") # veateade

def taastamine(): # Loon parooli taastamise funktsiooni
    """Genereerib uue parooli ja võimaldab seda muuta."""
    nimi = input("Sisesta kasutajanimi => ").strip() # Küsin kasutajanime

    if nimi in kasutajad: # Kontrollin nime olemasolu listis
        indeks = kasutajad.index(nimi) # Leian nime indeksi
        paroolid[indeks] = salasõna() # Genereerin ja salvestan uue parooli
        print("Sinu uus parool:", paroolid[indeks]) # Näitan uut parooli

        while True: # Kordan valikute menüüd
            print("\nKas soovid ise uue parooli sisestada?") # Küsimus
            print("1 - Jah")
            print("2 - Ei")

            valik = input("Tee valik => ").strip() # Küsin valikut

            if valik == "1": # Kontrollin valikut
                parool = uus_parool() # Küsin uut parooli

                if parool is not None: # Kontrollin, kas sain uue parooli
                    paroolid[indeks] = parool # Salvestan parooli
                    print("Parool muudetud.")

                return

            elif valik == "2": # Kontrollin valikut
                return

            else:
                print("Vale valik!") # Veateade

    else: # Kui nime listis pole
        print("Sellist kasutajat ei ole!")
