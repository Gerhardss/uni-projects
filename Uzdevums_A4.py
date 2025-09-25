# A4. Doti n veseli skaitļi. Noskaidrot, kāds ir mazākais skaitlis un cik ir skaitļu ar šādu vērtību.

import random

darbiba = True
while darbiba:    # atkarto darbibu ja uzraksta 1
    sk_saraksts = []
    
    while True:
        a = input("Ievadiet cik daudz skaitļi būs virknē: ")
        try:       # parbauda vai ir derigas vertibas
            a = int(a)
            if a<=0:
                print("Ievadiet veselu pozitīvu skaitli!")
            else:
                break      # deriga vertiba
        except ValueError:
            print("Ievadiet veselu pozitīvu skaitli!")
            
    for i in range(a): # genere skaitlu sarakstu
        sk_saraksts.append(random.randint(-10, 10))

    b = min(sk_saraksts)
    atkartojas = sk_saraksts.count(b)
    print("Mazākais skaitlis virknē ir: " + str(b))
    print("Skaitlis atkartojās " + str(atkartojas) + " reizes!")

    stavoklis = str(input("Ja vēlaties turpināt darbību rakstiet 1, pretējā gadījumā jebkuru zīmi! :"))  # prasa vai turpinat programmu
    if stavoklis == "1":
        darbiba = True
    else:
        darbiba = False
        print("Darbība beigusies!")