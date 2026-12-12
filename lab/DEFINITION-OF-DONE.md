# Kiedy kończymy pracę w Labs

Propozycja do stosowania w kolejnych iteracjach · 12.12.2026

**Przed startem zapisz jeden rezultat, granicę zakresu i sposób odbioru. Po uzyskaniu
tego rezultatu zakończ iterację.** Nowe pytanie dostaje własny wpis. Do zamkniętej
decyzji wracamy po spełnieniu zapisanego warunku albo po odkryciu błędu w dowodach.

Celem pierwszej iteracji jest ustalenie, gdzie rozwijać sześć zgłoszonych pomysłów.
Kryterium odbioru to sześć uzasadnionych rekomendacji ze sprawdzonymi źródłami.
Liczba utworzonych repozytoriów może wynieść zero.

## Co dokładnie zamykamy

| Jednostka pracy | Co trzeba pokazać przy odbiorze | Co pozostaje osobną decyzją |
|---|---|---|
| Przegląd pomysłu | Pytanie, istniejący zakres, źródła z wersjami, gospodarz, decyzja i powód, pierwszy test z odniesieniem i kryterium odrzucenia, warunek powrotu. | Uruchomienie eksperymentu oraz zgoda na publikację. |
| Pilotaż | Ograniczony przypadek, wersje wejść, instrukcja powtórki, oczekiwane zachowanie, kontrole, wynik i ograniczenia. Druga osoba może powtórzyć próbę. | Uogólnienie na inne przypadki. |
| Eksperyment | Protokół zapisany przed pomiarem, niezależne odniesienie, poprawne kontrole, surowe wyniki, wniosek w zakresie próby i sprawdzone odtworzenie. | Niezależne potwierdzenie hipotezy innymi danymi. |
| Wydzielenie repozytorium | Uzgodniony zakres i właściciel, historia pochodzenia, przypięte wejścia, test w czystym klonie i działający przykład u odbiorcy. Zachowane starsze wyniki. | Wydanie wersji oraz osobna aktualizacja gitlinków konsumentów. |
| Odbiór całych Labs | Sprawdzenie [pełnej listy odbioru](../physics/GRAPH-FLOW-PLAN.md#13-warunki-odbioru-całego-planu), w tym niezależny audyt U11. | Kolejne programy badań. |

### Karta dla autora lub agenta

Skopiuj do zadania. Pierwsze pięć wierszy wypełnij przed rozpoczęciem.
Wskaż osobę lub projekt odpowiedzialny za odbiór. Gospodarz proponowany w przeglądzie
nie oznacza, że autor projektu zaakceptował nowe zobowiązanie.

```text
ID / rodzaj pracy / właściciel / kto odbiera
Jedno pytanie i jeden oczekiwany artefakt
Zakres / poza zakresem / limit prób lub kosztu
Źródła, wersje, założenia i niezależne odniesienie
Test odbioru / co obala tezę / kiedy przerwać
---
Artefakt, polecenie powtórki i rzeczywisty wynik
Kontrole, odstępstwa, ograniczenia i kto sprawdził
Decyzja / dowód / warunek ponownego otwarcia
```

**Status pracy** to otwarta, zablokowana albo odebrana. Przekroczony budżet,
brak dostępu i zepsuta kontrola wymagają zatrzymania próby, wskazania konkretnej
przeszkody i kroku wznowienia. Nie zaliczamy wtedy testu.

**Wynik badania** zapisujemy oddzielnie. Prawidłowo przeprowadzona próba może
wspierać hipotezę (`supports`), przeczyć jej (`refutes`) lub pozostawić sprawę
otwartą (`inconclusive`). Ten ostatni werdykt wymaga działających kontroli
i wskazania, czego dane nie rozróżniają. `failed` i `not-run` dokumentują przebieg
bez rozstrzygnięcia naukowego. Stosujemy istniejące [kontrakty eksperymentu](../contracts/experiment.schema.json)
i [wyniku](../contracts/result.schema.json). Zachowujemy również wyniki ujemne.

W badaniu ilościowym przed pomiarem zapisz podział danych według źródeł, jednostkę
oceny, tolerancję, minimalną korzyść i regułę niepewności. Jeżeli po obejrzeniu danych
zmienia się próg lub próba, rozpocznij nową wersję protokołu. Sam skrót pliku nie
dowodzi kolejności zdarzeń. Zachowaj historię wersji. Wyniki oparte na tym samym
źródle liczą się jako jedno źródło, nawet gdy zgodnie działają dwa programy.

## Kiedy wydzielić osobne badanie

```mermaid
flowchart TD
    Q[Jedno wspólne pytanie] --> A{Czy obecny projekt ma ten zakres?}
    A -->|Tak| R[retain · wskaż istniejącego gospodarza]
    A -->|Pozostaje odrębne pytanie| B{Czy istnieje odtwarzalna próba?}
    B -->|Nie| C[compare · zaplanuj test w obecnym projekcie]
    B -->|Tak| D{Czy odbiorcy potrzebują osobnego artefaktu?}
    D -->|Brak dowodu| C
    D -->|Tak| E{Czy wiadomo kto go utrzyma i jak go sprawdzić?}
    E -->|Jeszcze nie| C
    E -->|Tak| P[propose · przedstaw wniosek o wydzielenie]
    R --> F[Zapisz powód, źródła i warunek powrotu]
    C --> F
    P --> F
    F --> G{Czy wszystkie pozycje mają sprawdzone karty?}
    G -->|Tak| H[Zamknij przegląd]
    G -->|Nie| I[Zgłoś brak dla konkretnej karty]
```

Przy `propose` dołącz wniosek z granicą odpowiedzialności, wynikiem pilotażu,
odbiorcami, planem utrzymania i testem w czystym klonie. Dla tej serii plik
wniosku należy wskazać w źródle `clickbytes` pod `lab/reviews/proposals/` w wersji,
która już go zawiera. Decyzję o założeniu repozytorium podejmuje właściciel.

Cytowania zapisuj z wersją i ścieżką. Submoduł wprowadzaj, gdy eksperyment
rzeczywiście wymaga danego kodu lub danych. Wskaż stronę utrzymującą plik,
sprawdź brak cyklu zależności wykonawczych oraz koszt pobrania. Dwie zgodne
kopie mogą być zaplanowaną kontrolą. Nie usuwaj ich automatycznie.

## Pierwszy przegląd · sześć kandydatur

Zakres to wyłącznie [sześć kart](reviews/shared-research-v1.json) według
[wersji bazowej](https://github.com/clickbytes/clickbytes/tree/7b1367837417c72f2f0bf7ba5237a08f900b2d27).
Karty proponują testy. Do wykonania eksperymentu potrzebny jest jeszcze
zamrożony protokół z liczbowymi progami tam, gdzie mają zastosowanie.

| Kandydat | Rekomendacja | Proponowany gospodarz | Uzasadnienie |
|---|---|---|---|
| FOUNDATION | retain | SEED | Definicja istnieje w `docs/foundation.md`. Porównanie skal ma osobną [notatkę](../physics/JUNCTION.md). |
| INVARIANTS | retain | SPECIAL-THEORY-OF-OBJECTIVITY | Niezmienniki są w zakresie projektu. X02 może sprawdzić jeden przypadek z time-matters. |
| RESEARCH-COORDINATION | retain | LINKZ | Hipoteza H1 obejmuje już porównanie sposobów koordynacji. X10 dostarcza plan testu. |
| OBSERVABILITY | compare | GERG | X04 ma oddzielić sygnał od skutków instrumentu. Do wydzielenia potrzebny byłby przenośny test dla drugiego instrumentu. |
| PERSISTENCE | compare | FORMULA-OF-LIFE | X05 ma sprawdzić wartość wspólnej miary trwałości na rozłącznych seriach. |
| PROVENANCE | compare | LINKZ | [X09](../physics/pilots/x09/README.md) objął jeden rekord. Pozostaje test dwóch niezależnych czytników i docelowego transportu. |

### Jak sprawdzić odbiór

W katalogu głównym repozytorium w PowerShell uruchom poniższe polecenia.

```powershell
.\lab.cmd review
.\lab.cmd review PROVENANCE
.\lab.cmd review --verify-sources
.\lab.cmd audit
python -B -X utf8 -m unittest discover -s scripts -p "test_lab*.py"
```

Pierwsze polecenie sprawdza strukturę kart i powiązania z [rejestrem](../registry/integrations.json).
Drugie rozwija kartę. Trzecie wymaga lokalnej historii wersji bazowej
i przypiętych obiektów Git projektów źródłowych. Sprawdza istnienie plików
bez przełączania gałęzi. Dla tej serii oczekujemy **6/6 kart, 25 różnych plików,
3 retain, 3 compare, 0 propose**. Brak pliku lub karty kończy pełną kontrolę kodem
różnym od zera. Recenzent osobno ocenia, czy cytowane treści uzasadniają decyzję.
Wynik komendy nie zmienia [stanu eksperymentów](../registry/experiment-readiness.json)
ani [etapów U10 i U11](../registry/roadmap.json).

### Zapis odbioru · 12.12.2026

**Przegląd v1 zakończony.** Zebrano sześć rekomendacji. Trzy pytania zostają
u wskazanych gospodarzy, trzy wymagają porównania w obecnych projektach.
Żadna karta nie wykazała potrzeby założenia repozytorium na tym etapie.

- Codex sprawdził treść kart na podstawie materiałów z wersji bazowej.
  W tymczasowym klonie rodzica z lokalnymi zmianami włączono 18 projektów
  w przypiętych wersjach. Kontrola odnalazła 25 różnych plików Git, wliczając
  pliki rodzica. Stan gałęzi roboczych użytkownika nie był podstawą oceny.
- W klonie przeszło 26 testów CLI. Bez źródeł dało się odczytać karty,
  a pełna weryfikacja poprawnie zgłosiła brak. Usunięta karta, brak przypisania
  X02 i nieistniejący plik zakończyły sprawdzenie błędem w osobnych próbach.
- W głównym katalogu przeszły cztery testy zależności
  (`python -B -m unittest discover -s physics/dependencies`) i audyt siedmiu
  profili. Nie przeprowadzano niezależnej recenzji naukowej.
- Powrót do kandydatury wymaga nowej przesłanki z pola `reopen` lub korekty
  dowodu. Zachowaj v1 jako historię. Nowe pytania trafiają do kolejnego zakresu.
  Pierwszy proponowany następny test to porównanie dwóch czytników w X09.

**Przykład odbioru X09.** Polecenie `python -B physics/pilots/x09/verify.py`
wymaga narzędzi opisanych w [instrukcji](../physics/pilots/x09/README.md).
W próbie lokalnej MATTER C-0003 zachowano 10 pól i zaliczono cztery kontrole.
To wystarcza do odbioru tego pilotażu. Interoperacyjność innych rekordów
i implementacji pozostaje otwartym pytaniem.
