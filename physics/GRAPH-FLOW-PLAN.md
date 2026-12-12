# Graph Flow Plan — clickbytes Labs

Stan lokalny 2026-12-12. Pierwszą domeną jest fizyka. Wspólne repozytorium
`clickbytes/clickbytes` ustala zestaw wersji. Projekt ma jedną domenę
macierzystą i może dostarczać wyniki do dowolnej liczby pozostałych domen.

**Wynik wdrożenia lokalnego** — [raport wykonania](LAB-IMPLEMENTATION.md)
zawiera wyniki testów dla siedmiu domen. [Audyt](dependencies/REPORT.md)
obejmuje wszystkie 63 bezpośrednie ścieżki. Polecenie `lab profiles` pokazuje
siedem scenariuszy z wymaganymi wersjami, a `lab research` odróżnia pilot
od pełnego eksperymentu.

**Jak czytać plan.** Strzałka na grafie realizacji oznacza warunek rozpoczęcia
następnego kroku. W grafie zależności generowanym przez `lab graph` biegnie
od konsumenta do dostawcy. Symbole U00–U11 pochodzą z [planu laboratorium](../registry/roadmap.json),
P01–P08 oznaczają [programy badawcze](../registry/programmes.json), a X01–X12
to [eksperymenty](../registry/integrations.json). Lokalne etapy P0–P7 z sekcji 5
opisują wdrożenie narzędzi. Ich status nie zmienia statusu badań.

## Plan w sześciu iteracjach

**Stan po testach.** [Odtworzenie R01](pilots/r01/README.md) wymaga
historycznego commita PRISM i właściwego środowiska numerycznego. Raport
wymaga również research-boilerplate. Oba scenariusze przeszły. Przypięcia
zachowano. Otwarte są m.in. wykonanie CI na GitHubie i pełna walidacja U11.

Każda iteracja kończy się odbiorem konkretnego wyniku. I3 i I4 można prowadzić
równolegle. I5 korzysta z obu wyników. Gdy brakuje danych dla jednego X,
pozostałe gotowe eksperymenty mogą iść dalej. Zablokowany X pozostaje otwarty.
Numery zadań odsyłają do sekcji 12, a warunki eksperymentów do sekcji 11.

```mermaid
flowchart TD
  S["Wykonano · PRISM, graf i raport z jedną zależnością"] --> I1
  I1["I1 · Odtworzenie obliczeń i publikacji"] --> A{"Czy znamy wymagania każdego scenariusza?"}
  A -->|nie| B["Ustal brakujące dane lub wersję i powtórz próbę"]
  B --> I1
  A -->|tak| I2["I2 · Format deklaracji i walidator"]
  I2 --> I3["I3 · Profile CLI, narzędzia i CI"]
  I2 --> I4["I4 · Audyt 49 odwołań i granice domen"]
  I3 --> C{"Czy wyniki są zgodne i zależności wyjaśnione?"}
  I4 --> C
  C -->|błąd narzędzia| I3
  C -->|brak dowodu użycia| I4
  C -->|tak| I5["I5 · Wspólny research i pierwszy eksperyment"]
  I5 --> D{"Czy można odtworzyć wynik pilota?"}
  D -->|nie| E["Zapisz różnicę i sprawdź założenia"]
  E --> I5
  D -->|tak| I6["I6 · Pozostałe domeny, X01–X12 i odbiór"]
  I6 --> F{"Czy wszystkie kryteria U11 spełniono?"}
  F -->|nie| G["Wróć do właściciela konkretnej blokady"]
  G --> I6
  F -->|tak| H["Wydanie zestawu wersji i ciągły audyt"]
  classDef done fill:#d1fae5,stroke:#047857,color:#064e3b
  classDef active fill:#fef3c7,stroke:#b45309,color:#78350f
  class S done
  class I1 active
```

| Iteracja | Start po | Zadania | Odpowiedzialność | Wynik do odebrania |
|---|---|---|---|---|
| I1 | Pilocie raportu | 01–04 | clickbytes, PRISM, mass-confusion | Powtarzalne testy grafu, raportu, obliczeń R01 i publikacji oraz osobny wykaz wymaganych plików. |
| I2 | I1 | 05 | clickbytes, research-boilerplate | Wersjonowana deklaracja zależności i walidator z testami negatywnymi. |
| I3 | I2 | 06, 08, 13 | clickbytes, research-boilerplate i dwóch konsumentów | Profile pobierania, izolacja wersji, test CI i próbne wycofanie zmiany. |
| I4 | I2 | 07, 10 | Właściciele domen i projektów | Rejestr 63 odwołań oraz trzy decyzje dotyczące ASAP, BABE i omnithreads. |
| I5 | I3 i I4 | 09, 11 | SEED, dessert, AVED, PRISM oraz uczestnicy wybranego X | Decyzja o wspólnym solverze i jeden odtworzony eksperyment z punktem odniesienia. |
| I6 | I5 | 12, 14 | Wszystkie programy i niezależny weryfikator | Raporty domenowe, rozliczenie X01–X12 oraz decyzja o wydaniu lub lista blokad. |

### I1 · Ustalić, czego wymaga każdy scenariusz

**Stan na początku I1.** W czystych klonach sprawdzono 23 projekty kontekstu,
14 bezpośrednich odwołań PRISM, graf bez modułów i raport z jednym modułem.
Przy czterech dostawcach występują różne wersje. Pierwszą próbę renderera
mass-confusion wykonano lokalnie. Wynik HTML był zgodny. PDF oraz pełna
ścieżka CI pozostawały wtedy do sprawdzenia. [Późniejsze testy PDF](pilots/renderer/REPORT.md)
potwierdziły zgodność w ramach obu platform.

1. Zarejestrować commit rodzica, środowisko i wersje narzędzi. W świeżym klonie
   osobno sprawdzić `lab get physics` oraz ponowne wywołanie bez zmian. Porównać
   zbiory projektów PRISM i fizyki po nazwach i wersjach, nie tylko liczebność.
2. W dwóch tymczasowych kopiach tej samej wersji PRISM odtworzyć R01.
   Pierwsza ma zawierać tylko projekt, druga wymagane moduły wskazane przez
   protokół. Zachować wersje CPython 3.14.7 i NumPy 2.5.4 dla porównania
   bajtowego według [instrukcji PRISM](PRISM/STATUS.md). Jeśli środowiska
   nie uda się odtworzyć, odnotować różnicę przed interpretacją wyniku.
3. Z katalogu PRISM uruchomić `python research/R01-qcd/replay.py`, następnie
   `python research/R01-qcd/compare.py`. Zapisać kody wyjścia, porównanie
   obu zestawów wyników i stan Git. Nie nadpisywać danych odniesienia.
