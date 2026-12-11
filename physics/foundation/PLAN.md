# PLAN.md — czego szukamy i jak poznamy, że to znaleźliśmy

*Utworzony 2026-12-08. Status: SZKIC do zamrożenia. Zgodnie z regułą 1 (README §4) kryteria poniżej mają zostać zamrożone (hash) PRZED rachunkiem danego kroku. Pola `TBD` uzupełniamy przed zamrożeniem, nie po wyniku.*

## 0. Pytanie główne

Czy ~33 stałych przyrody to wyjście krótkiego „kodera” z jednego ziarna i kilku praw: $O_k = F_k(\lambda; K)$ (SEED `docs/seed-function.md` §1)?

Konkretna zagadka, na której SEED się dziś opiera (SEED `README.md`, `docs/foundation.md`): **FOUNDATION** ($\lambda_H(M_{Pl})=0$ i $\beta_\lambda(M_{Pl})=0$) przewiduje krytyczną masę topa 170.97 ± 0.48 GeV, a zmierzona (172.57 ± 0.29) leży wyżej (T = 2.12). Przy pustej „pustyni” między topem a $M_{Pl}$ F1 nie jest spełnione. Jeśli FOUNDATION jest prawdziwe, pustynia musi dostarczyć $D\approx+0.010$ w $\lambda_H$ (5 budżetów). F2 nie jest spełnione w ogóle ($\beta_\lambda=+1.3\cdot10^{-4}$) i nie wiąże żadnej masy. Rozstrzygnąć mogą: skan progu par top (0.1 GeV), $\alpha_s$ do ±0.0001, pusta pustynia.

Pytanie robocze tej paczki (węższe): **gdzie taka odpowiedź może w ogóle leżeć?** Odpowiadamy odwracając kierunek: pomiary w górę do $M_{Pl}$ i sprawdzenie, co przeżywa.

## 1. Czego szukamy (konkretnie)

| # | Obiekt poszukiwań | Gdzie | Co liczy się jako trafienie |
| --- | --- | --- | --- |
| A | **Warunki w punkcie** ustalające 5 sprzężeń marginalnych ($g_1,g_2,g_3,y_t,\lambda_H$), np. $\lambda_H(M_{Pl})=0$, $\beta_\lambda=0$ (FOUNDATION) | sektor 1 | warunek, który z pomiarów daje wartość w granicach błędu $M_t$, $\alpha_s$, $M_H$ i jest preferowany czynnikiem Bayesa nad alternatywą |
| B | **Prawdziwy most** (relacja niezmiennicza względem RG) między liczbami zapachu | sektor 2 (~13 liczb) | relacja przechodzi korektę BH przy skali ustalonej z góry, ma $\lvert s\rvert$ poniżej mediany kontroli, i przewiduje liczbę nieużytą do dopasowania |
| C | **Symetria zapachu** dająca wiele mas i kątów z mało parametrów | sektor 2 | liczba przewidywań (obserwable − parametry) > 0 i trafienia powyżej losowych kontroli tej samej postaci |
| D | **Czy $D$ (reszta przy $M_{Pl}$) to jedna liczba** | dessert P13 | rząd drugiego warunku $\partial F$: 1 → $D$ jedna liczba, 2 → $D$ przestaje być jedną liczbą |

Czego NIE szukamy (już zamknięte, nie wracamy bez nowych danych): relacji w sektorze nieistotnym (wymiar ≥ 6, nieodczytywalne z dołu) ani w istotnym ($m_H^2$, $\Lambda$: dostrajanie $10^{34}$, $10^{123}$); mostów między masami o różnych ładunkach; U(2) i Fritzsch (wykluczone, iteracja 3).

## 2. Stan wyjściowy (punkt odniesienia, z README §3)

- Bateria 52 testów: przeżywa tylko Gatto–Sartori–Tonin (GST); Koide tylko na masach biegunowych.
- Iteracja 3: 2 trafienia < 0.5% przy 0.66 oczekiwanych, $P(\ge2)=0.14$ → **brak istotnego sygnału**. Domyślna hipoteza zerowa: „zapach to przypadek”.
- Inwentarz 33 wejść: 22 niewyjaśnione, 1 most, 6 propozycji, 2 nietrafione, 2 jednostki.

## 3. Kroki, kryteria sukcesu i porażki

Każdy krok: najpierw zamrożony plan (`TBD` → wartość), potem rachunek, potem raport w repo.

