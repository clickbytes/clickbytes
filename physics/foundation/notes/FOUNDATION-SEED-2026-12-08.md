# FOUNDATION(SEED): puste pole, niezmienniczość i plan

Druga część rozmowy z 8 grudnia 2026 (od baterii testów mostów do iteracji FOUNDATION(SEED)). Pierwsza część jest w `PODSUMOWANIE-2026-12-08.md`.

## 1. Bateria testów mostów (policzona)

**Co zrobiono.** Plan zapieczętowany przed rachunkiem (`bridge_battery_PLAN.md`, sha256 `5e22f886…14eb4d4`). Trójpętlowy silnik biegu sprzężeń z SEED (iteracja 134, dane wejściowe z arXiv:1307.3536 przy 173,34 GeV) aż do M_Pl. Lekkie fermiony: jedna pętla powyżej 173 GeV, dwie pętle QCD i jedna QED poniżej, z danych PDG 2024 w SEED. 13 znanych mostów, trzy skale ustalone z góry, po 20 000 losowych relacji kontrolnych, poprawka Benjaminiego–Hochberga. Razem 52 testy.

**Wyniki.**
- 4 z 39 testów przy ustalonych skalach przechodzą poprawkę. **Jeden jest pusty z winy planu**: skala μ₁₂ była zdefiniowana jako miejsce, gdzie g₁ = g₂.
- Pozostałe trzy to jedna relacja przy trzech skalach: **Gatto–Sartori–Tonin**, √(m_d/m_s) = |V_us|, R = 0,9996, p ≈ 0,0003, bez zmiany przy biegu. Most znany (zera w macierzy mas). |V_us| = 0,2243 podano z pamięci.
- **Koide (leptony):** masy biegunowe Q = 0,6666645 (2/3 = 0,6666667); masy biegnące odchylone o 0,18% przy każdej skali.
- Siły się nie spotykają; b–τ i Georgi–Jarlskog zawodzą przy skali unifikacji; Pendleton–Ross nie zachodzi (y_t²/g₃² ≈ 2,8–3 razy 2/9).
- **Ostrzeżenie:** 26% losowych stosunków sprzężeń przecina 1 *gdzieś* między 173 GeV a M_Pl. „Zachodzi przy jakiejś skali” to słaby dowód.

**Wniosek.** Nic nowego. Metoda odróżnia prawdziwy most od zbiegu liczb. Mosty, które w samym Modelu Standardowym zawodzą, są kandydatami na drugi miernik pustyni (dessert P13).

Pliki: `bridge_battery_REPORT.md`, `bridge_battery_results.csv`, `bridge_battery_PLAN.md`.

## 2. Relatywizm, obiektywizm i SEED na jednym wykresie

- **Oś pozioma:** ile zmian opisu teoria uznaje za „tylko opis” (z ToO: współrzędne → skala → zegar → etykiety → jednostki). Einstein to jedna zmiana, ToO wszystkie pięć.
- **Oś pionowa:** ile liczb trzeba podać z zewnątrz (z SEED: 28, z kosmologią 33).
- Newton usunięty z wykresu, bo pytanie zaczyna się od relatywizmu. Poprawka: Newton jest bliski intuicji, ale to ilościowa, dokładnie sprawdzona teoria, nie „model percepcji”.
- **Wniosek:** w poziomie przeszliśmy całą drogę (od Einsteina do ToO), w pionie prawie nic: wszystkie teorie potrzebują około 30 liczb. Puste pole to luka w pionie.
- Pierwsza wersja miała puste pole jako kwadrat. To był ozdobnik bez fizycznego uzasadnienia. Cel to **punkt** (pięć zmian opisu, jedna liczba).

## 3. Najbardziej realistyczna reprezentacja: inwentarz

Każde z 33 wejść SEED jako osobne pole, pokolorowane według stanu wiedzy:

| Status | Ile | Które |
|---|---:|---|
| nic go nie wiąże (właściwe puste pole) | 22 | α, sin²θ_W, m_e, m_μ, m_u, m_d, m_s, m_c, m_b, m_t, trzy parametry mieszania kwarków (θ₂₃, θ₁₃, δ), cztery parametry mieszania neutrin, 5 kosmologicznych |
| most przetrwał test | 1 | kąt Cabibbo (Gatto–Sartori–Tonin) |
| propozycja czeka na test | 6 | m_H (FOUNDATION, top 2,1σ od wartości krytycznej), m_τ (Koide, 0,9σ, bez mechanizmu), θ_QCD (aksjon), m₁, m₂, m₃ (E15 przy pustej pustyni) |
| most lub propozycja zawodzi | 2 | α_s (siły nie spotykają się, 77σ), Λ (wersja globalna ToO daje znak przeciwny do obserwowanego) |
| jednostka, nie liczba natury | 2 | v, G |

