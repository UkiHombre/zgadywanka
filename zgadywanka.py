import random


def zgadnij_liczbe():

    ai = random.randint(1, 10)
    proby = 0
    max_prob = 5
    while proby < max_prob:
        zostalo_prob = max_prob - proby
        print(f"Zotało Ci {zostalo_prob} prób")

        try:
            gracz = int(input("Podaj liczbę od 1 - 10: "))
        except ValueError:
            print("To nie jest liczba! Próba zmarnowana")
            proby += 1
            continue
        proby += 1

        if gracz == ai:
            print(f"Gratulację! Poprawna liczba to {ai}. Zajęło Ci to {proby} prób!")
            return
        elif gracz < ai:
            print("Za mało")
        else:
            print("Za dużo!")
    print(f"Przegrałeś! Poprawna liczba to {ai}")

print(zgadnij_liczbe())