### Krok 0 — Reprodukcja (bramka)
- **Cel:** `scripts/01–03` dają wartości z tabeli README §5.3 na bieżącym SEED `master`.
- **Sukces:** wszystkie linie zgodne. **Porażka:** rozjazd → najpierw wyjaśnić (wersja SEED / `rge134.py`), reszty nie ruszamy.

### Krok 1 — Czynnik Bayesa dla FOUNDATION ($F_1$, $F_2$)  → szuka A
- **Dane:** obecne $M_t$, $\alpha_s$, $M_H$ (`notes/ODWROCONA-CEREMONIA…` §6).
- **Plan zamrożony:** priory `TBD`, próg „istotnie” `TBD` (np. $\ln B > 2.3$).
- **Sukces:** $B$ przekracza próg na korzyść jednego z $F_k$. **Porażka:** $B$ ~ 1 → dane nie rozstrzygają; zapisać, jaka dokładność $M_t$ by rozstrzygnęła (z $d\lambda/dy_t=-1.126$).

### Krok 2 — Modularna symetria zapachu (Feruglio 2017)  → szuka C
- **Rachunek:** policzyć przewidywania netto (obserwable − parametry swobodne) dla wybranych modeli z jednym $\tau$.
- **Kontrola:** ten sam test co `03_flavour_scan.py` (losowe struktury tej samej postaci, ziarno `TBD`), look-elsewhere liczony po całej przeszukanej przestrzeni.
- **Sukces:** ≥ 1 przewidywanie netto i $p<0.05$ po korekcie. **Porażka:** 0 przewidywań netto lub $p$ jak przy iteracji 3.

### Krok 3 — Tekstury z 4 zerami (Xing–Zhang)  → szuka C
- **Rachunek:** dokładna liczba przewidywań (szacunek obecny: zero).
- **Sukces:** liczba > 0 potwierdzona. **Porażka:** 0 → domknąć kierunek.

### Krok 4 — dessert P13 (bieg sprzężeń cechowania jako drugi miernik)  → szuka D
- **Prerekwizyt:** zastosować łatkę P13 (`patches/APPLY.md`), `freeze P13`.
- **Sukces/porażka:** rząd $\partial F$ = 2 (D nie jest jedną liczbą) albo = 1 (D jedna liczba); oba wyniki są informacją, nie porażką. Porażką jest tylko niejednoznaczność numeryczna (uwarunkowanie bez kontroli).

### Krok 5 — Eichhorn i Held (arXiv 1707.01107, 1803.04027), pełny tekst  → szuka A
- **Pytanie:** czy ich punkt stały daje te same warunki co FOUNDATION.
- **Sukces:** zgodność lub jawna różnica z podanym równaniem. Wynik: zgodny / niezgodny / niezdecydowany + powód.

### Krok 6 — Predykcja poza próbą (tylko jeśli którykolwiek z kroków 1–3 da kandydata)
- Zapieczętować liczbę przed nowym pomiarem (`tools/dessert.py seal`). Bez tego kandydat zostaje „obserwacją”, nie wynikiem.

## 4. Stałe reguły (z README §4)

Plan przed wynikiem · kontrole losowe tej samej postaci · look-elsewhere po całej przestrzeni · niezmienniczość RG ($\mathcal L_\beta B$) · przewidywanie poza próbą · błędy przyznajemy w raporcie · repo po angielsku, rozmowa po polsku, zmiany przez PR na osobnych gałęziach.

## 5. Warunek zakończenia całej linii

- **Pozytywny:** co najmniej jeden kandydat (A, B lub C) przeżywa kroki 1–3 oraz niezmienniczość RG i ma zapieczętowaną predykcję.
- **Negatywny (też wynik):** kroki 1–3 bez sygnału → raport „zapach i sprzężenia marginalne nie mają odczytywalnego generatora z tej metody”, z podaniem, jaka poprawa pomiaru lub jaka nowa klasa symetrii zmieniłaby werdykt.

## 6. Do uzgodnienia z Tobą przed zamrożeniem

1. Progi i priory (`TBD`) w krokach 1–2.
2. Kolejność: proponuję 0 → 1 → 5 → 2 → 3 → 4 (najtańsze i najbardziej rozstrzygające najpierw).
3. Gdzie to trzyma: ten plik w `physics/foundation/` czy też jako `experiments/2026-12-08-inverse-ceremony/PLAN.md` w SEED (README sugeruje czwartą łatkę).
