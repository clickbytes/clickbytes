# Plan uporządkowania lab i physics

Celem jest odtwarzalny checkout projektów i możliwość odzyskania wyników po usunięciu zbędnych worktree. Początkowy audyt obejmował 7 czystych kandydatów, 19 katalogów z ignorowanymi danymi i aktywne prace TRUTH. Wykonane sprzątanie usunęło te zatwierdzone wcześniej czyste/run/source worktree; pliki ignorowane zebrano w lokalnym archiwum. Aktualny stan wykonania i wyjątki zapisuje sekcja poniżej oraz `WORKTREE-GRAPH.json`. Nie należy traktować historycznych ścieżek jako nadal istniejących.

## Stan wykonania (2026-12-11)

- Zarchiwizowano i zweryfikowano SHA-256 dla 1 083 ignorowanych plików (162 911 544 bajty). Manifest: `physics/_worktree-archive-20261211/manifest.json`. Archiwum pozostaje lokalne.
- Usunięto 24 worktree z grup clean/runs/sources po weryfikacji kopii oraz czyste checkouty opisane w dzienniku wcześniejszego wykonania. Nie usuwano gałęzi.
- Inwentarz TRUTH ma cztery zarejestrowane worktree. Wszystkie są zmienione; dwa są na gałęziach `work/hwr-integration` i `work/hwr-source-capture`, dwa mają detached HEAD. Zostają zachowane do czasu osobnego przeglądu zmian i danych.
- PR #45 (`integration/projects-20261211`) dodaje osiem istniejących projektów jako submoduły. Poprzedni commit przeszedł CI `compile`; po dodaniu planu i grafu nowy przebieg jest w kolejce. PR jest otwarty i mergeable. Nie scalać bez osobnej dyspozycji.
- W czystym checkoutcie PR potwierdzono zgodność 43/43 ścieżek `domains.json` ↔ `.gitmodules` i odtworzono wszystkie 43 bezpośrednie submoduły do przypiętych SHA. Pełne `--recursive` wchodziło w powtarzające się, wielopoziomowe zależności; przy równoległych próbach pojawiła się blokada `.git/modules`, więc zatrzymałem klonowanie. Nie uznawać rekurencyjnego grafu zależności za zweryfikowany.
- PR #42 (`integration/lab-physics-20261211`) pozostaje osobnym wątkiem integracyjnym. Przed kolejną zmianą należy odświeżyć status obu PR i gałęzi bazowej.
- Root `D:/Git` ma niezapisane zmiany gitlinków oraz nowe katalogi projektów. Nie wolno ich nadpisywać przez checkout, reset ani czyszczenie. Repo bez opublikowanego celu (w tym MIDDLE-GROUND-FEVER, GLITCHES, big-unknown i lab/aipu) zachować lokalnie; nie tworzyć repozytoriów.

### Następne kroki i blokady

1. Dla każdego z czterech worktree TRUTH sporządzić osobny spis staged/unstaged/untracked/ignored oraz zweryfikować kopie. Nie usuwać ani nie publikować niekompletnych danych źródłowych.
2. Bezpiecznie zweryfikować pełny graf zależności rekurencyjnych, ograniczając powtórzenia repo/commitów i wykrywając cykle. Bez nieograniczonego `git submodule update --recursive`. PR pozostaje otwarty do przeglądu.
3. Uzgodnić rozbieżności dokumentacji i pinów (ALIGNMENT, CONCLUSIONS, AVED, SMASH, SEED/SEED-G/dessert) ze źródłami i autorami zmian. Nie przypinać automatycznie ruchomych gałęzi do ich najnowszego SHA.
4. Dopiero po przeglądzie właściciela można rozszerzyć listę usuwania. Dotychczasowe archiwum i SHA nie są zgodą na usunięcie żadnego z czterech aktywnych worktree.
5. Na końcu porównać wszystkie worktree-listy repozytoriów z inwentarzem, wykonać próbne odczytanie pliku z archiwum i opisać każdy pozostawiony katalog.

**Aktualny wynik:** sprzątanie historycznych worktree i PR integracyjny są wykonane; pełna spójność projektów nie jest jeszcze potwierdzona. Blokują ją cztery zmienione worktree TRUTH, niezapisany stan root `D:/Git` oraz przegląd zgodności dokumentacji i wszystkich zależności.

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

Sprawdź po jednym katalogu. Zidentyfikuj aktywnego użytkownika lub proces. Oddziel cache kompilacji od danych. Checkout PR #42 zostaw dostępny do końca weryfikacji integracji.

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

Porównaj domains.json, .gitmodules i gitlinki gałęzi integracyjnej. Potwierdź dostępność każdego SHA. Sprawdź kanoniczną ścieżkę time-will-tell oraz 11 zależności MIDDLE-GROUND-FEVER. Zachowaj projekty bez celu publikacji lokalnie.

Warunek zakończenia: Tabela projekt → ścieżka → URL → SHA → wynik. Osobno lista projektów lokalnych. Bez tworzenia repozytoriów.

### A · agent dokumentacji

Zakres: physics/ALIGNMENT.md, lab/CONCLUSIONS.md, AVED i PR #42.

Zweryfikuj wersję AVED, aktualny wynik porównania SMASH i status otwartych pytań. Porównaj opublikowane gałęzie SEED, SEED-G i dessert z wersjami przypiętymi w integracji.

Warunek zakończenia: Każda rozbieżność ma źródło i decyzję: świadome przypięcie, poprawka albo otwarte pytanie.

### V · integrator

Zakres: osobny checkout integracyjny.

Sprawdź aktualny stan PR #42 i CI. Odtwórz submoduły dla wybranego SHA w niezależnym checkoutcie. Wprowadź tylko uzgodnione poprawki. Przed commitem lub pushem wykonaj kontrolę tożsamości repozytorium.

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