Zastrzeżenia: nie wiadomo, które pięć wejść kosmologicznych liczy SEED. Wybór v jako jednostki jest umowny.

## 4. Lekcja z historii przewidzianych odkryć

**Pięć wzorców:**
1. reszta w zaufanym prawie, więc brakujący obiekt: Neptun (1846), neutrino (1930 → 1956);
2. luka we wzorze: gal, skand, german (Mendelejew), Ω⁻ (1962 → 1964);
3. spójność matematyki: kwark powabny, W i Z, Higgs, trzecia generacja;
4. matematyka brana dosłownie: pozyton, fale grawitacyjne, ugięcie światła, mikrofalowe tło, kondensat Bosego–Einsteina;
5. zbieg liczb, który okazał się strukturą (rzadko): Balmer → Bohr, monstrous moonshine.

**Wspólny mianownik: niezmienniczość.** Każde udane przewidywanie wynikało z założenia, że coś się nie zmienia (prawo grawitacji, zachowanie energii, symetria). Brakujący obiekt był tym, czego ta niezmienność wymagała. Porażki (eter, Wulkan, supersymetria przy LHC) brały się z błędnej albo przybliżonej niezmienniczości. To obserwacja Noether, Wignera i Weyla, nie nasza.

**Neptun czy Wulkan.** Reszta może oznaczać brakujący obiekt albo złe prawo. Pustynia jest w tej sytuacji: D ≈ +0,010 to albo mieszkaniec (Neptun), albo błędne FOUNDATION (Wulkan). Potrzebny jest pomiar, który rozróżnia oba warianty: kandydat do tabeli decyzji w AVED.

**Pytanie dla ToO:** czy któraś z pięciu zmian opisu *wymusza* coś nowego, tak jak zachowanie energii wymusiło neutrino? Zmiana 5 wymusza mosty Zimmermanna, a gdy te zawodzą, wymusza mieszkańca pustyni.

## 5. Najpierw mniejszy problem

Historia (Einstein i Merkury) podpowiada, żeby zacząć od problemu, w którym nowa zasada daje prostszą odpowiedź z liczbą.

| Problem | Relatywizm (OTW + MS) | Obiektywizm (ToO) | Test |
|---|---|---|---|
| energia próżni | trzeba ją wyciąć ręcznie z dokładnością ~120 rzędów | stała energia próżni wypada dokładnie (C2; Kaloper i Padilla) | wersja globalna wymaga zamkniętej przestrzeni (H5, Ω_K < 0) |
| czy stałe się zmieniają | spory o G, c, e osobno | sens mają tylko stosunki; jedna obserwabla O6 | zegar torowy ²²⁹Th |
| czas w kwantowej grawitacji | „zamrożony formalizm” | czas jako relacja zegarów (zmiany 3 i 4, HRCM) | brak liczby (O2 tylko dla pyłu) |
| czas życia czarnej dziury | G²M³/(ħc⁴) | 3840π (M/m_P)⁴ tyknięć Comptona (E5) | prostszy zapis, ta sama fizyka |

**Rekomendacja: energia próżni** (czerwone pole Λ). Uczciwie: wyjaśnia, dlaczego energia próżni nie jest gigantyczna, a nie, dlaczego Λ ma obserwowaną wartość.

**Tabela Pauliego dla pustego pola** (jaka niezmienniczość ustaliłaby pole i czego by wymagała):

| Pole | Niezmienniczość | Czego wymaga | Status |
|---|---|---|---|
| θ_QCD | Peccei–Quinn | aksjon | nie znaleziony |
| masy neutrin | łamanie liczby leptonowej | ciężkie neutrina | niepotwierdzone |
| masy i kąty zapachowe | symetria zapachów (SEED E6–E8) | kąty, uporządkowanie neutrin | czeka na JUNO, DUNE |
| α_s | unifikacja | mieszkańcy pustyni | zawodzi w MS |
| m_H | niezmienniczość skali przy M_Pl | m_t = 170,97 GeV | 2,1σ |
| Λ | przesunięcie energii próżni | zamknięta przestrzeń | do zmierzenia |

## 6. FOUNDATION(SEED)

**Pomysł.** FOUNDATION przestaje być warunkiem, a staje się funkcją: bierze ziarno, ustawia sprzężenia w wierzchołku zgodnie z warunkami i puszcza bieg w dół.

$$
O(\mu) = \Phi_{M_{Pl}\to\mu}\big[\,\mathrm{FOUNDATION}(\mathrm{SEED})\,;\ D\,\big]
$$

- **SEED:** liczby, których warunki w wierzchołku nie ustalają (prawdziwe wolne wejścia);
- **FOUNDATION:** zamienia ziarno w pełny zestaw sprzężeń przy M_Pl;
- **Φ:** bieg ze skalą (silnik SEED);
- **D:** zawartość pustyni, przez którą bieg przechodzi.

