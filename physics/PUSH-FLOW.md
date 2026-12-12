# Publikacja clickbytes Labs

Stan sprawdzony 12 grudnia 2026. **Dwa niezależne PR-y teraz, opcjonalny
trzeci po wydaniu mass-confusion.** Pierwszy PR można opublikować bez
zmiany żadnego gitlinka. Drugi dotyczy wyłącznie renderera. Trzeci służy
przyjęciu wydanej wersji przez laboratorium.

```mermaid
flowchart TD
  S["Odśwież origin i sprawdź tożsamość w obu repozytoriach"] --> G{"repo-check PASS?"}
  G -->|MISMATCH| M["Stop przed commitem i pushem"]
  G -->|REVIEW| V["Wyjaśnij brak potwierdzenia konta lub autora"]
  V --> S
  G -->|PASS| A["A · clickbytes/clickbytes z origin/main"]
  G -->|PASS| B["B · mass-confusion z origin/version/0.1"]
  A --> A1["Osobna kopia · wyłącznie pliki z listy A"]
  A1 --> A2{"Testy i audyt poprawne? Zero zmian gitlinków?"}
  A2 -->|nie| A1
  A2 -->|tak| A3["Push feat/lab-profiles · PR do main"]
  A3 --> A4["CI Windows i Linux · kontrola zmian · merge"]
  B --> B1["Osobna kopia · nałóż patch 3 plików"]
  B1 --> B2{"Walidacja, testy i zgodność wydruków?"}
  B2 -->|nie| B1
  B2 -->|tak| B3["Push research/shared-renderer · PR do version/0.1"]
  B3 --> B4["Po CI i akceptacji połącz z version/0.1"]
  B4 --> B5["PR nr 8 do main · tylko autor decyduje o wydaniu"]
  B5 --> C{"Czy nowa wersja jest wydana i dostępna?"}
  C -->|nie| H["Zostaw obecny gitlink laboratorium"]
  C -->|tak| C1["C · osobny PR aktualizujący wersję w laboratorium"]
  A4 --> C1
  C1 --> C2["Odśwież mapy i zweryfikuj profile w czystym klonie"]
  C2 --> C3{"Zgodność wyników i historii?"}
  C3 -->|nie| H
  C3 -->|tak| F["Merge PR C · kontrola pełnego zakresu"]
  A4 --> T["Uruchom ręcznie pełny workflow Lab profiles"]
  classDef stop fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d
  classDef wait fill:#fef3c7,stroke:#b45309,color:#78350f
  classDef ok fill:#dcfce7,stroke:#15803d,color:#14532d
  class M stop
  class H,V,B5 wait
  class A4,F ok
```

## Sprawdzone punkty startowe

