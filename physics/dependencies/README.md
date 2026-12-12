# I4 · zależności przypięte przez konsumentów

Stan z 12 grudnia 2026 r. dla indeksu rodzica odpowiadającego rewizji
`f102215888f3ec8e2939b34ae440862398f358e3`. [Pełna tabela](REPORT.md) zawiera
odnośniki do kodu i dokumentacji na konkretnych commitach. [Rejestr JSON](inventory.json)
zawiera pełne identyfikatory wersji, ścieżki, adresy i źródła.

## Decyzje do wdrożenia przez właścicieli

| Przypadek | Decyzja | Dowód i warunek dalszej zmiany |
|---|---|---|
| ASAP | Zachować bieżącą ścieżkę `physics/ASAP` do czasu migracji. Jako docelową domenę proponuję astrophysics, z odwołaniem z physics. | [Główne pytanie](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/README.md#L3) dotyczy rekonstrukcji historii materii z widm galaktyk. Migrację poprzedzić testem obu zakresów pobierania i aktualizacją ścieżek konsumentów. |
| BABE | Jednym źródłem dla labu pozostaje `astrophysics/BABE`. Zachować kopię roboczą z physics. | W obu kopiach lokalny origin wskazuje clickbytes/BABE. Stan astrophysics `5b125bc0c0` jest o jeden commit za gitlinkiem `c7fbd185ea`. Stan physics `fe30eb20a5` ma 19 dodatkowych commitów względem gitlinka i 20 względem drugiej kopii. W drugą stronę różnica wynosi 0. Lokalna referencja `origin/research/atlas-orchestration` obejmuje te commity. Przed zmianami potwierdzić istnienie gałęzi na serwerze i przejrzeć 19 commitów. |
| omnithreads | Pozostawić poza głównym zakresem. Zachować gitlink LINKZ na potrzeby przyszłego adaptera. | [Rejestr LINKZ](https://github.com/clickbytes/LINKZ/blob/6bb4ebf0248f96c51084122420a3de337b0a9f01/integrations/registry.json#L14) podaje `proposed` i `runtime_required: false`. Kontrole planu i dokumentacji przeszły bez vendor/omnithreads. Do zmiany decyzji potrzebny jest scenariusz, który rzeczywiście wywołuje adapter. |

Audyt niczego nie przenosi i nie aktualizuje przypięć. Lokalny stan BABE
można ponownie porównać, uruchamiając w katalogu physics
`git -C BABE rev-list --left-right --count HEAD...5b125bc0c07e5284edc23965d15fd794762716e2`
oraz `git -C BABE rev-list --left-right --count HEAD...c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a`.

## Dwa grafy

1. **46 projektów, 63 bezpośrednie ścieżki.** Sprawdzono indeks rodzica,
   ścieżki i URL w `.gitmodules`, gitlinki z drzew commitów każdego konsumenta,
   mapę `lab-links.json` oraz 36 wpisów z dodatkowych manifestów w pięciu
   projektach. 35 wersji jest zgodnych z gitlinkiem w głównym indeksie.
   Dla 27 ścieżek konsument używa innej wersji, więc zastąpienie ich kopią
   domenową wymaga testu. Jeden cel leży poza zakresem.
2. **70 par projekt–commit i 97 odwołań po rozwinięciu wersji.**
   Przejrzano drzewa 69 par. Jedna para, omnithreads przy `0b27c0c0`,
   leży poza rejestrem i jej drzewa nie sprawdzono. W odczytanej części
   nie wykryto cyklu wersji. Cykl nazw Objectivity ↔ time-matters kończy się
   historycznie na time-matters `7dbacb507d`, który nie ma gitlinków.
   Główna kopia time-matters `d5a13735bb` wskazuje Objectivity `4c276f5e0f`,
   a ten commit wskazuje wcześniejsze time-matters `7dbacb507d`.

## Co rzeczywiście uruchomiono

W tymczasowych kopiach przypiętych wersji bez inicjalizacji submodułów
uruchomiono pięć kontroli. Każda zakończyła się kodem 0 i pozostawiła
czysty katalog. Zastosowanie testu ogranicza się do podanego scenariusza.

| Projekt | Kontrola | Wynik |
|---|---|---|
| ASAP | `node tools/check-submodules.mjs` | 16 ścieżek, adresów i SHA zgodnych z indeksem |
| FRACTALS | `python graph_task.py --list-ready` | Gotowy pakiet P00.01.1.spec. Brak ukończonych zadań w tym widoku. |
| SEED-G | `python tools/check_integrations.py` | Manifest i oba gitlinki zgodne |
| LINKZ | `python tools/check_plan.py` | 241 węzłów, 36 zadań i 9 bramek |
| LINKZ | `python tools/check_docs.py` | 136 odnośników, 19 plików SVG i 106 identyfikatorów HTML |

Osobny [pilot PRISM](../PRISM-PILOT.md) potwierdził potrzebę
research-boilerplate dla raportu. Pozostałe oznaczenia mają zakres statyczny.
42 odwołania opisano jako materiały źródłowe, 13 jako kontekst PRISM poza
kontrolą grafu i raportu, a 3 jako proponowane integracje LINKZ. Ich rola
w innych scenariuszach pozostaje do weryfikacji. Nie usuwamy żadnego gitlinka.

Ponowna weryfikacja czterech zależności wykonawczych w izolowanych kopiach
objęła próby bez modułu oraz po dołączeniu wskazanej wersji. Uruchom
`python -B verify_profile_inputs.py validation examples q0002 engine` w physics.
Q-0002 na Windows wymaga WSL z Ubuntu-24.04, Git i GCC.

| Zależność | Wynik bez modułu i po jego dołączeniu |
|---|---|
| AVED → dessert | Pytest pominął moduł testowy i zwrócił kod 5. Z wersją `4e3de7d7e1` przeszło 9 testów test_fastrun.py. |
| dessert → SEED | Audyt zgłosił pustą ścieżkę. Po dołączeniu `b99c7def53` audyt był czysty. |
| MATTER → NOVA | Niezgodność wersji z manifestem. Z NOVA `5e6eeb9bd3` Q-0002 przeszedł na Ubuntu x86-64 z GCC. |
| model-context-language → prompt-syntax-operators | Import client_pilot nie powiódł się. Po dołączeniu dostawcy sprawdzono 9 stron archiwalnych. Import w m0.py również przeszedł dopiero po dołączeniu modułu. Sprawdzono `--help`, bez wywołań modeli. |

## Odtwarzanie

W katalogu physics, z Git, Pythonem 3.11+ i Node.js dla ASAP, na pełnej
kopii 46 projektów z dostępnymi obiektami Git:

```powershell
python -B -m unittest discover -s dependencies
python -B dependencies/audit.py --check --history
python -B dependencies/replay.py
```

Polecenie `python -B dependencies/audit.py` odświeża oba raporty.
Brak wersji w zestawie przejrzanych commitów konsumentów oznacza `unknown`
i błąd weryfikacji. Po zmianie przypięcia sprawdzić źródła jeszcze raz
przed aktualizacją reguł. Porównanie historyczne jest diagnostyką dostępności
lokalnych obiektów. Nie pobiera brakujących drzew ani nie wykonuje kodu dostawców.
