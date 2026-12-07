import pandas as pd
import numpy as np

# ==========================================
# ZADANIE 1
# ==========================================
try:
    df_demografia = pd.read_csv(
        "demografia.csv",
        decimal=".",
        na_values=["NA", "n/a", "NaN", ""]
    )
    print("Zad. 1 - Demografia:")
    print(df_demografia)
except FileNotFoundError:
    print("Zad. 1 - Brak pliku demografia.csv w katalogu roboczym.")
    df_demografia = pd.DataFrame({
        "KRAJ": ["Polska", "Niemcy", "Czechy", "Francja"],
        "2020": [100, 200, 50, 150],
        "2021": [120, 210, 60, 170],
        "2022": [180, 250, 90, 220]
    })

# ==========================================
# ZADANIE 2
# ==========================================
if "2022" in df_demografia.columns and "KRAJ" in df_demografia.columns:
    idx_2022 = df_demografia["2022"].idxmax(skipna=True)
    kraj_2022 = df_demografia.loc[idx_2022, "KRAJ"]
    print(f"\nZad. 2 - Największy przyrost w 2022: {kraj_2022}")

# ==========================================
# ZADANIE 3
# ==========================================
kolumny_lata = df_demografia.drop(columns=["KRAJ"], errors="ignore")
if not kolumny_lata.empty and "KRAJ" in df_demografia.columns:
    max_wartosci = kolumny_lata.max(skipna=True)
    rok_max = max_wartosci.idxmax(skipna=True)
    wiersz_max = kolumny_lata[rok_max].idxmax(skipna=True)
    kraj_max = df_demografia.loc[wiersz_max, "KRAJ"]
    print(f"Zad. 3 - Największy przyrost: {max_wartosci[rok_max]} w roku {rok_max}, kraj: {kraj_max}")

# ==========================================
# ZADANIE 4
# ==========================================
pracownicy = pd.DataFrame({
    "id_pracownika": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
})

print("\nZad. 4a - Pensja > 5000:")
print(pracownicy[pracownicy["Pensja"] > 5000])

print("\nZad. 4b - Sortowanie po wieku:")
print(pracownicy.sort_values(by="Wiek"))

print("\nZad. 4c - Średnia pensja wg stanowiska:")
print(pracownicy.groupby("Stanowisko")["Pensja"].mean())

awansowani = pd.DataFrame({
    "id_pracownika": [2, 4],
    "Nowe_stanowisko": ["Senior Programista", "Tech Lead"],
    "Nowa_pensja": [7500, 8500]
})
pracownicy_po_zmianach = pd.merge(pracownicy, awansowani, on="id_pracownika", how="left")
print("\nZad. 4d - Po połączeniu (id_pracownika):")
print(pracownicy_po_zmianach)

pracownicy_po_zmianach.to_csv("pracownicy.csv", index=False)
wczytani_pracownicy = pd.read_csv("pracownicy.csv")
print("\nZad. 4f - Wczytano pracownicy.csv:")
print(wczytani_pracownicy.head())

# ==========================================
# ZADANIE 5
# ==========================================
studenci = pd.DataFrame({
    "nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25]
})

print("\nZad. 5a - Ocena > 4:")
print(studenci[studenci["Ocena"] > 4])

print("\nZad. 5b - Sortowanie po wieku:")
print(studenci.sort_values(by="Wiek"))

print("\nZad. 5c - Średni wiek wg oceny:")
print(studenci.groupby("Ocena")["Wiek"].mean())

poprawa = pd.DataFrame({
    "nr_albumu": [2, 5],
    "Ocena_poprawa": [4.0, 3.5]
})
# Wspólny klucz: nr_albumu
studenci_poprawa = pd.merge(studenci, poprawa, on="nr_albumu", how="left")
print("\nZad. 5d - Połączenie po nr_albumu:")
print(studenci_poprawa)

studenci_poprawa.to_csv("studenci.csv", index=False)
wczytani_studenci = pd.read_csv("studenci.csv")
print("\nZad. 5f - Wczytano studenci.csv:")
print(wczytani_studenci.head())

nowy_student = pd.DataFrame({
    "nr_albumu": [6],
    "Imię": ["Piotr"],
    "Nazwisko": ["Nowicki"],
    "Ocena": [5.0],
    "Wiek": [22]
})
studenci = pd.concat([studenci, nowy_student], ignore_index=True)
print("\nZad. 5g - Po dodaniu studenta:")
print(studenci)

print("\nZad. 5h - Unikalne oceny:")
print(studenci["Ocena"].unique())

liczba_piatek = (studenci["Ocena"] == 5.0).sum()
print(f"\nZad. 5i - Liczba ocen 5.0: {liczba_piatek}")