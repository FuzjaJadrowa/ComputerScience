# https://pypi.org/project/scipy/
from scipy.constants import convert_temperature

def main():
    print("=== PRZELICZNIK TEMPERATURY ===")
    print("Wpisz 'exit' lub 'quit', aby wyjsc z programu\n")

    while True:
        user_input = input("Podaj wartosc temperatury (np. 25 lub 98): ").strip().lower()

        if user_input in ('exit', 'quit'):
            print("Wychodzenie!")
            break

        # gdy uzytkownik wpisze liczbe z przecinkiem wtedy zmienia na
        # zrozumiala dla kodu kropke.
        try:
            temp_val = float(user_input.replace(',', '.'))
        except ValueError:
            print("Bład: Podaj poprawna liczbe!\n")
            continue

        unit = input("Podaj jednostkę temperatury (C, F, K): ").strip().upper()

        # przelicznik uzywajac wartosci z scipy
        if unit == 'C':
            f = convert_temperature(temp_val, 'C', 'F')
            k = convert_temperature(temp_val, 'C', 'K')
            print(f"Wynik: {temp_val}°C = {f:.2f}°F lub {k:.2f} K\n")
        elif unit == 'F':
            c = convert_temperature(temp_val, 'F', 'C')
            k = convert_temperature(temp_val, 'F', 'K')
            print(f"Wynik: {temp_val}°F = {c:.2f}°C lub {k:.2f} K\n")
        elif unit == 'K':
            c = convert_temperature(temp_val, 'K', 'C')
            f = convert_temperature(temp_val, 'K', 'F')
            print(f"Wynik: {temp_val} K = {c:.2f}°C lub {f:.2f}°F\n")
        else:
            print("Blad: Nieznana jednostka. Wpisz C, F lub K.\n")

if __name__ == '__main__':
    main()