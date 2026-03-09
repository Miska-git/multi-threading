from threading import Thread

def find_largest_value(input_list, vysledok):
    max_value = max(input_list)
    vysledok["largest_value"] = max_value


def find_smallest_value(input_list, vysledok):
    min_value = min(input_list)
    vysledok["smallest_value"] = min_value


def main():
    input_list = []
    print("\nPostupne zadavaj cisla do zoznamu."
          "\nZADAVANIE UKONCIS tym, ze nezadas ziadne cislo a stlacis ENTER."
          "\nPOZOR - zoznam pracuje len s CISELNYMI hodnotami."
          "\n****************************************"
          "\n")

    while True:
        text = input("Zadaj cislo: ")
        if text == "":
            break
        else:
            try:
                input_list.append(float(text))
            except ValueError:
                print(f"{text} nie je cislo.")

    if not input_list:
        print("Zoznam je prazdny.")
        return
    vysledok = {"largest_value": None, "smallest_value": None}

    t1 = Thread(target=find_largest_value, args=(input_list, vysledok))
    t2 = Thread(target=find_smallest_value, args=(input_list, vysledok))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("\n------------- Vysledok:----------------")
    print("Najmensie cislo v zozname:", vysledok["smallest_value"])
    print("Najvacsie cislo v zozname:", vysledok["largest_value"])


main()