4. W osobnej kopii aktualnej gałęzi mass-confusion zweryfikować generator
   z narzędziami oraz bez nich. Porównać HTML, treść i układ PDF, katalog
   zapisu oraz oznaczenie wersji konsumenta. Wykonać testy Windows i Linux.
5. Złożyć tabelę scenariusz × zależność. Rozróżnić brak biblioteki Pythona,
   brak danych, brak obiektu Git i brak wymaganego katalogu. Zaznaczyć
   niewykonane próby i powiązane zadania.

**Odbiór.** Dla każdego scenariusza istnieje polecenie, środowisko, wynik
odniesienia i wynik porównania. Różnice dają się przypisać konkretnej
zależności lub wersji. Niewyjaśniona różnica blokuje zmianę tego scenariusza.

### I2 · Zapisać zależności w formie sprawdzalnej przez program

1. Na podstawie I1 zaprojektować wpis zawierający identyfikator projektu,
   wersję konsumenta, nazwę scenariusza, względną ścieżkę, dostawcę, wersję,
   dowód użycia i polecenie sprawdzające. Przechowywać ścieżkę zgodną z Git,
   także dla aliasów `Objectivity` i `DESSERT`.
2. Za źródło wersji przyjąć gitlink konsumenta. Weryfikować zgodność wpisu
   z drzewem tego commita, plikiem blokady, jeśli istnieje, oraz zakresem
   widoczności. Zmiana przypięcia unieważnia stary wynik testu zgodności.
3. Przygotować przykłady poprawne dla grafu bez zależności, raportu z jednym
   modułem i dwóch konsumentów potrzebujących różnych wersji jednego modułu.
4. Przygotować błędne przykłady z nieznanym dostawcą, sprzecznym SHA,
   ścieżką wykraczającą poza projekt, zduplikowanym wpisem i obowiązkowym
   cyklem. Wzajemne cytowania powinny przejść kontrolę.

**Odbiór.** Walidator rozpoznaje każdy przypadek i wskazuje przyczynę błędu
przed pobraniem. Ten sam zestaw wejściowy daje tę samą listę ścieżek i wersji.
Po odbiorze można oddzielnie rozpocząć I3 i I4.

### I3 · Uruchomić profile CLI i bezpieczną aktualizację

1. Zastąpić specjalną obsługę PRISM w CLI odczytem zatwierdzonych deklaracji.
   Zachować zgodność poleceń `lab get PRISM` i `lab get PRISM --profile records`.
   O pozostałych profilach decydują testy I1 i opis z sekcji 10.3.
2. Podgląd ma podawać przyczynę dołączenia każdego projektu, ścieżkę,
   przypięty commit i zamierzoną czynność. Wykonanie korzysta z tego samego
   planu i ponownie kontroluje stan katalogu przed modyfikacją.
3. Sprawdzić kolejno pusty klon, powtórzenie, przerwane pobieranie,
   dwa różne commity dostawcy, zabrudzony katalog, aktywną gałąź,
   niedostępny commit oraz odzyskanie po błędzie.
4. Zastosować narzędzia research-boilerplate w drugim projekcie z potwierdzoną
   zgodnością. Sprawdzić, czy raport używa danych i identyfikatora wersji
   właściwego konsumenta. Dla każdej zmiany zachować porównanie przed i po.
5. Dodać do CI testy profili i poprzedniego zestawu wersji. Zmierzyć rzeczywisty
   transfer, rozmiar na dysku i czas osobno. Stosować równoważne katalogi startowe
   i te same kryteria poprawności dla porównywanych wariantów.

**Odbiór.** Dwa projekty przechodzą uzgodnione kontrole w nowych kopiach.
Drugie pobranie nie zmienia wersji. Próba wycofania w osobnym klonie odtwarza
poprzedni raport. Oszczędności liczymy wyłącznie dla porównywalnych prób.

### I4 · Sklasyfikować odwołania i ustalić granice laboratoriów

1. Przepisać 14 wyników PRISM do formatu I2. Wskazać osobno scenariusze,
   w których dany dostawca pozostaje nieprzetestowany.
2. Przeprowadzić falę B dla ASAP i FRACTALS, łącznie 28 odwołań. Ustalić,
   które przypadki mają działający kod i dane, a które opisują przyszłe testy.
3. W fali C sprawdzić 11 odwołań, zwłaszcza obie strony relacji time-matters
   i Objectivity. Odtworzyć każdy wymagany etap bez rekurencyjnego klonowania.
4. Dla fal D i E ocenić po pięć odwołań. Wskazać powtarzające się obliczenia,
   źródła danych, biblioteki oraz odsyłacze bez użycia wykonawczego.
5. Zapisać trzy decyzje. Dla ASAP porównać główne pytanie z zakresem physics
   i astrophysics. Dla BABE sprawdzić unikatowe commity obu kopii. Dla
   omnithreads ustalić, czy LINKZ wymaga narzędzia do wykonania testu oraz
   czy powinno wejść do głównego rejestru.

**Odbiór.** Bilans wynosi 14 + 28 + 11 + 5 + 5 = 63 dla obecnej migawki.
Każdy wpis ma źródło, właściciela i decyzję albo jawną blokadę. Zmiana
przynależności projektu wymaga aktualizacji i sprawdzenia wszystkich ścieżek
konsumentów. Nie usuwać kopii BABE przed zabezpieczeniem unikatowej historii.

### I5 · Sprawdzić, czy wspólny komponent zasługuje na osobny projekt

1. Po U02, U03 i U05 porównać implementacje SEED, dessert i AVED na jednym
   zestawie danych. Uzgodnić jednostki, wersje parametrów, warunki brzegowe
   i tolerancje przed obliczeniami. Zachować historyczny egzemplarz w Objectivity.
2. Zastosować drzewo decyzji z sekcji 7. Najpierw ocenić istniejącego właściciela.
   Przy wspólnym stabilnym interfejsie rozważyć bibliotekę. Osobne badanie
   wymaga samodzielnego pytania, metody weryfikacji i odpowiedzialności.
3. Jeśli powstaje moduł, przetestować go kolejno u dwóch konsumentów.
   Zachować niezależną implementację kontrolną i oznaczyć wspólne dane.
   Jeśli różnice wynikają z fizyki modeli, zachować odrębne ścieżki.
4. Wybrać pierwszy gotowy eksperyment z sekcji 11. Preferowany jest X01,
   o ile dostępne są dane i niezależny punkt odniesienia. W razie braku
   gotowości można zacząć od X09 po spełnieniu wymagań U04 i U08.
5. Zamrozić protokół, przeprowadzić porównanie i przekazać wynik do odtworzenia.
   X09 sprawdza wymianę wiedzy. Nie rozstrzyga pytania fizycznego z X01.

**Odbiór.** Jest uzasadniona decyzja o solverze i odtworzony wynik przynajmniej
jednego X. Wynik ujemny jest dopuszczalny. Brak danych nie jest wynikiem
ujemnym. Nie tworzyć repozytorium wyłącznie po to, aby zamknąć iterację.

