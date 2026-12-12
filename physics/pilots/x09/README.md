# X09 · Lokalna próba wymiany rekordu

W próbie z 12 grudnia 2026 zachowano **10 z 10 porównywanych pól** rekordu
MATTER C-0003. LINKZ odtworzył wskazany korzeń danych. Wszystkie cztery
kontrole z [protokołu](PROTOCOL.md) przeszły. [Wynik](result.json) zawiera
wersje Git, SHA-256 protokołu i pliku wynikowego MATTER.

## Powtórzenie

W katalogu `physics` uruchomić `python -B pilots/x09/verify.py`. Potrzebne
są Git, Python 3.11 lub nowszy z `jsonschema` oraz Node.js. Pierwszą próbę
wykonano z Pythonem 3.14.7, jsonschema 4.26.0 i Node.js 24.19.0. Obiekty
Git wymienione w protokole muszą być dostępne w repozytorium rodzica i w
trzech sklonowanych projektach. Test działa lokalnie i porównuje wynik
z zachowaną próbą. Polecenie nie zmienia repozytoriów źródłowych.

## Co sprawdzono

1. Osobny odczyt danych bezpośrednio z Git stanowił punkt odniesienia.
2. Przypięty parser `research-boilerplate/tools/records.py` odczytał
   twierdzenie i tytuły założeń C-0001 oraz C-0002.
3. [Adapter](verify.py) zbudował opis przypadku w formacie `model` oraz
   rekord `evidence`. Przeniósł także lokalny status rekordu, wersję NOVA
   i SHA-256 zapisanego wyniku. Te trzy pola są dodatkiem adaptera.
4. W procesie Node.js przypięty `LINKZ/prototype/engine.js` utworzył graf
   wsparcia przez `graphProjection`, prześledził pochodzenie przez
   `traceRoots` i ocenił wspólne źródło przez `assessLineage`. Adapter
   zwrócił graf wraz z treścią rekordu przez JSON. Odbiorca sprawdził
   trzy schematy oraz zgodność danych z punktem odniesienia.

| Zmiana kontrolna | Wynik |
|---|---|
| Usunięcie założenia C-0002 | Schemat nadal poprawny. Porównanie treści wykryło stratę. |
| Podstawienie innej rewizji źródła | Schemat nadal poprawny. Porównanie wykryło zmianę. |
| Usunięcie węzła dowodu | LINKZ zgłosił niepełne pochodzenie. |
| Drugi raport oparty na tym samym wyniku | LINKZ wskazał jeden wspólny korzeń. |

## Decyzja i ograniczenia

Wymiana wymaga zachowania pełnej treści obok grafu wsparcia i porównania
z oczekiwanym źródłem. Sama walidacja kształtu JSON przepuściła dwa
uszkodzone przypadki. Korzeń oznacza tu plik z wynikiem obliczeń. Badanie
nie dowodzi niezależności źródeł poniżej tego poziomu.

Jest to adapter do jednego rekordu z użyciem prototypu LINKZ. Pakiet
przenosi kontekst osobno, poza grafem. Nie sprawdzono pełnego importu
i eksportu między działającymi systemami, integralności w sieci ani
poprawności pierwotnych obliczeń MATTER. Przed zamknięciem X09 potrzeba
osobnego odtworzenia przez weryfikatora oraz prób na kolejnych rodzajach
rekordów, w tym na rekordach wycofanych i wieloźródłowych.
