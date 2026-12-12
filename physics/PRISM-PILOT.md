# PRISM · profil kontroli raportu

12 grudnia 2026. Wynik dotyczy poleceń `python workflow/run.py check` i
`python graphs/check_lab_plan.py`. Test nie ocenia obliczeń R01 ani danych
fizycznych R02. Nie zmieniono hipotez, repozytoriów dostawców ani gitlinków.

## Decyzja

Profil `lab get PRISM --profile records` inicjuje PRISM oraz jeden submoduł
pod ścieżką wymaganą przez generator. Uruchomienie profilu nie usuwa
istniejących kopii. Domyślne `lab get PRISM` zachowuje zakres 23 projektów.

```powershell
lab get PRISM --profile records --dry-run
lab get PRISM --profile records
# Z katalogu głównego clickbytes/clickbytes
python physics/PRISM/workflow/run.py check
python physics/PRISM/graphs/check_lab_plan.py
```

```mermaid
flowchart TD
  P[PRISM] --> G[Sprawdzenie grafu]
  G --> J[graphs/lab-plan.json]
  P --> W[Kontrola raportu]
  W --> L[Porównaj lock z gitlinkiem]
  L --> T[submodules/research-boilerplate]
  T --> A[git archive przypiętej wersji]
  A --> R[Walidacja 16 rekordów i porównanie raportu]
  P -.-> C[13 pozostałych odwołań]
  C -.-> F[Ocena przy konkretnym zadaniu badawczym]
```

## Dowód z czystych klonów

Wersja nadrzędna `f102215888f3ec8e2939b34ae440862398f358e3`.
PRISM `0e1f9429df6359a77e59238c7598cd3512f067af`.
Do tymczasowego klonu rodzica skopiowano lokalne skrypty CLI i migawkę
zależności, ponieważ nie były jeszcze opublikowane. Źródła projektów
pobrano z GitHuba. [Skrypt odtworzenia](prism_pilot.py) korzysta z katalogów
tymczasowych i wymaga dostępu do GitHuba.

| Próba | Wynik |
|---|---|
| Pełny kontekst i powtórne pobranie | Wszystkie 23 projekty zgodne z indeksami wersji. |
| Graf bez zagnieżdżonych modułów | Kod wyjścia 0. |
| Raport przy samych 23 kopiach domenowych | Błąd Git przy próbie odczytu drzewa `6a4b5c47813b`. Katalog lab/research-boilerplate nie zaspokaja odwołania w PRISM. |
| Osobny klon PRISM z jednym submodułem | Graf oraz kontrola raportu zakończone powodzeniem. 16 rekordów, 15 kontroli, zgodny raport. |
| Pełny kontekst po dodaniu wymaganej ścieżki | Kontrola raportu przeszła. Oba katalogi PRISM pozostały czyste. |

W pierwszej próbie przyrost rozmiaru plików po pobraniu kontekstu wyniósł
303 110 138 B, a osobny klon PRISM z narzędziami zajmował 814 444 B.
Zmierzono odpowiednio 27,75 s oraz 1,96 s. Kontekst obejmował także
podgląd, a osobny klon nie obejmował repozytorium nadrzędnego. To pomiary
dwóch różnych operacji na jednym komputerze, bez pomiaru transferu sieciowego.

## Klasyfikacja wszystkich ścieżek

Poniższe ścieżki są względne wobec `PRISM/submodules/`. Wszystkie 14
gitlinków zgadza się z [lokalną blokadą wersji PRISM](PRISM/submodules.lock.json).
Podstawą klasyfikacji są [kontrakty](PRISM/docs/SUBMODULES.md),
[generator](PRISM/workflow/run.py), [kontrola grafu](PRISM/graphs/check_lab_plan.py)
i wspólna próba bez 13 modułów. Jest to test wystarczalności minimalnego
zestawu. Nie wykonano 13 osobnych prób usuwania modułów z pełnego drzewa.

| Ścieżka | PRISM | Rodzic | Rola w badanym zakresie |
|---|---|---|---|
| research-boilerplate | 6a4b5c4781 | 6a4b5c4781 | Wymagany do raportu. Bez niego działa kontrola grafu. |
| FRACTALS | 609adf5b28 | f59bb59a7b | Hipotezy o skalach. Niepotrzebny do obu kontroli. |
| SEED | 69425004d1 | d52415943c | Parametry i warunki FOUNDATION. Poza kontrolami. |
| SEED-G | c0584e7f0e | 9abe0a0407 | Pochodzenie wzorów i graf zależności. Poza kontrolami. |
| TRUTH | fd136de73c | 50643db7d8 | Model przyrządu. Poza kontrolami. |
| MATTER | 4c7fbd0b5d | 4c7fbd0b5d | Opis stanu i redukcja rozdzielczości. Poza kontrolami. |
| BABE | c7fbd185ea | c7fbd185ea | Ewolucja materii. Poza kontrolami. |
| NICEIL | 9c36a171e9 | 9c36a171e9 | Odpowiedź jądrowa i izotopowa. Poza kontrolami. |
| Objectivity | c9946cb371 | c9946cb371 | Równoważność opisów. Poza kontrolami. |
| time-matters | d5a13735bb | d5a13735bb | Zegary i faza. Poza kontrolami. |
| mass-confusion | 02534cb51f | 02534cb51f | Zmiany mas i rekombinacja. Poza kontrolami. |
| DESSERT | 531ad8e064 | 531ad8e064 | Progi i ewolucja parametrów. Poza kontrolami. |
| AVED | d17643a495 | d17643a495 | Potencjał skalarny i kosmologia. Poza kontrolami. |
| ASAP | 6d6c13436f | 6d6c13436f | Spektroskopia i porównania obserwacyjne. Poza kontrolami. |

**Cztery różne wersje** dotyczą FRACTALS, SEED, SEED-G oraz TRUTH.
Zastąpienie ich kopią z domeny zmieniłoby zestaw wejściowy PRISM. Zachować
przypięte wersje do odrębnej weryfikacji. W szczególności [audyt R00](PRISM/research/R00/physics-audit.md)
wymaga ostrożności przy przypisywaniu hipotez do wersji FRACTALS.

## Dalsze decyzje

Opis research-boilerplate w pliku blokady nie odzwierciedla całej roli
tego modułu. Generator weryfikuje commit i eksportuje z niego narzędzia.
Proponowana korekta dokumentacji u właściciela PRISM powinna zachować
dotychczasową wersję narzędzi. Po zmianie wersji PRISM profil zatrzymuje
się do ponownego testu. Kolejny zakres to testy R01 i analiza odwołań ASAP.