### I6 · Rozszerzyć wdrożenie i odebrać całość

1. W physics potwierdzić procedurę pobrania, odtworzenia i wycofania wersji.
   Powtórzyć ją w astrophysics i computation, następnie w origins, systems,
   tooling oraz lab. Każda domena otrzymuje własny raport.
2. Rozliczyć X01–X12 wraz z pilotem I5. Dla każdego X wskazać protokół,
   wersje, wynik, zakres obowiązywania i niezależnego weryfikatora.
   Dla niewykonanych prób podać konkretną blokadę i właściciela.
3. W świeżych kopiach wykonać `lab get PRISM`, `lab get physics` i
   `lab get all`. Zweryfikować zachowanie przy drugim uruchomieniu, odtworzyć
   awarię i sprawdzić odzyskanie poprzedniego zestawu.
4. Przejść listę z sekcji 13. Zaktualizować raporty domen i mapę zależności,
   pozostawiając historię wyników oraz uzasadnienia zmian.

**Odbiór.** U11 można zamknąć dopiero po niezależnej kontroli kryteriów.
Przy częściowym zakończeniu opublikować w raporcie zakres zweryfikowany
i otwarte blokady osobno. Wydanie repozytoriów wymaga osobnego wykonania
procedury z sekcji 8.

### Raport po każdej iteracji

| Pole | Co przekazujemy dalej |
|---|---|
| Zakres | Identyfikator iteracji, numery zadań, scenariusze i wersje wejściowe. |
| Dowody | Powtarzalne polecenia, wyniki, lokalizacje plików, porównanie z odniesieniem. |
| Decyzje | Co utrzymano, wydzielono lub odrzucono i jakie są konsekwencje dla konsumentów. |
| Ryzyka | Brakujące dane, konflikty wersji, nieprzetestowane platformy i właściciel każdej blokady. |
| Następny krok | Jednoznaczny stan odbioru oraz identyfikatory prac, które można już rozpocząć. |

## Mapa realizacji całego laboratorium

```mermaid
flowchart TD
  U00["U00 · Inwentaryzacja"] --> U01["U01 · Właściciele"]
  U01 --> U02["U02 · Schematy i walidatory"]
  U01 --> T1["Przegląd 63 odwołań submodułów"]
  T1 --> T2["Pilot PRISM · profil wykonawczy"]
  T2 --> T3["Test świeżego klonu i izolacji wersji"]
  U02 --> U03["U03 · Pojęcia i zależności"]
  U02 --> U04["U04 · Źródła i dowody"]
  U02 --> U08["U08 · Przekazywanie zadań"]
  U02 --> U09["U09 · Narzędzia i koszty"]
  U03 --> U05["U05 · Parametry i założenia fizyki"]
  U03 --> U06["U06 · Modele i symulacje"]
  U03 --> U07["U07 · Pomiary i dane"]
  U04 --> G["Kontrola pochodzenia i niezależności"]
  U05 --> A["X01 i X02"]
  U06 --> B["X03, X05 i X06"]
  U07 --> C["X04 i X07"]
  U08 --> D["X09 i X10"]
  U09 --> E["X08, X11 i X12"]
  A --> R["Gotowość oceniana dla każdego X osobno"]
  B --> R
  C --> R
  D --> R
  E --> R
  G --> R
  T3 --> R
  R --> F{"Protokół zamrożony i test odniesienia gotowy?"}
  F -->|nie| H["Zapisz konkretną lukę i właściciela"]
  H --> R
  F -->|tak| U10["U10 · Wykonanie i zapis wyniku"]
  U10 --> U11["U11 · Niezależne odtworzenie i audyt"]
  U11 --> V{"Odtworzono wynik?"}
  V -->|tak| W["Wydaj wersję i zaktualizuj konsumentów"]
  V -->|nie| Z["Zachowaj obie próby i zbadaj rozbieżność"]
  Z --> H
  classDef done fill:#d1fae5,stroke:#047857,color:#064e3b
  classDef active fill:#fef3c7,stroke:#b45309,color:#78350f
  class U00,U01 done
  class U02 active
```

Zielone pola oznaczają etapy zamknięte w rejestrze, żółte pole oznacza prace
w toku. Pozostałe kroki są planowane. Kolejność strzałek i podział eksperymentów
na ścieżki są propozycją wykonawczą. Przykładowo X04 może ruszyć po uzgodnieniu
modelu FRACTALS, danych obserwacyjnych i kontroli źródeł, bez czekania na X11.

| Potrzeba | Gdzie przejść |
|---|---|
| Uruchomienie i diagnostyka | Sekcje 2–3 |
| Odpowiedzialność i harmonogram | Sekcje 4–6 oraz 9 |
| Decyzja o wydzieleniu repozytorium i publikacja | Sekcje 7–8 |
| Rozdzielenie submodułów od cytowań | Sekcja 10 |
| Protokoły dla wszystkich 12 eksperymentów | Sekcja 11 |
| Kolejka zadań, blokady i odbiór końcowy | Sekcje 12–13 |

## 1. Przepływ od pytania do wydania

```mermaid
flowchart TD
  Q[Nowe pytanie] --> R[lab research physics]
  R --> O[lab overlaps]
  O --> D{Co już istnieje?}
  D -->|wynik| C[Sprawdź założenia i zacytuj rekord z wersją]
  D -->|kod| S[Porównaj wejścia, jednostki i testy]
  D -->|niezależna replikacja| I[Zachowaj oddzielny kod i pochodzenie danych]
  D -->|brak| N[Zapisz hipotezę i warunek jej obalenia]
  S --> M{Wspólny kontrakt?}
  M -->|tak| A[Wybierz właściciela albo wydziel repo]
  M -->|nie| I
  A --> T[Test zgodności i wersja dostawcy]
  T --> P[Przypnij submoduł w projekcie]
  C --> E[Eksperyment]
  I --> E
  N --> E
  P --> E
  E --> V{Walidacja i odtworzenie}
  V -->|błąd| B[Zapisz rozbieżność i wróć do założeń]
  B --> Q
  V -->|wynik dodatni lub ujemny| F[Rekord wyniku i ograniczeń]
  F --> U[Aktualizuj wersje w repozytorium nadrzędnym]
  U --> H[Odśwież mapę i uruchom lab audit]
  H --> W[Sprawdź świeży klon i konsumentów]
  W --> R
```

## 2. Polecenia dostępne lokalnie

Git i Python 3.11+. Na tym komputerze działa `lab` z PATH. W innym klonie
na Windows użyj `.\lab.cmd` z katalogu głównego. Na innych systemach
uruchom `python3 scripts/lab_cli.py` z tymi samymi argumentami.

