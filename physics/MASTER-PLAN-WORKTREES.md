# Plan uporządkowania lab i physics

## Priorytety przeglądu zależne od ryzyka

Migawka macierzy w `WORKTREE-GRAPH.json` obejmuje wszystkie 47 zarejestrowanych submodułów, także repozytoria z innych domen, bo są częścią tego samego checkoutu nadrzędnego. Źródłem szczegółów pinów i stanu checkoutów jest `_work/audits/submodule-pin-audit.json` (stan z 2026-12-11, root SHA zapisany w polu `workspace_risk_policy.source_root_head`). Ta klasyfikacja jest kolejką audytu, a nie zgodą na zmianę historii ani gitlinków.

| Poziom | Liczba | Kryterium | Wymagany przegląd |
| --- | ---: | --- | --- |
| D1 | 20 | Czysty checkout zgodny z pinem rodzica | Zachować jako punkt odniesienia; sprawdzić tylko, gdy zmieni się pin lub zależność. |
| D2 | 20 | Czysty checkout, ale HEAD różni się od pinu rodzica | Ustalić, czy pin jest nieaktualny, czy checkout pomocniczy; porównać commit i historię przed aktualizacją. |
| D3 | 4 | Lokalnie zmieniony checkout albo gałąź wyprzedzająca default branch | Zabezpieczyć diff; przejrzeć pliki, autorstwo, historię, CI i stan PR. Gałąź SEED `master` pozostaje poprawnym wyjątkiem. |
| D4 | 3 | Ponad 20 wpisów statusu w checkoutcie | Inwentaryzacja plik po pliku, oddzielenie staged/unstaged/untracked, potwierdzenie kopii i provenance; bez merge, resetu ani czyszczenia do czasu ręcznej decyzji. |

Suma i przypisania repozytoriów są zapisane w `workspace_risk_summary` i `workspace_risk_matrix` w grafie JSON. Repozytorium z kilkoma przesłankami dostaje najwyższy poziom. Bieżące D4 obejmuje TRUTH (130 wpisów: 0 staged, 11 zmienionych tracked, 119 untracked), recurrent-abiogenesis-supplement (206: 0, 15, 191) i UUL (58: 0, 11, 47). Wykaz ścieżek z `git status --porcelain` znajduje się wyłącznie lokalnie w `_work/audits/d4-file-inventory.json`; graf zawiera tylko zagregowany podział. D3 obejmuje checkouty z lokalnym stanem lub gałęzią ahead; sprawdź dokładny powód per ścieżka w macierzy.

### Kolejność wykonania

1. D4: zabezpieczyć i rozdzielić lokalne prace, następnie przeglądać zawartość bez zmian historii.
2. D3: przeprowadzić audyt gałęzi i plików; dla gałęzi ahead przygotować osobne decyzje PR/merge po CI.
3. D2: uzgodnić każdy gitlink z właścicielem i historią; aktualizować tylko potwierdzony commit.
4. D1: pozostawić bez zmian i wykorzystać jako stabilny punkt odniesienia.
5. Po każdej zatwierdzonej zmianie przebudować macierz, graf zależności i walidatory. Nie łączyć automatycznie hipotez ani implementacji referencyjnych.

Graf jest migawką audytu. Odśwież go po zmianie checkoutów, pinów, gałęzi lub stanu lokalnego; nie interpretuj jego daty jako stanu bieżącego bez ponownego odczytu Git.

### Audyt gałęzi wyprzedzających default branch

Sprawdzono gałęzie bez PR wskazane w audycie pinów. Wyniki porównania i blokady są również zapisane w polu `unmerged_branch_reviews` grafu JSON. „Ahead/behind” odnosi się do default branch; w repozytorium SEED jest nim `master`.

