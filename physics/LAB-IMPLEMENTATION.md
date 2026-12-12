# clickbytes Labs · raport wdrożenia z 12 grudnia 2026

[Current English profile guide](../lab/PROFILE-GUIDE.md)

Stan źródeł rodzica `f102215888f3ec8e2939b34ae440862398f358e3`. CLI,
deklaracje i wyniki powstały lokalnie. Podczas testów w czystych klonach
kopiowano lokalną wersję narzędzi do katalogu tymczasowego. Repozytoria
projektów pochodziły z GitHuba albo wskazanych lokalnych obiektów Git.
Nie zmieniono gitlinków ani nie opublikowano wydania.

## Jak uruchomić

Z katalogu głównego repozytorium można zastąpić `lab` poleceniem
`python scripts/lab_cli.py`. Wymagane są Python 3.11+ i Git. Narzędzie
inicjuje repozytoria. Nie instaluje pakietów, nie uruchamia automatycznie
obliczeń ani poleceń tekstowych z rejestru.

```powershell
lab profiles
lab get PRISM --profile r01 --dry-run
lab get PRISM --profile records
python physics/PRISM/workflow/run.py check
lab audit
lab research physics
lab research lab
```

W razie konfliktu lokalnej gałęzi z wersją nadrzędną profil zachowuje pracę
i kończy działanie z komunikatem. Do odtworzenia historycznego wyniku użyć
osobnego klonu. `lab update` przesuwa wyłącznie czyste kopie detached HEAD
w przód do wersji wskazanej przez indeks rodzica.

## I1–I3 · wyniki techniczne

| Profil lub kontrola | Co zweryfikowano |
|---|---|
| PRISM / graph | Graf planu bez zagnieżdżonych modułów. |
| PRISM / records | Jeden moduł pod ścieżką konsumenta. Zgodny raport, 16 rekordów, 15 kontroli. [Pilot](PRISM-PILOT.md). |
| PRISM / r01 | [Wszystkie cztery pliki](pilots/r01/README.md) zgodne bajtowo w dwóch kopiach. Wymagana historia z zamrożonym commitem, CPython 3.14.7 i NumPy 2.5.4. Model syntetyczny. |
| AVED / engine | Bez dessert testy zostały pominięte. Z przypiętą wersją przeszło 9 testów test_fastrun.py. Nie wykonano całego zestawu AVED. |
| dessert / validation | Brak upstream/seed wykryty. Z właściwą wersją audyt czysty. |
| MATTER / q0002 | W Ubuntu 24.04 pod WSL brak NOVA wykryty przez kontrolę wersji. Po dołączeniu właściwego commita test Q-0002 przeszedł. |
| model-context-language / examples | Po dołączeniu dostawcy zweryfikowano 9 stron i uruchomiono import modułu M0. |
| Renderer | [Porównanie](pilots/renderer/REPORT.md) oryginału i współdzielonego renderera. HTML, tekst i obrazy stron PDF zgodne w obrębie platformy. 8 stron na Windows oraz 16 w Linuksie z Pandocem. Drugi konsument był prototypem w tymczasowej kopii. |

[Deklaracje](../registry/lab-profiles.json) wiążą projekt i scenariusz
z wersją, plikiem dowodowym, historią i bezpośrednimi submodułami.
[Walidator](../scripts/lab_profiles.py) porównuje je z inwentarzem,
drzewem Git konsumenta, dostawcą i blokadą wersji PRISM. Podgląd bez
dostępnego projektu sprawdza deklarację. Drzewo konsumenta podlega kontroli
po pobraniu. W razie zmiany przypięcia wymagane jest zaktualizowanie dowodów.

Wykonano 18 testów CLI oraz 4 testy audytu. Próba odzyskania na SEED
sprawdziła zachowanie lokalnego pliku i gałęzi, przejście z poprzedniego
commita na przypięty, odmowę automatycznego cofnięcia i odtworzenie
identycznego drzewa po jawnym powrocie w kopii testowej.
[GitHub Actions](../.github/workflows/lab-profiles.yml) zawiera testy Windows
i Linux oraz pełną kontrolę na wywołanie ręczne. Sprawdzono składnię YAML.
Zdalny przebieg jeszcze się nie odbył.

## I4 · rozdzielenie kopii od zależności