| Polecenie | Wynik i ograniczenia |
|---|---|
| `lab get physics` | Inicjuje brakujące projekty domeny i ich zależności. Obecnie 13 projektów oraz 10 spoza fizyki. |
| `lab get PRISM` | Rozpoznaje nazwę projektu bez rozróżniania wielkości liter. Aktualnie 23 projekty łącznie. |
| `lab get PRISM --profile records` | Inicjuje PRISM i przypięty research-boilerplate w katalogu PRISM. Dotyczy wyłącznie sprawdzonej wersji raportu. |
| `lab get all` | 46 projektów głównego rejestru. Pomija rozszerzenia i wypisuje odwołania poza rejestr. |
| `lab status` | Porównuje lokalny HEAD z wpisem indeksu i sprawdza zmiany, także pliki nieśledzone. |
| `lab update` | Wyrównuje już zainicjowane, czyste kopie w stanie detached HEAD do nowszych wersji w indeksie nadrzędnym. Pobiera brakujący commit z origin. Nie wykonuje pull w repozytorium nadrzędnym. |
| `lab graph` | Wypisuje Mermaid. Linia ciągła oznacza wpis submodułu, przerywana opisuje zarejestrowaną relację. |
| `lab audit` | Kontroluje ścieżki, gitlinki, końce relacji, cykle obowiązkowych depends-on oraz zgodność wersji z migawką. |
| `lab overlaps` | Porównuje pytania i zakresy metodą TF-IDF z progiem 0,42 oraz grupuje identyczne pliki według identyfikatora Git. |
| `lab research physics` | Pokazuje pytania z lokalnego indeksu findings, ścieżkę kolejki i eksperymenty między projektami. Nie uruchamia solverów. |

Polecenia `status`, `update`, `graph` i `overlaps` przyjmują opcjonalny zakres,
np. `lab graph PRISM`. Zakres uwzględnia zależności. Podgląd bez pobierania
lub przełączania wersji daje `lab get physics --dry-run` albo `lab update --dry-run`.
Podgląd nie sprawdza jeszcze kierunku historii dla detached HEAD.

## 3. Wybór wersji i ochrona pracy

```mermaid
flowchart TD
  A[Projekt, domena lub all] --> B[domains.json i public-scope.json]
  B --> C[Gitlink z indeksu nadrzędnego]
  C --> D{Wersja zgodna z lab-links.json?}
  D -->|nie| E[Zatrzymaj wybór i odśwież mapę]
  D -->|tak| F[Dodaj wpisy submodułów oraz depends-on, imports, applies]
  F --> G{Nowy projekt w zakresie?}
  G -->|tak| C
  G -->|nie| H[Jedna ścieżka na projekt]
  H --> J{Stan lokalny}
  J -->|brak| K[get inicjuje brakujący submoduł]
  J -->|zmiany, zajęta ścieżka lub inna gałąź| L[Zachowaj i zgłoś]
  J -->|zgodny| M[Pomiń]
  J -->|czysty detached HEAD| N{update może przesunąć w przód?}
  N -->|tak| O[Przejdź do przypiętego commita]
  N -->|nie| L
```

Każdy projekt jest odwiedzany raz. Zależności poza zakresem są sygnalizowane
na stderr, np. LINKZ → omnithreads. Kod 0 oznacza zakończenie, 2 może oznaczać
pominięte lokalne kopie lub błąd składni, 1 oznacza błąd wykonania. Operacje
są wykonywane kolejno. Po przerwaniu sprawdź `lab status`, usuń przyczynę
i powtórz polecenie. Wcześniej ukończone operacje pozostają w katalogu.

Pełny kontekst badawczy trafia do ścieżek nadrzędnych. Jeżeli narzędzie
oczekuje pliku w swoim zagnieżdżonym submodule, zainicjuj dokładnie tę
ścieżkę według instrukcji projektu. Przykład pilota w mass-confusion
to `git submodule update --init -- related/research-boilerplate` uruchomione
w jego katalogu, o ile dana wersja zawiera ten gitlink.

## 4. Docelowy podział odpowiedzialności

| Warstwa | Źródło | Reguła |
|---|---|---|
| Domeny | [domains.json](../domains.json) | Jedno miejsce projektu, pozostałe domeny odwołują się przez identyfikator. |
| Wersje | [.gitmodules](../.gitmodules) i gitlinki indeksu | URL i ścieżka w konfiguracji, dokładny commit w Git. |
| Zależności | [lab-links.json](../registry/lab-links.json) i [relations.toml](../relations.toml) | Migawka odwołań przypiętych repozytoriów i opis znaczenia relacji. |
| Właściciele | [ownership.json](../registry/ownership.json) | Jedno źródło danego mechanizmu, oddzielne implementacje kontrolne. |
| Eksperymenty | [integrations.json](../registry/integrations.json) | Wspólne pytanie, lista uczestników, wcześniej ustalone kryterium wyniku. |
| Dowody | Rekordy projektu i [findings](../findings) | Źródłem wyniku jest rekord. Migawka służy do wyszukiwania. |
| Decyzje | [QUEUE.md](QUEUE.md) i [ALIGNMENT.md](ALIGNMENT.md) | Priorytety, rozbieżności założeń i kolejność weryfikacji. |

## 5. Harmonogram migracji i kryteria odbioru

| Etap | Praca | Warunek przejścia |
|---|---|---|
| P0. Stan bazowy, wykonano lokalnie | Porównać katalog domen, indeks i przypięte pliki. Zapisać [raport](SHARED-FILES.md). | Zidentyfikowane wersje 46 projektów. 20 grup plików powiązanych z fizyką, 24 w całym zakresie. |
| P1. CLI, wykonano lokalnie | Wdrożyć wybór projektu, domeny i całości, podgląd, aktualizację, graf, audyt i badania. | Testy jednostkowe, aktualizacja i odtworzenie SEED, pobranie physics, PRISM i all z GitHuba oraz osobny test każdej domeny. |
| P2. Klasyfikacja połączeń | Dla każdej ścieżki zagnieżdżonej zapisać właściciela, wymagany etap, commit, konsumenta i dowód użycia. Rozróżnić budowanie, test, dane, publikację i cytowanie. | Każdy wymagany moduł ma test awarii bez niego. Relacje obowiązkowe tworzą graf acykliczny. |
| P3. Profile pobierania | Zachować obecny pełny kontekst. Dodać minimalny profil wykonawczy oraz inicjalizację potrzebnych ścieżek zagnieżdżonych. | Czysty klon uruchamia testy projektu. Różne wymagane wersje jednego modułu mają odrębne ścieżki. |
| P4. Wspólne narzędzia | Dokończyć pilot renderera. Następnie osobno ocenić CLI, records, findings i generate. Zachować ścieżki, szablony i ustawienia konsumenta. | Identyczny wynik na stałych danych, zgodny znacznik commita, przejście CI Windows i Linux oraz test braku modułu. |
| P5. Fizyka | Przeprowadzić eksperymenty opisane poniżej. Każdy dostawca ma własną wersję, testy i opis założeń. | Dwóch konsumentów odtwarza uzgodniony wynik lub udokumentowano przyczynę zachowania osobnych implementacji. |
| P6. Pozostałe domeny | Powtórzyć P2–P5 dla astrophysics, computation, origins, systems, tooling i lab. | Każda domena ma właścicieli, kolejkę, test pobierania i jawną listę zależności zewnętrznych. |
| P7. Automatyzacja | W CI sprawdzać zmiany gitlinków, świeżość migawki, cykle, raport duplikacji i test konsumentów. | Błąd techniczny blokuje zmianę. Podobieństwo badawcze kieruje do oceny człowieka. |