| Repozytorium / gałąź | Ahead / behind | Kontrola scalania i pracy | Następny krok |
| --- | ---: | --- | --- |
| SEED `test-protocol-todo` | 1 / 9 | PR #198 scalony do `master` 2026-12-11; pusty plik pozostał pusty | Parent gitlink zaktualizowano do merge commit `d524159`; pusty plik nie jest wynikiem eksperymentu. |
| dessert `big-unknown` | 21 / 2 | Konflikty w 5 plikach rejestrowych/studium; 111 zmienionych ścieżek | Rozwiązać konflikty, przejrzeć dane i odtwarzalność przed PR. |
| mass-confusion `version/0.1` | 54 / 0 | Draft PR #8; konflikty rozwiązane merge commit z `main`; CI przechodzi | Nie scalać do `main`: `python research.py stat` pokazuje 0 zamkniętych iteracji, changelog nadal ma `Unreleased`, a gałąź jest w toku. |
| PRISM `research/R02-source-audit` | 9 / 4 | PR #1 scalony 2026-12-11; post-merge acceptance passed; kowariancja fizyczna nadal zablokowana | Zachować jawny stan BLOCKED do czasu dostępności danych wejściowych dla fizycznej kowariancji. |
| recurrent-abiogenesis-supplement `version/v0.3` | 8 / 9 | Konflikty `AGENTS.md` i `CLAUDE.md`; 238 ścieżek; checkout ma 206 lokalnych zmian; CI HEAD przeszedł | Oddzielić i zachować pracę lokalną; domknąć kryteria naukowe/release przed scaleniem. |
| fate-of-carbon `research/supplement-review` | 2 / 20 | Konflikty w 5 plikach; lokalne narzędzia nie należą do branch CI; CI HEAD przeszedł | Zachować prerejestrację, sprawdzić konflikty i lokalne narzędzia osobno. |

W chwili pierwszego audytu nie było PR dla żadnej gałęzi; później SEED scalono jako PR #198, PRISM jako PR #1, a mass-confusion otrzymał draft PR #8. Pozostałe trzy nadal nie mają PR. Czysty merge-preview nie jest sam w sobie akceptacją naukową; preview oparty na nieaktualnym default ref jest nieważny i trzeba go wykonać ponownie. Nie publikuj lokalnych, niezatwierdzonych plików w ramach PR z istniejącego branch-head.

Celem jest odtwarzalny checkout projektów i możliwość odzyskania wyników po usunięciu zbędnych worktree. Początkowy audyt obejmował 7 czystych kandydatów, 19 katalogów z ignorowanymi danymi i aktywne prace TRUTH. Wykonane sprzątanie usunęło te zatwierdzone wcześniej czyste/run/source worktree; pliki ignorowane zebrano w lokalnym archiwum. Aktualny stan wykonania i wyjątki zapisuje sekcja poniżej oraz `WORKTREE-GRAPH.json`. Nie należy traktować historycznych ścieżek jako nadal istniejących.

## Stan wykonania (2026-12-11, odświeżono po merge)