To jest „Universe = Execute(K, λ)” z `docs/seed-function.md`.

**Kluczowe spostrzeżenie.** β = 0 oznacza „nic się nie zmienia ze skalą”. FOUNDATION jest więc niezmienniczością skali w wierzchołku, czyli zmianą 5 z ToO w punkcie Plancka. To idea asymptotycznego bezpieczeństwa (punkt stały = niezmienniczość skali), z którego pochodzi sprawdzony wiersz E5 w SEED.

## 7. Pięć iteracji FOUNDATION(SEED)

| Iteracja | Co | Bilans wejść |
|---|---|---|
| 1 | dzisiejsze FOUNDATION: λ = 0 (F1); β_λ = 0 (F2) nic nie dodaje (dessert P10) | 28 → 27 |
| 2 | pełny punkt stały z grawitacją (Eichhorn i Held, arXiv:1707.01107, 1803.04027): odtwarzają masy topu i bottomu oraz sprzężenie hiperładunku, przy wybranych parametrach grawitacji; pierwsza wersja dawała top ≈ 181 GeV | ~4 przewidziane, 2 nowe (f_g, f_y): zysk ~+2 |
| 3 | przeformułowanie: sprzężenia **istotne** (trzeba je podać) i **nieistotne** (przewidziane); puste pole = dim(SEED) = liczba kierunków istotnych | obiekt matematyczny, który da się policzyć |
| 4 | pustynia: bieg z wierzchołka przechodzi przez D, więc masa topu testuje jednocześnie punkt stały i pustynię; AVED i punkt stały trzeba liczyć razem | łączy SEED, dessert i AVED |
| 5 | granica: punkt stały nie ustala małych Yukaw; ~13 liczb zapachowych zostaje dla symetrii zapachów (SEED E6–E8) | realnie 33 → ~26–28 |

**Uczciwy bilans:** to nie rozwiąże wszystkiego. To największy uczciwy krok w pionie na wykresie z sekcji 2.

## 8. Plan: następna iteracja SEED

1. Przeczytać w całości Eichhorn i Held (arXiv:1707.01107, arXiv:1803.04027), z zapisanym poziomem czytania.
2. **Bramka:** silnik SEED z ich wyrazami grawitacyjnymi powyżej M_Pl odtwarza ich opublikowany punkt stały, zanim cokolwiek nowego zostanie odczytane.
3. Policzyć liczbę kierunków istotnych: Model Standardowy z grawitacją, potem z kolejnymi mieszkańcami z rejestru dessert.
4. Zapieczętować przewidywanie masy topu i Higgsa jako nowy wiersz w SEED, przed porównaniem z pomiarem.
5. Osobno: energia próżni w ToO (wymóg zamkniętej przestrzeni) jako pierwszy „mały problem”, i tabela Pauliego jako lista zakładów dla pustego pola.

## 9. Źródła

- Eichhorn A., Held A., *Top mass from asymptotic safety*, arXiv:1707.01107 (abstrakt i fragmenty przeczytane 8.12.2026).
- Eichhorn A., Held A., *Mass difference for charged quarks from asymptotically safe quantum gravity*, arXiv:1803.04027 (abstrakt).
- Eichhorn A., Held A., ALPS 2019, arXiv:1907.05330 (fragment: asymptotyczne bezpieczeństwo jako realizacja niezmienniczości skali).
- SEED: `docs/seed-function.md`, `docs/classification.md`, `src/seed/ledger.py`, `experiments/2026-12-07-iter134/rge134.py`, `data/pdg-2024/values.md`.
- THEORY-OF-OBJECTIVITY: `README.md`, `docs/bridges.md`, `docs/translation.md`.
- dessert: `README.md`, `OWNER.md` (P3–P12).

## 10. Na chłopski rozum

Policzyliśmy 13 znanych związków między stałymi natury i porównaliśmy je z tysiącami przypadkowych wzorów: dobrze trzyma się tylko jeden, i ten znano już wcześniej. Narysowaliśmy, gdzie stoi fizyka: w stronę „bez uprzywilejowanego punktu widzenia” doszliśmy daleko, w stronę „wszystko z jednej liczby” prawie wcale. Z 33 liczb, które trzeba wpisać ręcznie, 22 nie mają żadnego wyjaśnienia. Historia odkryć mówi, że nowe rzeczy przewidywano zawsze z założenia, że coś się nie zmienia. FOUNDATION z SEED jest właśnie takim założeniem: w punkcie Plancka nic się nie zmienia ze skalą. Jeśli je dokończyć, wyliczy kilka liczb (top, Higgs), ale nie małe masy i kąty. Następny krok to policzyć, ile liczb naprawdę zostaje, i zacząć od mniejszej zagadki: energii próżni.