## 6. Pierwsze pakiety badawcze

1. **SEED, dessert, AVED, SPECIAL-THEORY-OF-OBJECTIVITY.** Spisać jednostki, konwencje skali Plancka, wersje danych i warunki brzegowe. Rozdzielić warunek na końcu przedziału od styczności w minimum. Dla tej samej konfiguracji porównać przebieg parametrów i położenie minimum. Ustalić tolerancje przed uruchomieniem. Repozytorium SM-RGE pozostaje kandydatem. Zachować historyczny plik przekazany do archiwum.
2. **ASAP, GERG, TRUTH, PRISM.** Rozdzielić model pomiaru, rekonstrukcję, projekt instrumentu i ocenę identyfikowalności. Zamrozić podział danych i porównać z prostym modelem odniesienia. Wspólne dane oznaczyć jako wspólne źródło dowodów. Po teście zdecydować o domenie ASAP.
3. **time-matters, paradox-studies, mass-confusion, time-will-tell.** Powiązać twierdzenia z założeniami i zastosowaniami. Sprawdzić, które odwołania wymagają kodu. Pozostałe przenieść do relacji z identyfikatorem wyniku po weryfikacji konsumentów.
4. **NICEIL, BABE, FRACTALS, SEED-G.** Porównać modele jednostek, prawa zachowania i zakresy skal. Rozpocząć od demonstratora z kontrolą błędu. Oddzielić plan symulacji od potwierdzonego wyniku. Porównać historie obu lokalnych kopii BABE przed konsolidacją.

## 7. Decyzja o nowym repozytorium

```mermaid
flowchart TD
  A[Wspólny element] --> B{Archiwum lub niezależna kontrola?}
  B -->|tak| C[Zachowaj i opisz pochodzenie]
  B -->|nie| D{Istniejący właściciel spełnia wymagania?}
  D -->|tak| E[Dodaj test i opublikuj wersję u właściciela]
  D -->|nie| F{Własne pytanie i metoda weryfikacji?}
  F -->|tak| G[Samodzielny projekt badawczy]
  F -->|nie| H{Stabilny interfejs wspólny dla konsumentów?}
  H -->|tak| I[Wspólna biblioteka]
  H -->|nie| J[Pozostaw lokalnie i opisz różnice]
  G --> E
  I --> E
  E --> K[Przypnij wersję u pierwszego konsumenta]
  K --> L[Porównaj wyniki i uruchom drugi projekt]
```

Przed publikacją zapisać pochodzenie, licencję, dane wejściowe, jednostki,
zakres stosowalności, procedurę odtworzenia i ograniczenia. Projekt badawczy
otrzymuje także hipotezę, warunek obalenia i rejestr wyników ujemnych.

## 8. Wydanie, kontrola i wycofanie

1. Zachować poprzednie wersje dostawcy, konsumentów i repozytorium nadrzędnego. Sprawdzić tożsamość w każdym repozytorium przed zapisem do GitHub.
2. Najpierw udostępnić commit dostawcy. Potem aktualizować konsumentów pojedynczo, sprawdzając działanie bez pozostałych domen.
3. W nadrzędnym indeksie przypiąć zatwierdzone wersje. W pełnym środowisku uruchomić `python scripts/lab_fetch.py refresh`, przejrzeć zmiany w mapie i dołączyć ją do tej samej aktualizacji.
4. W katalogu głównym uruchomić `python -B -m unittest discover -s scripts -p "test_lab*.py"`, `lab audit`, `lab graph physics`, `lab overlaps` oraz `lab research physics`.
5. W osobnym czystym klonie sprawdzić `lab get PRISM`, powtórzenie bez zmian, `lab get physics` i `lab get all`. Zweryfikować próbę aktualizacji na kopii ze zmianami lokalnymi.
6. W razie regresji przywrócić poprzedni gitlink i zgodną mapę w nowej zmianie. Zweryfikować w świeżym klonie. Nie cofać aktywnych gałęzi badaczy ani nie usuwać rekordów.

Ograniczenia pomiaru duplikacji obejmują dziewięć rozszerzeń z [audit_shared.py](audit_shared.py), niepuste pliki i dokładną zgodność obiektów Git. Wynik zerowy TF-IDF nie wyklucza identycznych algorytmów, założeń ani hipotez. Analiza matematyczna i niezależna replikacja są osobnymi etapami.

## 9. Kto odpowiada za poszczególne etapy

Stan U00–U01 w rejestrze to `complete`, U02 ma stan `in_progress`, a U03–U11
mają stan `not_started`. Poniższe kryteria służą do oceny kolejnego wydania.
Przy zmianie przypiętych wersji powtarzamy kontrole U00 i U01.

| Etap | Odpowiedzialność według rejestru | Praca i dowód odbioru |
|---|---|---|
| U00 | clickbytes | Porównać GitHub, domeny, ścieżki, indeks i wersje robocze. Zapisać wyjątki oraz brakujące repozytoria. Rozdzielić 47 wpisów submodułów od 46 projektów głównego zakresu. |
| U01 | clickbytes | Przypisać każdy mechanizm do dostawcy. Dla każdej kopii ustalić, czy to implementacja, archiwum, test kontrolny czy szablon. Potwierdzić decyzję u konsumentów. |
| U02 | research-boilerplate | Dla każdego z pięciu schematów w [contracts](../contracts) przygotować przykład poprawny i błędny. Zweryfikować eksport u dostawcy i import u konsumenta. Wersjonować niezgodne zmiany. |
| U03 | MATTER, SEED-G | Ujednolicić identyfikatory pojęć, jednostki i warunki stosowalności. Wyeksportować relacje dla przykładu z SEED. Odtworzyć drogę od założenia do obliczonej wielkości. |
| U04 | LINKZ | Dla dwóch wyników wskazać pierwotne dane, kod, kalibrację i wersje. Test kontrolny ma rozpoznać dwa raporty pochodzące z jednego pomiaru. |
| U05 | SEED, PRISM, SPECIAL-THEORY-OF-OBJECTIVITY | Zestawić definicje, skalę, parametry i hipotezy. Dla każdego sporu zapisać przypadek rozstrzygający albo uzasadnić brak rozróżnialności. |
| U06 | BABE, FRACTALS, NICEIL | Zdefiniować minimalny model, jednostki i bilans zachowania. Uruchomić prosty przypadek odniesienia oraz test zbieżności przy zmianie kroku. |
| U07 | ASAP, GERG, TRUTH | Opisać obiekt, pomiar, błędy, selekcję próby i rekonstrukcję. Oddzielić kalibrację od danych ocenianych. Zachować identyfikatory próbek. |
| U08 | LINKZ | Przekazać zadanie wraz z ograniczeniami i wersjami. Sprawdzić, czy odbiorca odnajduje wynik i rozpoznaje pracę już wykonaną. |
| U09 | model-context-language, LAMB, md-squared, NOVA | Ustalić te same wejścia, sprzęt i kryterium poprawności. Porównać czas, pamięć i koszt obsługi w wariantach z adapterem i bez niego. |
| U10 | Każdy program uczestniczący w danym X | Zatwierdzić protokół przed pomiarem. Zapisać wynik, odstępstwa, niepewność i koszt. Nierozstrzygnięte próby także pozostają w rejestrze. |
| U11 | clickbytes | Inny wykonawca odtwarza wynik w nowym środowisku z opublikowanego zestawu wersji. Osobno ocenia zgodność obliczeń i niezależność materiału dowodowego. |