| Repozytorium | Baza na GitHubie | Stan lokalny | Decyzja |
|---|---|---|---|
| [clickbytes/clickbytes](https://github.com/clickbytes/clickbytes) | `main` · `f102215888f3ec8e2939b34ae440862398f358e3` | HEAD zgodny, pusty indeks zmian, 25 lokalnych różnic gitlinków | Czysta gałąź od origin/main. Brak otwartych PR-ów w chwili kontroli. |
| [mass-confusion](https://github.com/clickbytes/mass-confusion) | `version/0.1` · `59bc84de35a9c646997f0bd9f4d3a5ad689e907a` | 0 własnych commitów, 12 do pobrania. Lokalne zmiany poza rendererem. | Gałąź od aktualnej origin/version/0.1. Zachować pracę lokalną. |
| [PR nr 8](https://github.com/clickbytes/mass-confusion/pull/8) | `version/0.1` → `main` | Obecny main i gitlink rodzica wskazują `02534cb51fda9150e8c7dae99a30a82f09aadac7`. | PR wydawniczy pozostaje pod kontrolą autora. |

GitHub zgłosił dla obu baz `protected=false`. Stosujemy PR-y z uwagi na
zakres zmian, osobny etap wydania i weryfikację CI. Oba źródła używają HTTPS.
Kontrola poza piaskownicą potwierdziła autora oraz uwierzytelnienie transportu
Git przez GitHub CLI jako clickbytes. Powtórzyć w każdej kopii przeznaczonej
do publikacji przed utworzeniem commitów i przed zapisem na GitHubie.

## Przygotowanie bez naruszania bieżącej pracy

Pracować w dwóch nowych, nieistniejących wcześniej katalogach poza drzewem
głównego repozytorium. Dla każdej kopii sprawdzić bazę po pobraniu. Jeśli
zdalna gałąź się przesunęła, ponowić próbę na nowym tipie. Zachować autorstwo
z właściwego profilu. Nie przełączać konta ani nie zmieniać konfiguracji Git.

```powershell
rtk git fetch --no-recurse-submodules origin
rtk git status --short --branch
& "$env:USERPROFILE\.codex\scripts\repo-check.ps1"
```

### A · laboratorium

W świeżej kopii na bazie `origin/main` utworzyć gałąź
`feat/lab-profiles`. Skopiować tylko pliki z [listy A](push-files.txt)
z zachowaniem ścieżek względem głównego repozytorium. Dla `.gitignore`
przenieść wyłącznie dopisek `!/lab.cmd`. Jeżeli plik bazowy się zmienił,
nie zastępować go starszą kopią. Lista jest przeznaczona dla Git i obejmuje
również samą siebie oraz ten dokument.

```powershell
rtk git add --pathspec-from-file=physics/push-files.txt
rtk git diff --cached --check
rtk git diff --cached --stat
rtk git diff --cached --raw
rtk proxy python -B scripts/lab_cli.py audit
rtk proxy python -B scripts/lab_cli.py get SEED
rtk proxy python -B -m unittest discover -s scripts -p "test_lab*.py"
rtk proxy python -B -m unittest discover -s physics/dependencies
```

Sprawdzić cały diff. Każdy wpis z trybem `160000` w tym PR oznacza
konieczność korekty zakresu. Wykluczyć zmiany `scripts/status.py`, domenowych
`STATUS.md`, dodatkowe repozytoria, archiwa worktree, surowe dane oraz pliki
lokalnego środowiska. Nie używać zbiorczego dodawania ani rekurencyjnego push.

Po przeglądzie i potwierdzeniu tożsamości zapisać commit tylko z listy A.
Przed wysłaniem powtórzyć kontrolę i sprawdzić zakres względem bazy.

```powershell
rtk git diff --stat origin/main...HEAD
& "$env:USERPROFILE\.codex\scripts\repo-check.ps1"
rtk git push --recurse-submodules=no -u origin HEAD:refs/heads/feat/lab-profiles
rtk proxy gh pr create --repo clickbytes/clickbytes --base main --head feat/lab-profiles --title "Add pinned lab profiles, dependency audits and reproducibility pilots" --body "Add seven profiles and audit 63 direct submodule paths. Local checks covered all seven domains and 46 projects. X09 covers one record. The renderer migration is separate. See physics/LAB-IMPLEMENTATION.md."
```

Przed wywołaniem `gh` zaktualizować opis zgodnie z końcowym wynikiem prób. Kontrola PR
uruchamia zadanie profiles. Pełne zadanie full wymaga ręcznego uruchomienia
po dostępności workflow na domyślnej gałęzi.

### B · renderer

Z oryginalnego katalogu mass-confusion wyeksportować różnicę trzech plików
do nowego pliku poza repozytorium, korzystając z zapisu binarnego przez Git.
Przykład zakłada, że wybrano pustą ścieżkę pod katalogiem tymczasowym.

```powershell
rtk git diff --binary --output="$env:TEMP\lab-renderer.patch" HEAD -- .github/workflows/ci.yml docs/FRAMEWORK.md tools/render.py
```

W czystej kopii mass-confusion utworzyć `research/shared-renderer` od
`origin/version/0.1`. Zastosować patch. Zachować zmianę nagłówka CI
z nowszej gałęzi. Pominąć lokalną zmianę uprawnień `tools/hooks/pre-commit`.

```powershell
rtk git apply --check "$env:TEMP\lab-renderer.patch"
rtk git apply "$env:TEMP\lab-renderer.patch"
rtk git submodule update --init -- related/research-boilerplate
rtk proxy python -B build.py --check
rtk proxy python -B build.py --test
rtk proxy python -B tools/render.py build/paper.md
rtk git add -- .github/workflows/ci.yml docs/FRAMEWORK.md tools/render.py
rtk git diff --cached --check
rtk git diff --cached --stat
```

W próbie lokalnej patch nałożył się na `59bc84de`, a `build.py --check`
zaliczył 62 rekordy i 15 kontroli z ostrzeżeniem o Q-0008 w szablonie.
Patrz [porównanie renderera](pilots/renderer/REPORT.md). Poza trzema
wymienionymi plikami w tym PR nie powinno być żadnych zmian.

Po weryfikacji tożsamości i utworzeniu commita na gałęzi badawczej:

```powershell
rtk git diff --stat origin/version/0.1...HEAD
& "$env:USERPROFILE\.codex\scripts\repo-check.ps1"
rtk git push --recurse-submodules=no -u origin HEAD:refs/heads/research/shared-renderer
rtk proxy gh pr create --repo clickbytes/mass-confusion --base version/0.1 --head research/shared-renderer --title "Use the pinned research-boilerplate renderer" --body "Reuse the existing renderer gitlink and preserve the consumer stamp. HTML and PDF comparisons passed locally on Windows and Linux. No version or release change."
```

Po połączeniu PR B ponownie sprawdzić zakres i CI istniejącego PR nr 8.
Nie tworzyć ręcznie tagu ani nie łączyć automatycznie gałęzi wydania.

### C · przyjęcie nowej wersji po wydaniu

1. Upewnić się, że wydany commit istnieje na GitHubie i można go pobrać w nowym klonie.
2. Na nowej gałęzi rodzica zmienić wyłącznie gitlink `physics/mass-confusion` i powiązane dane.
3. W pełnym środowisku odświeżyć `scripts/lab_fetch.py refresh`, rejestr wersji
   i reguły `physics/dependencies/audit.py` dla nowego commita. Przejrzeć
   nowe ścieżki, udokumentować test publikacji i przeliczyć raporty.
4. Uruchomić `lab audit`, testy i weryfikację świeżego klonu. Sprawdzić
   różnice map przed wysłaniem osobnego PR. Nie nadpisywać wyników historycznych.
5. Jeśli zmiana powoduje regresję, wycofać gitlink i zgodny zestaw manifestów
   oddzielnym PR. Nie przepisywać historii zdalnych gałęzi.
