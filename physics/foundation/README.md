# Co robimy teraz, po co i jak to sprawdzić u siebie

*Stan na 2026-12-08, 20:40. Paczka: `inverse-ceremony.zip`. Wszystkie liczby poniżej da się odtworzyć skryptami z `scripts/` (sekcja 5).*

## 1. Po co

Pytanie główne (SEED, [`docs/seed-function.md`](https://github.com/clickbytes/SEED/blob/master/docs/seed-function.md) §1): czy około 33 stałych przyrody to wyjście krótkiego „kodera” z jednego ziarna i kilku praw, $O_k=F_k(\lambda;K)$?

Dzisiejsza robota odpowiada na pytanie wcześniejsze i prostsze: **gdzie w ogóle może leżeć taka odpowiedź?** Robimy to tak, że odwracamy kierunek. Nie wychodzimy od ziarna, tylko od pomiarów, i puszczamy je w górę do skali Plancka. Wtedy widać:

- które liczby da się w ogóle odczytać z góry;
- które z góry giną bezpowrotnie;
- gdzie mogą istnieć prawdziwe reguły (mosty) między liczbami, a gdzie zgodność jest tylko przypadkiem przy jednej energii.

To nie jest jeszcze odpowiedź, skąd biorą się wartości stałych. To mapa, która mówi, gdzie jej szukać i czego nie warto szukać.

## 2. Repozytoria i ich role

| Repo | Rola w tej pracy | Pliki, do których się odwołujemy |
| --- | --- | --- |
| [clickbytes/SEED](https://github.com/clickbytes/SEED) (`master`) | **koder**: ziarno + FOUNDATION → stałe | `docs/seed-function.md` (§1 problem odwrotny, §4 Zimmermann, §5 krytyczność Higgsa, §9 generator); `docs/foundation.md`; `experiments/2026-12-07-iter134/rge134.py` (solver RG, 3 pętle), `crit134.py`; `experiments/2026-12-07-iter164/short_distance.py` |
| [clickbytes/dessert](https://github.com/clickbytes/dessert) (`main`) | **dekoder**: pomiary → reszta $D$ przy $M_{Pl}$ | `STATUS.md`, `studies/P7-meter/` (top jako miernik, `run.py`, `REPORT.md`), `studies/P13-gauge-meter/` (na razie tylko w łatce), `tools/dessert.py` |
| [clickbytes/THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY) (`main`) | zmiany opisu; zmiana 5 = skala RG | `CONTRIBUTORS.md` (na razie tylko w łatce) |
| clickbytes/time-matters | HRCM; ograniczenia kroku sieci leżą wewnątrz pustyni | D1-098, D3 (Dicke) |
| clickbytes/time-will-tell | faza i losowość kwantowa | szkic w `patches/time-will-tell.zip` |
| clickbytes/AVED | planowane: co mieszka w pustyni | prompt startowy w `notes/CHANGES-2026-12-08.md` |

Jedno zdanie o zależności: **SEED koduje, dessert dekoduje, a mosty to sumy kontrolne**, które działają tylko wtedy, gdy nie zmieniają się z energią.

## 3. Co zrobiliśmy dziś (stan)

| Krok | Wynik | Gdzie |
| --- | --- | --- |
| Bateria mostów (52 testy, 20 000 kontroli losowych na rodzinę) | przeżywa tylko Gatto–Sartori–Tonin; Koide działa tylko na masach biegunowych; reszta pada albo jest look-elsewhere | `battery/` |
| Inwentarz 33 wejść | 22 niewyjaśnione, 1 most, 6 propozycji, 2 nietrafione, 2 jednostki | `notes/FOUNDATION-SEED-2026-12-08.md` |
| Iteracja 1: odwrócona ceremonia | biegu pięciu sprzężeń nie da się zgubić (uwarunkowanie 120); budżet $B=0.0019$ dessert to błąd $M_t$ przeniesiony w górę | `notes/ODWROCONA-CEREMONIA…` §1–4, `scripts/01_jacobian.py` |
| Iteracja 2: dryf mostów | mosty niezmiennicze tylko wśród stosunków mas o tych samych ładunkach i kątów mieszania (~13 liczb zapachu); operator wymiaru 6 ma wartość osobliwą $4\times10^{-34}$ | §Iteracja 2, `scripts/02_bridge_invariance.py` |
| Iteracja 3: przeszukanie zapachu | 630 kandydatów, 2 trafienia < 0.5%, przypadkiem oczekiwane 0.66, $P(\ge2)=0.14$; U(2) i Fritzsch wykluczone | §Iteracja 3, `scripts/03_flavour_scan.py` |

Trzy sektory, które z tego wychodzą:

1. **marginalne** ($g_1,g_2,g_3,y_t,\lambda_H$): czytelne w obie strony; mogą je ustalić tylko warunki w punkcie (FOUNDATION: $\lambda_H(M_{Pl})=0$, $\beta_\lambda=0$);
2. **zapach** (~13 liczb): jedyne miejsce na prawdziwe mosty; potrzebna symetria zapachu;
3. **istotne** ($m_H^2$, $\Lambda$): dostrajanie $10^{34}$ i $10^{123}$; **nieistotne** (wymiar ≥ 6): nie do odczytania z dołu.

## 4. Jak pracujemy (reguły, których się trzymamy)

Wszystkie trzy repozytoria mają te same zasady (SEED `docs/methodology.md`, dessert `RULES.md` i `FRAMEWORK.md`):

1. **Plan przed wynikiem.** Najpierw `PLAN.md` z kryterium sukcesu i liczbą prób, potem zamrożenie (`python tools/dessert.py freeze P13`, hash w repo), dopiero potem rachunek. Plan baterii mostów ma sha256 `5e22f886…eb4d4` (`battery/bridge_battery_PLAN.md`).
2. **Kontrole losowe.** Każdy most porównujemy z losowymi relacjami tej samej postaci. Trafienie bez kontroli niczego nie znaczy (iteracja 3: 2 trafienia przy 0.66 oczekiwanych).
3. **Look-elsewhere.** Liczymy całą przestrzeń, którą przeszukaliśmy, a nie tylko tę relację, która trafiła.
4. **Niezmienniczość RG.** Most, który trzyma się przy jednej skali, a dryfuje przy innych ($\mathcal L_\beta B\neq0$), nie jest kandydatem na generator.
5. **Poza próbą.** Liczy się przewidywanie liczby, której nie użyto do dopasowania, zapieczętowane przed nowym pomiarem (`tools/dessert.py seal`).
6. **Błędy przyznajemy w raporcie.** Na przykład test G12@μ12 był pusty z definicji; p dla GST spadło po przeszukaniu całej przestrzeni.
7. **Repo po angielsku, rozmowa po polsku.** Każda zmiana na osobnej gałęzi i przez pull request.

## 5. Jak przetestować lokalnie

Wymagania: Python 3.11+, numpy; dla testów repo także pytest i sympy.

### 5.1 Ułożenie folderów

```
work/
├── SEED/                 git clone https://github.com/clickbytes/SEED.git
├── dessert/              git clone https://github.com/clickbytes/dessert.git
├── THEORY-OF-OBJECTIVITY/
└── inverse-ceremony/     rozpakowany inverse-ceremony.zip
```

### 5.2 Repozytoria w obecnym stanie

PowerShell, tak jak w README SEED:

```powershell
cd work\SEED
python -m venv .venv
.venv\Scripts\python.exe -m pip install -e '.[dev,latex]'
.venv\Scripts\python.exe -m seed.cli validate
.venv\Scripts\python.exe -m pytest -q            # 117 testów, 2 pomijane bez GPU
.venv\Scripts\python.exe scripts\audit_docs.py

cd ..\dessert
python -m pytest -q
python tools\dessert.py check
python tools\dessert.py build
python studies\P7-meter\run.py                     # top jako miernik pustyni (kilka minut)
```

### 5.3 Dzisiejsze rachunki

```powershell
cd work\inverse-ceremony\scripts
python 01_jacobian.py --seed ..\..\SEED
python 02_bridge_invariance.py --seed ..\..\SEED
python 03_flavour_scan.py
```

Skrypty 01 i 02 importują solver `rge134.py` z SEED, więc nie ma tu drugiej kopii fizyki. Ścieżkę można też podać przez zmienną `SEED_REPO`.

Oczekiwane wyjście (sprawdzone 2026-12-08):

| Skrypt | Linia | Wartość |
| --- | --- | --- |
| 01 | `lambda(M_Pl)` | −0.01436 |
| 01 | `max \|Jd Ju - I\|` | ~1.5e−08 |
| 01 | wartości osobliwe | 38.17 3.207 2.352 0.656 0.318; cond 119.9; det 60.06 |
| 01 | `d lam(M_Pl)/d yt(m_t)` | −1.126; −0.0061 na GeV; 0.0018 przy σ(M_t) = 0.29 |
| 01 | quasi-punkt stały | $y_t(M_{Pl})$ 0.38 → 0.934, 1.0 → 1.219, 2.0 → 1.281 |
| 01 | wymiar 6 | 4.07e−34; cond ~9.4e+34 |
| 02 | b–τ przy $m_t$ / $10^{10}$ / $M_{Pl}$ | −0.0746 / −0.0209 / −0.0086 |
| 02 | Georgi–Jarlskog | −0.0662 / −0.0182 / −0.0072 |
| 03 | trafienia < 0.5% | 2 (c/t = V_ub, R = 0.9988; GST, R = 0.9983) |
| 03 | oczekiwane przypadkiem | 0.66; P(≥2) = 0.14 |
| 03 | U(2), Fritzsch | R = 0.475 i 1.091; V_cb ≥ 1.83× |

Jeśli liczba się nie zgadza, najpierw sprawdź, czy SEED jest na `master` z 2026-12-07 lub późniejszym i czy `rge134.py` się nie zmienił.

### 5.4 Bateria mostów

`battery/notebook.ipynb` to zapis rachunku baterii. Wynik jest w `bridge_battery_results.csv` (52 wiersze), raport w `bridge_battery_REPORT.md`. Notebook importuje `rge134.py` z SEED, więc w pierwszej komórce trzeba poprawić ścieżkę na swoją. Kontrole losowe mają ziarno 20261208, więc wynik jest powtarzalny.

### 5.5 Łatki czekające na wgranie

`patches/APPLY.md`: każda łatka na osobną gałąź przez `git am`:
- SEED §9 (generator świata kwantowego);
- ToO `CONTRIBUTORS.md`;
- dessert P13 (bieg sprzężeń cechowania jako drugi miernik);
- szkic time-will-tell jako gałąź `boilerplate`.

Łącznik GitHub w tej rozmowie miał tylko odczyt, dlatego są to łatki, a nie pull requesty.

**Proponowane miejsce na dzisiejsze skrypty i notatki:** SEED `experiments/2026-12-08-inverse-ceremony/` (kopia `scripts/` + `ODWROCONA-CEREMONIA` jako `REPORT.md`, po angielsku) oraz odnośnik w `docs/seed-function.md` jako §10. Mogę przygotować to jako czwartą łatkę.

## 6. Następne kroki

1. **Modularna symetria zapachu** (Feruglio 2017): jedna liczba zespolona τ ustala wiele mas i kątów. Policzyć, ile przewidywań zostaje po odjęciu parametrów, i porównać z kontrolami (ten sam test co w 03).
2. **Tekstury z 4 zerami** (Xing–Zhang): policzyć dokładnie liczbę przewidywań; obecny szacunek to zero.
3. **P13 w dessert:** drugi warunek $\partial F$; jeśli rząd wynosi 2, $D$ przestaje być jedną liczbą.
4. **Czynnik Bayesa** dla FOUNDATION ($F_1$, $F_2$) na obecnych $M_t$, $\alpha_s$, $M_H$ (`notes/ODWROCONA-CEREMONIA…` §6).
5. **Eichhorn i Held** (arXiv 1707.01107, 1803.04027) w pełnym tekście: czy ich punkt stały daje te same warunki co FOUNDATION.

## Na chłopski rozum

Chcemy wiedzieć, czy stałe przyrody da się wyliczyć z jednego ziarna. Dziś zamiast zgadywać ziarno puściliśmy pomiary pod górę i sprawdziliśmy, co dociera na szczyt. Pięć głównych sprzężeń dociera bez strat. Drobiazgi z samej góry są zamazane tak mocno, że z dołu nikt ich nie odczyta. Prawdziwe reguły typu „ta liczba wynika z tamtej” mogą istnieć tylko między masami podobnych cząstek, i na razie mamy jedną taką regułę. Wszystko da się odpalić u siebie trzema skryptami w kilka sekund. Wyniki mają się zgadzać z tabelą w sekcji 5.3, a jeśli się nie zgadzają, to znaczy, że któreś z nas się pomyliło.