### Obieg rekordów

```mermaid
flowchart LR
  M["model · wersja, założenia, zakres"] --> X["experiment · pytanie, protokół, kontrola"]
  X --> R["result · wynik i identyfikator eksperymentu"]
  S["Dane, kod i kalibracja"] --> E["evidence · źródła i wspólne korzenie"]
  E --> R
  R --> K["knowledge · status, właściciel, zakres"]
  K --> C["Konsumenci i kolejka"]
  K --> N["Nowa wersja z odwołaniem supersedes"]
```

W razie wycofania twierdzenia zachować stary rekord i jego wersję. Wyszukać
konsumentów, oznaczyć wyniki wymagające ponownej oceny i uruchomić odpowiednie
testy. Samo odwołanie do wycofanego wyniku nie przesądza o wyniku weryfikacji.

## 10. Pilot submodułów i migracja zależności

### 10.1. Co dokładnie pobiera PRISM

Według [migawki](../registry/lab-links.json) PRISM przy wersji `0e1f9429df`
ma 14 bezpośrednich celów. Graf poniżej grupuje je według proponowanego
zakresu oceny. Powiązania pośrednie pokazują przykładową drogę dotarcia do
każdego z ośmiu pozostałych projektów. Pełny graf daje `lab graph PRISM`.

```mermaid
flowchart LR
  P[PRISM] --> F["SEED, SEED-G, AVED, dessert"]
  P --> T["SPECIAL-THEORY-OF-OBJECTIVITY, time-matters, mass-confusion"]
  P --> S["FRACTALS, NICEIL, BABE"]
  P --> A[ASAP]
  P --> I[TRUTH]
  P --> M[MATTER]
  P --> B[research-boilerplate]
  M --> N[NOVA]
  A --> G["GERG, quasars"]
  A --> O["FORMULA-OF-LIFE, fate-of-carbon, half-life-3"]
  A --> W["time-matters-paradox-studies, time-will-tell"]
```

| Grupa | Co sprawdzić w przypiętej wersji PRISM | Decyzja po teście |
|---|---|---|
| SEED, SEED-G, AVED, dessert | Czy kod czyta konkretne równania, rekordy parametrów lub pliki wejściowe? | Dla danych zapisać wersję i sumę kontrolną. Dla teorii wskazać rekord źródłowy. |
| Objectivity, time-matters, mass-confusion | Czy test niezmienniczości uruchamia kod dostawcy? | Zachować zależność wykonawczą tylko w scenariuszu, który ją wykorzystuje. |
| FRACTALS, NICEIL, BABE | Czy dostępny jest działający model z wejściem i wynikiem odniesienia? | Plany symulacji oznaczyć jako przyszłą integrację. Zachować jawne ograniczenia modelu. |
| ASAP, TRUTH | Czy obliczenie odczytuje dane obserwacyjne, charakterystyki aparatury lub wynik kalibracji? | Oddzielić zestaw danych od narzędzia obliczeniowego i zapisać źródło kalibracji. |
| MATTER | Czy konsument importuje bibliotekę lub potrzebuje wyłącznie opisu relacji? | Sprawdzić osobno bezpośrednią potrzebę MATTER i pośrednią potrzebę NOVA. |
| research-boilerplate | Czy jest wymagany do walidacji, przygotowania wydania lub renderowania? | Ująć w odpowiednim etapie narzędziowym. Nie uruchamiać go w obliczeniach bez potrzeby. |

### 10.2. Procedura dla pojedynczej krawędzi

1. Zapisać projekt źródłowy, jego commit, ścieżkę z `.gitmodules`, URL i gitlink odczytany z drzewa tego commita. Porównać go z wersją u rodzica. Migawka nazw sama nie rozstrzyga zgodności wersji.
2. Sprawdzić odwołania w skryptach, konfiguracji, CI, dokumentacji i rekordach. Zapisać konkretny plik, polecenie albo identyfikator twierdzenia. Brak odwołania oznacza brak ustalonego zastosowania.
3. W izolowanym klonie uruchomić bazowy test z modułem i powtórzyć bez niego, zachowując dane, środowisko i ziarno losowe. Włączyć moduł ponownie. Zweryfikować powrót wyniku odniesienia.
4. Gdy nie ma jeszcze wykonywalnego testu, zapisać status „do weryfikacji” i właściciela. Nie usuwać zależności na podstawie samego braku testu.
5. Przypisać zastosowanie do obliczeń, testów, danych, publikacji albo cytowania. Jedna zależność może obsługiwać kilka etapów. Dla każdego zapisać dowód i oczekiwany efekt braku modułu.
6. Gdy dwa projekty żądają innych wersji dostawcy, zachować oba gitlinki na ich ścieżkach. Wspólna aktualizacja wymaga przejścia testów obu konsumentów.
7. Jeśli dwa moduły potrzebują się podczas uruchomienia, rozważyć wydzielenie minimalnego interfejsu, danych testowych lub biblioteki bez zależności zwrotnej. Powtórzyć test w obu kierunkach.
8. Po zatwierdzeniu aktualizować najpierw projekt źródłowy, potem nadrzędny gitlink, migawkę i raport. W przypadku regresji odtworzyć poprzedni zestaw według sekcji 8.

**Kolejność przeglądu 63 odwołań z 11 repozytoriów**

