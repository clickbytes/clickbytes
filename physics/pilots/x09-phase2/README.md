# X09 · Próba zachowania pochodzenia trzech rekordów

**Decyzja projektowa.** Na tym etapie pozostawić adapter i przykłady w laboratorium.
Właścicielem mechanizmu wymiany w rejestrze pozostaje LINKZ. Warto rozważyć
wydzielenie PROVENANCE po wykazaniu niezależnej potrzeby u drugiego dostawcy
danych i w co najmniej dwóch faktycznych aplikacjach odbiorczych. Kolejny test
powinien objąć import przez publiczny interfejs, zmianę wersji, wycofanie
rekordu oraz dwa rzeczywiście różne źródła artefaktów.

## Wyniki

Porównano nagłówki MATTER C-0003, C-0004 i C-0005. Mają wspólny plik
wynikowy q0002 oraz założenia C-0001 i C-0002. Pochodzenie zostało sprawdzone
do poziomu pliku wynikowego. To trzy rekordy z jednego badania.

| Miara | Publiczny publisher LINKZ | Jawnie wypełniony Tube |
|---|---:|---:|
| Rekordy zgodne ze schematem Tube v2 | 3/3 | 3/3 |
| Symulowane dostarczenie do LAMB i MOSAIC | 3/3 | 3/3 |
| Zgodne pola na rekord w każdym dekoderze | 3/10 | 10/10 |
| Unikatowe identyfikatory, oczekiwano 3 | 1 | 3 |
| Różne korzenie, oczekiwano 1 | 3 | 1 |
| Wykryte mutacje po porównaniu z wzorcem | nie badano | 9/9 dla każdego dekodera |

W obu wariantach [kod nadawcy](deliver.cjs) wywołuje oryginalny silnik
`publish` i `simulate` do kroku 3. W pierwszym wariancie publisher przyjmuje
tytuł, nazwę projektu i ustawienia scenariusza. Zgodne pozostają tytuł,
komórka źródłowa i status. Metoda `makeTube` generuje własny stały
identyfikator, pochodzenie, założenia, odsyłacze i przykładowe korzenie.
Zgodnie z [opisem prototypu](https://github.com/clickbytes/LINKZ/blob/6bb4ebf0248f96c51084122420a3de337b0a9f01/prototype/README.md)
jest to symulator syntetyczny bez funkcji ogólnego importu.

W drugim wariancie adapter przed symulacją wypełnia strukturę w pamięci
wartościami z dokumentów odczytanych parserem research-boilerplate.
Odbiorcy [Python](receiver.py) i [JavaScript](receiver.cjs) dostają wyłącznie
Tube oraz ocenę statusu z symulacji. Obie implementacje są oddzielnymi
procesami napisanymi w ramach tej próby przez jednego autora. Odrębny
komparator porównuje wynik każdego z nich z [ręcznie zapisanym wzorcem](fixture.json).
Usunięcie założenia, podmiana rewizji i podmiana korzenia dla każdego
rekordu przechodzą walidację schematu. Rozbieżności ujawnia porównanie pól.

## Powtórzenie

Z katalogu `physics` uruchomić `python -B pilots/x09-phase2/verify.py`.
Użyto Python 3.14.7 z jsonschema 4.26.0, Git i Node.js 24.19.0. Potrzebne są
lokalne rewizje MATTER, LINKZ oraz research-boilerplate wskazane we wzorcu.
Skrypt porównuje sumy kontrolne [protokołu](PROTOCOL.md) i wzorca ustalonych
przed próbą, a potem sprawdza zgodność z [zachowanym wynikiem](result.json).
Kod wyjścia 0 oznacza odtworzenie całego wyniku, łącznie z wynikiem ujemnym
dla publishera. Nie oznacza akceptacji X09.

Nie uruchomiono usług LAMB, MOSAIC ani NICEIL. Odbiorcy odczytali stan
symulacji. Nie badano sieci, podpisów, trwałego magazynu, pełnych treści
twierdzeń ani niezależnej oceny naukowej. Projektów źródłowych nie zmieniono.
