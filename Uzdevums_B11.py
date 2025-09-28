# B11. Dots naturālu skaitļu intervāls [m,n]. Izdrukāt visus tos pirmskaitļu pārīšus, kuru starpība ir 2 (izmantojot  funkciju, kas pazīst pirmskaitļus).

from sympy import primerange

darbiba = True
while darbiba:

    while True:
        m = input("Ievadiet sākuma intervālu! : ")
        n = input("Ievadiet beigu intervālu! : ")
        try:
            m = int(m)
            n = int(n)
            if m>n:
                print("Skaitļu kopa ir ievadīta nepareizi!")
            elif n<0:
                print("Pirmskaitļi ir tikai pozitīvi skaitļi, ievadiet beigu intervālu, kā pozitīvu skaitli!")
            else:
                break
        except ValueError:
            print("Skaitļu kopa ir ievadīta nepareizi!")

    saraksts = list(primerange(m, n+1))
    parisi = []
    a = len(saraksts)

    for i in range(a-1):
        if ((int(saraksts[i]) - (int(saraksts[i+1])) == -2)):
            parisi.append((saraksts[i], saraksts[i+1]))
    
    if len(parisi) > 0:
        print("Pirmskaitļu pāri, kuru starpība ir 2 : ", parisi)
    else:
        print("Nav pirmskaitļu pārīšu, kuru starpība ir 2")

    stavoklis = str(input("Ja vēlaties turpināt darbību rakstiet 1, pretējā gadījumā jebko citu! :"))  # prasa vai turpinat programmu
    if stavoklis == "1":
        darbiba = True
    else:
        darbiba = False
        print("Darbība beigusies!")    

    