| Fala | Repozytoria i liczba odwołań | Suma | Powód |
|---|---|---:|---|
| A | PRISM 14 | 14 | Punkt wejścia przecinający kilka domen. |
| B | ASAP 16, FRACTALS 12 | 28 | Największe grupy bezpośrednich odwołań. |
| C | time-matters 6, SPECIAL-THEORY-OF-OBJECTIVITY 5 | 11 | Bezpośrednie odwołanie w obie strony. Sprawdzić znaczenie techniczne. |
| D | AVED 2, SEED-G 2, dessert 1 | 5 | Parametry, źródła i wspólne obliczenia. |
| E | LINKZ 3, MATTER 1, model-context-language 1 | 5 | Narzędzia i odwołanie do omnithreads poza głównym zakresem. |

Licznik obejmuje nazwy celów odczytane z przypiętych plików `.gitmodules`.
Nie wszystkie są obowiązkowe. Kontrola `lab audit` sprawdza cykle oznaczone
jako obowiązkowe w `relations.toml`. Wynik zerowy nie wyklucza wzajemnych
odwołań w plikach Git.

### 10.3. Docelowe profile pobierania

| Profil proponowany | Co inicjuje | Jak sprawdzić |
|---|---|---|
| Kontekst | Dzisiejszy zakres `lab get`, po jednej kopii w katalogu domeny. | Porównać zbiór projektów i drogi dotarcia z bieżącą migawką. |
| Wykonanie | Kod i dane wymagane przez nazwany scenariusz, pod ścieżkami oczekiwanymi przez konsumenta. | Uruchomić scenariusz bez pobierania czegokolwiek w czasie testu. |
| Walidacja | Wykonanie, testy, minimalne przykłady i niezależny punkt odniesienia. | Odtworzyć raport w CI na świeżej kopii. |
| Publikacja | Walidacja, generator, renderer i dane potrzebne do raportu. | Sprawdzić zawartość, źródła i oznaczenia wersji. |

Aktualne wąskie profile wymienia [rejestr](../registry/lab-profiles.json).
Pełny profil publikacji dla wszystkich domen pozostaje projektem rozszerzenia.
Przed i po zmianie mierzyć liczbę repozytoriów, rozmiar transferu, zajętość
dysku, czas inicjalizacji oraz odsetek zaliczonych testów. Porównywać osobno
zimny i ciepły cache. Zmniejszenie liczby klonów nie wystarcza do akceptacji.

## 11. Dwanaście eksperymentów między projektami

Uczestnicy odpowiadają wpisom X01–X12 w rejestrze. Poniższe porównania
i miary to propozycje protokołów. Przed dostępem do wyników testowych uzgodnić
liczbowy próg akceptacji i odrzucenia, źródło danych, warunki przerwania,
liczbę prób i sposób wyrażenia niepewności. Nie przypisywać wyniku badaniom,
których jeszcze nie wykonano.

| ID i uczestnicy | Zadanie oraz wariant odniesienia | Co zmierzyć i zapisać |
|---|---|---|
| X01 · SEED, dessert, AVED, PRISM | Porównać wspólny model parametrów z niezależnym dopasowaniem przy identycznych obserwacjach. | Liczba niezależnych parametrów, jakość przewidywań na odłożonych danych i wrażliwość na założenia. Wskazać, przy jakiej utracie jakości uproszczenie odpada. |
| X02 · time-matters, SPECIAL-THEORY-OF-OBJECTIVITY, MATTER | Obliczyć te same obserwowalne wielkości w dwóch opisach. Przygotować niezależne wyprowadzenie i celowo błędną transformację kontrolną. | Wielkość odchylenia, dziedzina obowiązywania i zdolność wykrycia błędnej transformacji. Rozróżnić tożsamość algebraiczną od przewidywania fizycznego. |
| X03 · NICEIL, BABE, FRACTALS | Ustalić jeden przypadek przemiany izotopowej z rozwiązaniem odniesienia i określonym bilansem. Powtórzyć przy mniejszym kroku. | Reszty bilansów, błąd względem odniesienia i zbieżność. Jeśli brak działającego solvera, zakończyć etap na specyfikacji testu. |
| X04 · FRACTALS, GERG, ASAP, TRUTH | Wytworzyć obserwacje ze znanego stanu, dodać kontrolowane zniekształcenia, ukryć stan przed rekonstruktorem. Porównać z prostą rekonstrukcją. | Błąd odzyskania stanu, pokrycie przedziałów i utrata informacji wraz z szumem. Sprawdzić inne źródło symulacji niż model użyty do odwrócenia. |
| X05 · fate-of-carbon, half-life-3, origins-of-organization, FORMULA-OF-LIFE | Porównać prognozę utrzymania wskazanej własności z prostym modelem zaniku. Oddzielić wiek materiału od trwałości struktury. | Błąd prognozy w czasie, czułość na zmianę definicji własności i przypadki nierozstrzygalne. |
| X06 · NOVA, NOVA-X, MOSAIC, FRACTALS | Wykonać ten sam przypadek symulacji w klasycznej i eksperymentalnej architekturze. Kontrolować dokładność, sprzęt i rozgrzewkę. | Czas, pamięć, koszt przygotowania i błąd wyniku. Porównywać wydajność dopiero po zaliczeniu kontroli poprawności. |
| X07 · SENSILICA, TRUTH, MOSAIC | Porównać przetwarzanie zapisanych danych widmowych z referencyjnym potokiem na tym samym zbiorze. | Błąd rekonstrukcji, utrata słabych cech widma, opóźnienie i koszt. Zapisać kompromis pomiędzy jakością a wydajnością. |
| X08 · LAMB, model-context-language, prompt-syntax-operators, md-squared | Przetworzyć identyczne zadania różnymi sposobami zapisu. Utrzymać stały model i kryterium odpowiedzi. | Łączny koszt poprawnego rozwiązania z ponowieniami, czas i odsetek poprawnych odpowiedzi. |
| X09 · MATTER, LINKZ, research-boilerplate | Przekazać rekord zawierający założenia, zakres i źródło między narzędziami, następnie odtworzyć go u nadawcy. Porównać z bezpośrednim odczytem. | Utracone pola, zerwane referencje i zmiany znaczenia. Kontrola musi wykryć celowo usunięte założenie. |
| X10 · LINKZ, clickbytes | Porównać pracę z koordynacją i bez niej przy równoważnych zadaniach i budżecie. Oznaczyć zaplanowane replikacje przed startem. | Powtórzone godziny pracy, koszt koordynacji i liczba zweryfikowanych wyników. Replikacje liczyć osobno. |
| X11 · UUL, powershellx, RELIVE | Odtworzyć scenariusz inwentaryzacji na danych testowych i zestawić z oczekiwanym stanem urządzeń. | Zgodność pól, wykrycie braków i powtarzalność. Zakończyć na danych testowych, jeżeli adapter nie obsługuje przypadku. |
| X12 · POSTPAPER, md-squared | Przenieść dokument między formatami i z powrotem. Porównać ze źródłem zawierającym tabele, odwołania i metadane. | Kompletność treści, stabilność identyfikatorów i lista elementów bez odpowiednika. Zachować różnice strukturalne. |