[Raport](dependencies/REPORT.md) i [decyzje](dependencies/README.md)
obejmują 63 ścieżki. W 35 przypadkach wersje są równe, w 27 się różnią,
a LINKZ wskazuje jeden projekt poza zakresem. Zgodna nazwa repozytorium
nie wystarcza do zastąpienia przypiętej kopii wersją z domeny.

Wśród 70 osiągalnych par projekt–commit sprawdzono 69 drzew.
Nie stwierdzono cyklu na sprawdzonych commitach. Pozostawiono zewnętrzne
omnithreads, obie lokalne kopie BABE i bieżące umiejscowienie ASAP.
GitHub potwierdził obecność commita BABE `fe30eb20a5` na gałęzi
`research/atlas-orchestration`. Konsolidacja wymaga przeglądu 19 commitów.

## I5 · wspólne obliczenia oraz pochodzenie danych

**Właścicielem wspólnego fragmentu obliczeń pozostaje dessert.**
[Porównanie](pilots/solver/README.md) wykazało zgodność wyników trzech ścieżek
CPU dla badanego przypadku bez progów. Wspólne pochodzenie kodu ogranicza
niezależność tego porównania. Zachowano implementację historyczną SEED
i logikę progów AVED. Nie ma obecnie uzasadnienia dla osobnego SM-RGE.

**X09 przeszedł lokalną próbę jednego rekordu.** [Wynik](pilots/x09/README.md)
odtworzono w osobnym procesie. Zachowano 10 pól i wykryto cztery warianty
kontrolne. Dane rekordu przechodzą w kopercie JSON obok grafu. Do pełnej
oceny potrzeba dodatkowych rekordów, walidacji powiązań w odbiorniku
oraz testu właściwego transportu. Sam skrót protokołu nie dowodzi daty
jego zamrożenia. X01 ma wynik techniczny przygotowujący eksperyment.

## I6 · stan siedmiu domen

W osobnym klonie dla każdej domeny wykonano pobranie z lokalnych repozytoriów
i powtórzono je bez zmiany przypięć. Liczba wybranych projektów obejmuje
kontekst międzydomenowy. Nie sumować tej kolumny.

| Domena | Własne | Wybrane | Eksperymenty |
|---|---:|---:|---|
| physics | 13 | 23 | X01, X02, X03, X04, X07 |
| astrophysics | 3 | 3 | X03, X04 |
| computation | 5 | 23 | X02, X03, X04, X06, X08, X09 |
| origins | 9 | 9 | X05 |
| systems | 6 | 6 | X06, X07, X11, X12 |
| tooling | 8 | 8 | X08, X12 |
| lab | 2 | 5 | X09, X10 |

W osobnym przebiegu z GitHuba pobrano kolejno physics, PRISM i all.
Physics i PRISM wybrały te same 23 wersje. Dla all uzyskano 46 zgodnych
projektów. W osobnym świeżym klonie z GitHuba przeszło pobranie i powtórzenie
wszystkich siedmiu profili. Nie mierzono rzeczywistego transferu sieciowego.

[Stan X01–X12](../registry/experiment-readiness.json) ma jeden wpis preflight,
jeden pilot i dziesięć pozycji planowanych. Uruchomienie `lab research DOMENA`
pokazuje kolejne działanie dla każdego X. Pełny odbiór U11 pozostaje otwarty.

## Powtórzenie kontroli

Z katalogu physics, przy dostępnych wersjach w lokalnych repozytoriach
oraz zależnościach wskazanych w raportach poszczególnych pilotów:

```powershell
python -B -m unittest discover -s ../scripts -p "test_lab*.py"
python -B -m unittest discover -s dependencies
python -B dependencies/audit.py --check --history
python -B dependencies/replay.py
python -B verify_profile_inputs.py validation examples m0 q0002 engine
python -B pilots/r01/verify.py
python -B pilots/renderer/check.py
python -B pilots/solver/compare.py
python -B pilots/x09/verify.py
python -B verify_lab_checkout.py --isolated physics astrophysics computation origins systems tooling lab
python -B verify_lab_checkout.py --github physics PRISM all
python -B verify_lab_checkout.py --github PRISM:r01 PRISM:graph PRISM:records MATTER:q0002 AVED:engine dessert:validation model-context-language:examples
```