- PR #45 i PR #42 mają stan `MERGED`; ostatni test stanu PR: #45 scalony 18:33:55 UTC, #42 scalony 18:34:48 UTC. Nie ma już otwartych integracyjnych PR-ów do tych zmian.
- Główny rejestr obejmuje 47 zainicjalizowanych submodułów, a `domains.json` i `.gitmodules` przechodzą walidację. Bazowa migawka pinów w `_work/audits/submodule-pin-audit.json` (root `ec9962e`) wykazała 27 różnic gitlinków i 6 dirty checkoutów. Po scaleniu SEED #198 i PRISM #1 oraz zaktualizowaniu ich gitlinków bieżąca macierz zawiera 25 różnic pinów, 6 dirty checkoutów oraz 20/20/4/3 repozytoriów na poziomach D1/D2/D3/D4.
- Cztery nadal otwarte gałęzie ahead: dessert ma 21 commitów, mass-confusion 54 (draft PR #8; CI przechodzi), supplement 8, fate-of-carbon 2. Trzy mają lokalne zmiany plików. Supplement obejmuje 238 zmienionych ścieżek i ponad 452 tys. dodanych linii, dlatego wymaga osobnego przeglądu.
- Izolowany worktree przeglądu mass-confusion `_work/mass-confusion-review-20261211` jest na merge commit `59bc84d`; ma trzy zagnieżdżone submoduły i przeszedł `build.py --check`, `build.py --test` oraz GitHub CI na Ubuntu i Windows. Pozostaje zarejestrowany, ponieważ Git nie usuwa worktree z aktywnymi submodułami; jedyna różnica statusu to tryb wykonywania `tools/hooks/pre-commit` na Windows.
- Zarchiwizowano i zweryfikowano SHA-256 dla 1 083 ignorowanych plików (162 911 544 bajty). Manifest: `physics/_worktree-archive-20261211/manifest.json`. Archiwum pozostaje lokalne.
- Historyczne 24 clean/run/source worktree TRUTH oraz dwa dodatkowe checkouty zostały usunięte z pierwotnych ścieżek; gałęzi nie usuwano. Trzy aktywne drzewa TRUTH przeniesiono jako worktree pod `_work/physics/TRUTH/`; kanoniczne `physics/TRUTH` pozostało na miejscu.
- Aktualny `git worktree list` TRUTH pokazuje cztery worktree: `physics/TRUTH` (130 zmian statusu: 1 staged, 10 unstaged, 119 untracked), `_work/physics/TRUTH/TRUTH-astro` (13: 1/2/10), `_work/physics/TRUTH/truth-hwr-sources` (111: 55 staged, 7 unstaged, 56 untracked) oraz `_work/physics/TRUTH/truth-next-controls` (9 untracked). Wszystkie stany pozostają rozdzielone; nie scalać ich automatycznie.
- `truth-next-controls` zawiera 9 lokalnych plików P-0034 objętych ograniczeniami źródłowymi; nie publikować ani nie kopiować ich do zdalnego repo.
- Root `D:/Git` ma lokalne zmiany gitlinków i dane. Zachowuj je; nie używaj reset/checkout/clean do uzgodnienia pinów. `computation/aipu-fabric` jest lokalnym, świeżym checkoutem bez commita, jeszcze poza rejestrem publicznych submodułów.
- Dwie kontrolowane poprawki układu opublikowano: `adda358` przenosi workflow FRACTALS z `physics/fractsls` do `computation/FRACTALS-workflow` i poprawia właściciela `prompt-operators`; `1ff91c4` synchronizuje Master Graph; `eb8a67b` zapisuje raporty podobieństwa wątków. Wszystkie trzy są na zdalnym `main`.
- Po potwierdzeniu czystości i zawartości w default branch usunięto cztery tymczasowe worktree (`merge-lab-42`, `merge-published-dessert`, `merge-published-quasars`, `merge-published-seed`) bez kasowania branchy. Czysty niezależny klon integracyjny `b66b473` przeniesiono do `_archive/merged-integrations/integration-final`; dirty worktree audytu `8b6ab90` pozostał zachowany.

### Następne kroki i blokady

1. Dla sześciu branch-headów wyprzedzających default branch wykonać osobny przegląd, uruchomić wymagane CI i dopiero potem tworzyć PR-y; nie łączyć lokalnych dirty files z commitami branchy. Następnie sklasyfikować pozostałe 21 różnic pinu jako historyczne lub przypadkowe.
2. Dokończyć ograniczony audyt zależności rekurencyjnych: deduplikować pary repo/commit i wykrywać cykle, nie uruchamiać nieograniczonego `git submodule update --recursive`.
3. Rozstrzygnąć rozdzielone prace TRUTH przez przegląd wyników i provenance. Sama relokacja do `_work` jest wykonana; wybór kanonicznego wyniku pozostaje otwarty. P-0034 zostaje lokalne.
4. Uzgodnić rozbieżności dokumentacji i pinów ze źródłami oraz autorami zmian. Nie przypinać automatycznie ruchomych gałęzi do ich najnowszego SHA.
5. Po zwolnieniu blokady Windows przenieść dodatkowy klon `physics/BABE` do `_work/astrophysics/`; porównać go z kopią w `_work/physics/BABE` i zachować dodatkowy plik widoczny dla repo nadrzędnego.
6. Zweryfikować raporty hashów i referencji, oznaczyć scratch/output z retencją, a potem uzgodnić kolejne ścieżki i piny.

**Aktualny wynik:** integracyjne PR-y, SEED #198 i PRISM #1 zostały scalone; worktree TRUTH są sklasyfikowane i rozdzielone, a trzy błędne/niejednoznaczne ścieżki przeniesiono. Pełna spójność nadal nie jest potwierdzona: do rozstrzygnięcia pozostają 25 gitlinków, cztery gałęzie ahead, sześć dirty checkoutów, pełny graf zależności oraz lokalne dane i duplikaty.

## Graf wykonania

Każdy węzeł odpowiada jednemu zleceniu poniżej. Agent wykonuje jeden węzeł lub jeden katalog z jego zakresu. Pełne ścieżki względne i zależności odczyta z [WORKTREE-GRAPH.json](WORKTREE-GRAPH.json).

```mermaid
flowchart TD
  I["I · Inwentarz"]
  C["C · Czyste checkouty"]
  R["R · Kopie wyników"]
  S["S · Kopie źródeł"]
  H["H · Aktywne prace TRUTH"]
  P["P · Submoduły"]
  A["A · Zgodność ustaleń"]
  V["V · Integracja i testy"]
  Q["Q · Decyzja właściciela"]
  D["D · Usunięcie"]
  Z["Z · Kontrola końcowa"]
  I --> C
  I --> R
  I --> S
  I --> H
  I --> P
  I --> A
  H --> V
  P --> V
  A --> V
  C --> Q
  R --> Q
  S --> Q
  V --> Q
  Q --> D
  D --> Z
```

## Przekazanie pracy

Równolegle można czytać wspólne repozytorium. Zapis do wspólnego indeksu, referencji i rejestru worktree koordynuje jeden operator na repozytorium. Agent zwraca identyfikator zadania, ścieżkę, SHA, wynik, dowód i blokadę. Wynik z blokadą przekazuje dalej jako wyjątek. Pozostałe katalogi mogą przejść weryfikację.

### I · koordynator

Zakres: lab, physics i powiązane katalogi robocze.

Odśwież inwentarz. Grupuj po git-common-dir, także dla zagnieżdżonych repozytoriów i submodułów. Dla każdej ścieżki zapisz HEAD, gałąź, blokadę, status, ignorowane pliki i potwierdzony zdalny ref zawierający HEAD.

Warunek zakończenia: Każdy zarejestrowany worktree ma dokładnie jeden wpis. Nowe katalogi otrzymują osobny przydział.

### C · agent Git

Zakres: clean.

Sprawdź po jednym katalogu. Zidentyfikuj aktywnego użytkownika lub proces. Oddziel cache kompilacji od danych. PR #42 jest już scalony; nie zakładaj, że historyczne integration checkouty nadal istnieją.

Warunek zakończenia: Lista kandydatów zawiera SHA, dowód publikacji i spis wszystkiego, co zniknie.

### R · agent danych

Zakres: runs.

Dla jednego worktree policz bajty i SHA-256 każdego ignorowanego wyniku. Znajdź drugą kopię lub skopiuj do lokalnego archiwum poza usuwanym drzewem. Zachowaj ścieżki względne. Porównaj manifesty i wykonaj próbę odczytu.

Warunek zakończenia: Każdy wynik ma zweryfikowaną kopię. Zmienny lub nieczytelny plik blokuje tylko ten katalog.

### S · agent źródeł

Zakres: sources.

Zabezpiecz odpowiedzi P-0032 i P-0037 wraz z metadanymi. Powiąż pliki z protokołem i potwierdź zgodność bajtów lokalnej kopii.

Warunek zakończenia: Odtwarzalny lokalny zestaw z manifestem. Dane objęte ograniczeniami pozostają lokalne.

### H · agent TRUTH

Zakres: active.

Rozdziel prace astro, Gaia, integrację HWR i P-0034. Dla Gaia wyznacz zakończoną partię z jej producentem. Sprawdź wejścia weryfikatora package.json, pilot-input.json i pilot-propagation.json. Uruchom testy na dokładnym commicie.

Warunek zakończenia: Każda partia ma wynik testów i ref albo jawny brak wejścia. P-0034 ma lokalną kopię zgodną z zasadami źródła.

### P · agent submodułów

Zakres: canonical + local oraz domains.json.

Porównaj domains.json, .gitmodules i gitlinki aktualnego `main`. Potwierdź dostępność każdego SHA. Sprawdź kanoniczną ścieżkę time-will-tell oraz zależności MIDDLE-GROUND-FEVER. Zachowaj projekty bez celu publikacji lokalnie.

Warunek zakończenia: Tabela projekt → ścieżka → URL → SHA → wynik. Osobno lista projektów lokalnych. Bez tworzenia repozytoriów.

### A · agent dokumentacji

Zakres: physics/ALIGNMENT.md, lab/CONCLUSIONS.md, AVED i bieżące piny projektów.

Zweryfikuj wersję AVED, aktualny wynik porównania SMASH i status otwartych pytań. Porównaj opublikowane gałęzie SEED, SEED-G i dessert z wersjami przypiętymi w integracji.

Warunek zakończenia: Każda rozbieżność ma źródło i decyzję: świadome przypięcie, poprawka albo otwarte pytanie.

### V · integrator

Zakres: aktualny root `main` i osobne checkouty TRUTH; PR #45 i PR #42 są scalone.

Potwierdź stan zdalnego `main` i aktualne CI. Odtwórz 47 bezpośrednich submodułów dla wybranego SHA w niezależnym checkoutcie. Zgłoś ograniczenia rekurencyjnych zależności. Wprowadź tylko uzgodnione poprawki. Przed commitem lub pushem wykonaj kontrolę tożsamości repozytorium.

Warunek zakończenia: Raport dla dokładnego SHA z wynikiem checkoutu, testów i listą otwartych blokad.

### Q · koordynator

Zakres: wyłącznie lista kandydatów.

Zbierz wyniki per katalog. Przedstaw właścicielowi pełne ścieżki, odzyskiwalny SHA i miejsce kopii danych. Oznacz zachowaj, gotowy lub zablokowany.

Warunek zakończenia: Zatwierdzona imienna lista katalogów do usunięcia. Brak decyzji oznacza pozostawienie katalogu.

### D · jeden operator Git

Zakres: tylko zatwierdzone ścieżki.

Tuż przed operacją powtórz kontrolę HEAD, statusu, ignorowanych plików i kopii. Usuń przez git worktree remove z repozytorium właściciela. Przy odmowie Git lub zmianie stanu zatrzymaj ten element. Bez force, usuwania gałęzi i ręcznego kasowania katalogów.

Warunek zakończenia: Ponowny worktree list potwierdza zakres. Kanoniczne ścieżki i zachowane katalogi nadal działają.

### Z · koordynator

Zakres: lab i physics.

Porównaj rejestr z inwentarzem początkowym. Sprawdź submoduły oraz odtworzenie przykładowego wyniku z archiwum.

Warunek zakończenia: Raport końcowy podaje usunięte i zachowane ścieżki, przyczyny blokad, zdalne SHA i lokalizacje manifestów.