### Jeden przebieg eksperymentu

```mermaid
flowchart TD
  Q[Zapis pytania i właściciela] --> P[Protokół i progi przed pomiarem]
  P --> B[Uruchom wariant odniesienia]
  B --> C{Kontrola poprawna?}
  C -->|nie| D[Zapisz blokadę i popraw test]
  D --> P
  C -->|tak| A[Uruchom badany wariant]
  A --> R[Zachowaj wyniki, środowisko i koszty]
  R --> H{Co wynika z porównania?}
  H -->|próg osiągnięty| Y[Wynik wspiera hipotezę w badanym zakresie]
  H -->|kryterium odrzucenia| N[Wynik ujemny i zakres wykluczenia]
  H -->|brak rozstrzygnięcia| I[Zapisz ograniczenie i kolejny test]
  Y --> V[Sprawdź pochodzenie i odtwórz niezależnie]
  N --> V
  I --> V
  V --> K[Zaktualizuj rekordy i kolejkę konsumentów]
```

## 12. Kolejka wykonawcza

Poniższe pozycje są listą prac do wykonania. Zadania równoległe mogą ruszyć
po spełnieniu zależności w trzeciej kolumnie. Pierwszą decyzję o zmianie
struktury podejmujemy po zadaniach 01–04.

| ID | Zadanie | Zależy od | Odpowiedzialny i wynik |
|---|---|---|---|
| 01 | Zapisać stan odniesienia PRISM i fizyki z czystego klonu GitHub. Odnotować niedostępne commity. | Dostęp do przypiętych źródeł | clickbytes. Lista ścieżek, wersji, kosztu i pominięć. |
| 02 | Wybrać najmniejszy rzeczywiście działający przypadek PRISM albo przygotować sprawdzalny przykład wejścia i wyjścia. | 01 | PRISM. Polecenie, dane i oczekiwany rezultat. |
| 03 | Sklasyfikować 14 odwołań PRISM według procedury 10.2. | 02 | PRISM i dostawcy. Karta każdej krawędzi, także nierozstrzygniętej. |
| 04 | Dokończyć pilot mass-confusion na aktualnej gałęzi, uwzględniając pracę lokalną. | 01 | mass-confusion i research-boilerplate. Porównanie HTML, PDF, znacznika wersji i testy CI. |
| 05 | Uzgodnić format wpisu o zależności wykonawczej. Sprawdzić poprawną i niepoprawną deklarację. | 03, 04 | clickbytes i research-boilerplate. Schemat z wersją i testami. |
| 06 | Obsłużyć inicjalizację wybranych ścieżek zagnieżdżonych oraz różne wersje dostawcy. | 05 | clickbytes. Test braku rekurencji bez końca i braku utraty lokalnych zmian. |
| 07 | Ukończyć fale B–E i opisać faktyczne cykle. | 05 | Właściciele 10 pozostałych repozytoriów. Pokrycie 63 z 63 albo zaktualizowany mianownik dla nowej migawki. |
| 08 | Sprawdzić narzędzia wspólne w drugim projekcie. Oddzielić konfigurację lokalną od współdzielonego kodu. | 04, 06 | research-boilerplate. Dwa projekty przechodzą te same testy zgodności. |
| 09 | Ocenić wspólny solver i status archiwalnych implementacji. | U02, U03, U05 | SEED, dessert i AVED. Decyzja o wykorzystaniu istniejącego właściciela albo osobnym repozytorium z uzasadnieniem. |
| 10 | Sprawdzić przypisanie ASAP, historie BABE i odwołanie LINKZ do omnithreads. | 07 | clickbytes i właściciele domen. Trzy osobne decyzje z konsekwencjami dla klonowania. |
| 11 | Uruchomić pierwsze gotowe X zgodnie z sekcją 11. | U02, U04, odpowiedni etap U05–U09, 06 | Uczestnicy eksperymentu. Wersjonowany protokół, kontrola i wynik. |
| 12 | Powtórzyć migrację i eksperymenty w pozostałych domenach. | 07, 08 oraz wynik pilota 11 | Właściciele programów. Raport dla każdej domeny i lista nierozstrzygniętych pytań. |
| 13 | Włączyć testy do CI i sprawdzić wycofanie wersji. | 06, 08 | clickbytes. Raport świeżego klonu, test negatywny i próbne odtworzenie poprzedniego zestawu. |
| 14 | Przeprowadzić niezależny odbiór i uaktualnić statusy. | 09, 10, 12, 13 | clickbytes. Raport U11 z wynikiem osobno dla każdego X oraz pozostałymi ograniczeniami. |

### Szablon decyzji o jednej zależności

```text
Konsument / commit / ścieżka w repozytorium
Dostawca / URL / commit gitlinka / wersja w laboratorium
Scenariusz i etap użycia
Dowód użycia w kodzie lub odwołanie do rekordu
Wynik z modułem / bez modułu / po przywróceniu
Wspólne dane, kod i kalibracja
Decyzja i uzasadnienie
Właściciel zmiany / konsumenci do ponownego sprawdzenia
Test odbioru / poprzednia wersja / sposób wycofania
```

## 13. Warunki odbioru całego planu

- [ ] Każdy projekt głównego zakresu ma jedną ścieżkę domenową. Wyjątki i wpisy poza zakresem są widoczne w raporcie.
- [ ] Każde odwołanie w badanej migawce ma właściciela i decyzję. Nierozstrzygnięte połączenia są jawnie wymienione i nie mogą uchodzić za zweryfikowane.
- [ ] Obowiązkowe zależności wykonawcze są acykliczne również po uwzględnieniu ścieżek zagnieżdżonych. Cytowania mogą być wzajemne.
- [ ] Pobranie pojedynczego projektu, domeny i całości działa w świeżym klonie. Powtórzenie nie zmienia zgodnych wersji. Brak uprawnień ma jednoznaczny komunikat.
- [ ] Aktualizacja chroni aktywne gałęzie, zmiany, pliki nieśledzone i rozbieżną historię. Próba odtworzenia poprzedniej wersji przeszła w osobnym klonie.
- [ ] Dla każdej migrowanej grupy plików istnieje test zgodności. Kopie archiwalne, kontrolne i pochodzące z szablonu oznaczono osobno.
- [ ] Każdy eksperyment ma protokół, niezależną kontrolę i zapis wyniku albo konkretną blokadę. Blokada nie zamyka U10.
- [ ] Raport końcowy podaje koszt przed i po migracji, pokrycie testów, przypadki pogorszenia wyników oraz wnioski ograniczone do zbadanych wersji.
- [ ] Wyniki odtworzone na wspólnych danych są odróżnione od niezależnych potwierdzeń. U11 kończy się dopiero po weryfikacji pochodzenia i kryteriów odbioru.
