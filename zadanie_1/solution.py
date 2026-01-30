def show_menu():
    print("\n---MENU---")
    print("1. Oblicz średnią arytmetyczną")
    print("2. Podnieś do potęgi")
    print("3. Porównaj liczby")
    print("4. Zakończ program")

def main():
    while True:
        show_menu()

        option = input("Wybierz opcję 1-4: ")

# Zakończenie programu
        if option == "4":
            print("Do widzenia!")
            break

# Liczba musi być od 1 do 3
        if option not in ["1", "2", "3"]:
            print("Błąd! Wybierz liczby od 1 do 3")
            continue

# Użytkownik musi podać liczbę
        try:
            a = float(input("Podaj pierwszą liczbę: "))
            b = float(input("Podaj drugą liczbę: "))
        except ValueError:
            print("Błąd! Proszę wpisać liczby!")
            continue

# Wybór opcji
        if option == "1":
            result = (a + b) / 2
            print(f"Średnia arytmetyczna to: {result}")

        elif option == "2":
            result = a ** b
            print(f"Liczba {a} do potęgi {b} to: {result}")

        elif option == "3":
            if a > b:
                print(f"{a} jest większe")
            elif b > a:
                print(f"{b} jest większe")
            else:
                print(f"Obie liczby są równe")

# Powrót do menu
            input("\nNaciśnij ENTER aby wrócić do menu")

# Uruchomienie programu
main()