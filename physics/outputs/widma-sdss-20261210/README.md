# Widma i populacje galaktyk SDSS

Analiza eksploracyjna obejmuje 143 414 galaktyk gwiazdotwórczych i podpróbę 160 archiwalnych widm. Arkusz zawiera agregaty i formuły. Pliki CSV i kod odtwarzają również wyniki regresji. Wszystkie wartości dotyczą wybranej próby, ograniczonej pokryciem nieba, jasnością, jakością i klasyfikacją widm.

## Przeliczenie

Testowane w Pythonie 3.14. Polecenia wykonaj w rozpakowanym katalogu.

```sh
python -m pip install -r requirements.txt
python doublet.py
python statistics_sky.py
python mapa.py
```

W pakiecie są galaktyki.csv.gz i 160 oryginalnych plików FITS w spectra/. Powyższe polecenia wykorzystują je lokalnie. Aby zacząć od pierwotnego katalogu SDSS DR8, uruchom najpierw `python sample.py`. Skrypt pobiera dwa publiczne pliki FITS astroML i weryfikuje ich identyfikatory Git. Pełne adresy i sumy SHA-256 zawiera zrodla.json. Metadane, zmiany jednostek, kryteria i lista importowanych kolumn są jawne w skryptach. Pomiary w pikselach pochodzą z archiwum SDSS DR17 Legacy, redukcja 26. Adres i SHA-256 każdego widma znajdują się w dublety.csv. Wiersze należy łączyć przez pełne tekstowe objID albo trójkę płyta–MJD–włókno.

## Co mierzą liczby

