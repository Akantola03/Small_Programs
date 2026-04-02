
tehtavat = []

tiedostonimi = "ToDoList.txt"

def lataa_tehtavat():
    try:
        with open(tiedostonimi, "r", encoding="utf-8") as tiedosto:
            return [rivi.strip() for rivi in tiedosto.readlines()]
    except FileNotFoundError:
        return []


def tallenna_tehtavat(tehtavat):
    with open(tiedostonimi, "w", encoding="utf-8") as tiedosto:
        for tehtava in tehtavat:
            tiedosto.write(tehtava + "\n")


tehtavat = lataa_tehtavat()


while True:
    print("\n---TEHTÄVÄT---")
    print("1. näytä tehtävät\n2. lisää tehtävä\n3. poista tehtävä\n4. Lopeta")

    valinta = input("Valitse toiminto (1-4): ")

    if valinta == "1":
        if not tehtavat:
            print("Ei tehtäviä.")
        else:
            for i, tehtava in enumerate(tehtavat, start=1):
                print(f"{i}. {tehtava}")

    elif valinta == "2":
        uusitehtava = input("Anna uusi tehävä: ")
        tehtavat.append(uusitehtava)
        tallenna_tehtavat(tehtava)
        print("Tehtävä lisätty.")


    elif valinta == "3":
        if not tehtavat:
            print("Ei tehtäviä poistettavaksi.")
        else:
            for i, tehtava in enumerate(tehtavat, start=1):
                print(f"{i}. {tehtava}")
            try:
                poistettava = int(input("Anna poistettavan tehtävän numero: "))
                if 1 <= poistettava <= len(tehtavat):
                    tehtavat.pop(poistettava - 1)
                    tallenna_tehtavat(tehtavat)
                    print("Tehtävä poistettu")
                else:
                    print("Virheellinen numero.")
            except ValueError:
                print("Anna tehtävää vastaava numero")


    elif valinta == "4":
        print("Suljetaan ohjelma.")
        tallenna_tehtavat(tehtavat)
        break

    else:
        print("Virheellinen valinta")