## Predykcja anulowania rezerwacji hotelowej i wybór progu decyzyjnego według kosztu biznesowego
- Obrona pracy podyplomowej - kierunek Data Science
## Autor
- Joanna Janik


## 1. Opis projektu

Celem projektu jest opracowanie modelu uczenia maszynowego służącego do **przewidywania prawdopodobieństwa anulowania rezerwacji hotelowej.**

Projekt koncentruje się nie tylko na skuteczności predykcji, ale również na biznesowych konsekwencjach błędnych decyzji modelu. Istotnym elementem będzie dobór progu decyzyjnego uwzględniającego koszty związane z błędną klasyfikacją rezerwacji.

Wyniki analizy mogą pomóc hotelom w lepszym zarządzaniu ryzykiem anulacji, planowaniu dostępności pokoi oraz podejmowaniu decyzji dotyczących obsługi rezerwacji.

## 2. Cel analizy

Główne cele projektu:

- identyfikacja czynników związanych z anulowaniem rezerwacji hotelowych,
- przygotowanie danych do budowy modeli predykcyjnych,
- opracowanie modelu przewidującego anulowanie rezerwacji,
- ocena jakości predykcji z wykorzystaniem odpowiednich metryk,
- porównanie różnych progów decyzyjnych,
- wybór progu minimalizującego przyjęty koszt biznesowy błędnych decyzji.

Zmienną docelową jest `is_canceled`, gdzie:
- `0` – rezerwacja nie została anulowana,
- `1` – rezerwacja została anulowana.

## 3. Zbiór danych

W projekcie wykorzystano zbiór **Hotel Booking Demand**, udostępniony w serwisie Kaggle.

Źródło danych: [Hotel Booking Demand – Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)

Zbiór zawiera informacje o rezerwacjach dwóch rodzajów hoteli:
- City Hotel,
- Resort Hotel.

Dane obejmują rezerwacje przypadające na okres od lipca 2015 r. do sierpnia 2017 r.

W analizowanej wersji zbioru znajduje się 119 390 obserwacji i 32 kolumny. Dane zawierają między innymi informacje o terminie dokonania rezerwacji, długości pobytu, liczbie gości, rodzaju depozytu, kanale dystrybucji oraz specjalnych życzeniach klientów.

## 4. Zakres realizowanych prac

Projekt obejmuje następujące etapy:

1. **Eksploracyjna analiza danych (EDA)** – analiza struktury zbioru, braków danych, duplikatów i nieprawidłowych wartości,  rozkładów, zależności i czynników związanych z anulowaniem rezerwacji.
- TUTAJ obecnie znajduję się etap pracy
Aktualny etap obejmuje audyt jakości danych i eksploracyjną analizę danych. Kolejnym etapem jest czyszczenie i przygotowanie zbioru do modelowania.

2. **Czyszczenie i przygotowanie danych** – obsługa braków, duplikatów i wartości wymagających korekty oraz przygotowanie cech do modelowania.
3. **Budowa modeli predykcyjnych** –
4. **Ocena jakości modeli** – 
5. **Analiza progu decyzyjnego** – 
6. **Interpretacja wyników** –
   
Szczególną uwagę należy poświęć unikaniu wycieku informacji (*data leakage*), tak aby model wykorzystywał wyłącznie dane dostępne w momencie dokonywania rezerwacji.

## 5. Narzędzia i technologie

W projekcie wykorzystywane są:

- Jupyter Notebook,
- Python,
- Pandas i NumPy,
- Matplotlib i Seaborn,
- Scikit-learn


## 6. Źródła

Antonio, N., de Almeida, A., Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49.

[https://doi.org/10.1016/j.dib.2018.11.126](https://doi.org/10.1016/j.dib.2018.11.126)

Zbiór danych został udostępniony na Kaggle i opiera się na danych opisanych w powyższej publikacji.

## 7. Status projektu

**Projekt w trakcie realizacji.**