* **Skład gazu.** Y = 12 + log₁₀(O/H) = 8,533 − 0,214 × O3N2. O3N2 to log₁₀ z ilorazu ([O III] 5007/Hβ)/([N II] 6584/Hα). Pomiar dotyczy gazu w aperturze światłowodu. Kryteria obejmują BPT=1, S/N ≥ 3 w każdej linii, zakres kalibracji O3N2 i jakość fotometrii. Z 661 598 rekordów pozostało 143 671 obiektów na etapie wcześniejszego pilota, a po dodatkowych filtrach D4000 i masy 143 414. Lista kolejnych liczebności jest w zrodla.json. [Kalibracja Marino i in.](https://doi.org/10.1051/0004-6361/201321956)
* **Populacja gwiazd.** D4000 jest katalogowym szerokim indeksem przerwy widmowej 4000 Å. Zależy m.in. od wieku populacji, metaliczności i pyłu. Użyto wartości 0,5–3 i dodatniego błędu do 0,2. Logarytm masy gwiazdowej ma jednostkę log₁₀(M*/M☉), zakres dopuszczony 6–13. Średnie opisują oddzielne grupy galaktyk obserwowane w różnych epokach. Liczebności nie są pomiarami gęstości w jednostce objętości. [Wskaźnik D4000](https://academic.oup.com/mnras/article/515/1/146/6615478)
* **Porównanie podobnych populacji.** Podział na klasy o szerokości 0,25 dex w log masy i 0,1 w D4000, z dolnymi granicami w całkowitych wielokrotnościach tych kroków. Wspólna klasa musi zawierać co najmniej 30 galaktyk w każdym z czterech przedziałów z. Wagi są proporcjonalne do łącznych liczebności w 13 wspólnych klasach. Osobno podano surowe średnie w pełnej próbie, surowe średnie w podpróbie wspólnej i średnie ważone. Przedział dla różnicy daleka minus bliska wykorzystuje przestrzenny jackknife, za każdym razem pomijając jedną z 103 zajętych komórek, przy ustalonych klasach i wagach. Szerokość klas pozostawia różnice wewnątrz nich. Znaczenie mają również apertura, jonizacja, selekcja silnych linii i kalibracja.
* **Mapa i kierunek.** Jest 288 równopowierzchniowych pól wyznaczonych przez 24 pasma RA i 12 pasm sin(Dec). Tabela zawiera puste komórki z zerową liczebnością, na rysunku pokazywane są średnie dla N ≥ 30. Każda warstwa ma odrębną regresję Y względem z, z², log masy i jej kwadratu, log promienia kątowego r50, jasności r, ekstynkcji r i D4000. Wektor osi dipola uzyskano przez dodanie trzech składowych jednostkowego kierunku do regresji w bliższych warstwach na płytach z fold 0–1. Wektor jednostkowy został zamrożony, następnie estymowano jeden podpisany współczynnik na dalszych galaktykach z płyt fold 2–3. Kierunek maksymalnej wartości w układzie równikowym to RA 171,0°, Dec −14,6° dla próby wyznaczającej oś. Porównanie korzysta z różnych płyt tej samej ankiety z częściowo wspólnym obszarem nieba. Błędy CR1 grupują galaktyki według położenia. Kontrola grupuje je według płyty. Przedziały t są nominalne, zależne od sposobu grupowania.
* **Rozstaw linii.** Losowanie z ziarnem 411 spośród galaktyk z katalogowym S/N ≥ 20 dla [O III] 5007. Najwyżej jedna galaktyka z danej płyty na warstwę, 40 na warstwę. Do pikseli dopasowano dwie niezależne gaussowskie linie i lokalne liniowe tła na próżniowej skali długości fali. S/N obu dopasowań ≥ 5, zredukowane χ² < 4, bez rozwiązań na granicy. Przyjęto laboratoryjne 4960,295 i 5008,239 Å. Dla q = (λ₂−λ₁)/(λ₂+λ₁) raportujemy milion × (q/q₀−1). Wspólny mnożnik 1+z skraca się. Wartość ppm odnosi się do względnej zmiany wskaźnika q. Niepewność formalna każdego q propaguje błędy środków obu niezależnie dopasowanych linii. Średnie są nieważone, z przedziałami grupowanymi według płyty. Uwzględniono próg S/N ≥ 10, pominięcie okolic wybranych linii nieba i alternatywny środek wyznaczony pierwszym momentem strumienia. Model instrumentu i błąd absolutnej skali długości fali wymagają niezależnej kalibracji. [Metoda dubletu](https://doi.org/10.1086/379971) · [Pomiary DESI](https://arxiv.org/abs/2404.03123)

## Dane i jednostki

| Plik | Zawartość |
|---|---|
| galaktyki.csv.gz | Po jednym wierszu na galaktykę, współrzędne w stopniach, z, masa, D4000, cztery strumienie w katalogowej skali SDSS 10⁻¹⁷ erg s⁻¹ cm⁻², parametry obserwacji, Y, identyfikatory i przypisania do grup. Wczytuj oid jako tekst w arkuszu. |
| wspolne-populacje.csv | Liczebności i sumy dla 52 par klasa–warstwa, odtwarzające ważone średnie. Dolna granica log masy to mass_bin/4, D4000 to d_bin/10. |
| dublety.csv | Wszystkie 160 wybranych widm, pełne adresy, identyfikatory, wyniki dopasowań, błędy i przyczyny odrzucenia. Środki i błędy w Å. |
| komorki.csv | Wszystkie 1152 pary pole–warstwa. Liczby obiektów, liczby płyt, sumy Y, D4000, mas logarytmicznych i reszt modelu. |
| wyniki.json | Estymaty, przedziały 95%, test osi oraz kontrole. W testach pomocniczych wartości p są nominalne, bez korekty na wiele porównań. |

Źródłem obserwacji jest Sloan Digital Sky Survey. [Zapytanie i zawartość katalogu astroML](https://www.astroml.org/_modules/astroML/datasets/sdss_specgals.html) · [Opis MPA–JHU](https://www.sdss4.org/dr17/spectro/galaxy_mpajhu) · [Zasady udostępniania danych SDSS](https://www.sdss4.org/collaboration/image-use-policy/)
