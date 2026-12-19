# LAB PHYSICS — MIDDLEGROUND II
## Fundamental Relational Dynamics: Geometry–Matter Coupling and Lorentz Emergence

### 1. Cel całego programu

Zbadać, czy istnieje lokalna reguła dynamiki relacyjnej, która pozwala wspólnie wyprowadzić:

1. Stabilną, rozciągłą geometrię.
2. Dynamikę materii wpływającą na organizację geometrii.
3. Fizycznie istotne skalowanie.
4. Wspólną strukturę propagacji różnych rodzajów wzbudzeń.
5. Warunki emergencji symetrii Lorentza.

Program powinien również ustalić, czy do uzyskania tych własności potrzeba kilku niezależnych mechanizmów.

**Główna hipoteza robocza:** sprzężenie geometrii, materii i lokalnej dynamiki relacji może prowadzić do stabilnych struktur efektywnych, których własności zależą od organizacji całego układu.

Hipoteza pozostaje otwarta. Sukcesem jest również precyzyjne wykluczenie badanej klasy mechanizmów.

---

# 2. Kontekst, który otrzymuje każdy agent

## 2.1. Workspace i właściciele badań

Katalog roboczy:

```text
/home/ppotepa/git/labs/physics
```

| Repozytorium | Odpowiedzialność |
|---|---|
| `SPECIAL-THEORY-OF-OBJECTIVITY` | Główny kod, matematyka, eksperymenty MIDDLEGROUND |
| `clickbytes` | Koordynacja, graf zależności, status kampanii |
| `objectivity` | Interpretacja teoretyczna i niezmienniki |
| `time-matters` | Czas, zegary, kalibracja, ograniczenia dyspersji |
| `PRISM` | Identyfikowalność modeli i obserwabli |
| `SEED-G` | Graf zależności matematycznych i wiedzy |
| `FRACTALS` | Metody symulacji wieloskalowej i diagnostyka geometrii |

Główny katalog nowych badań:

```text
SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-next/
```

Istniejąca dokumentacja i wyniki pozostają źródłem poprzedniej kampanii. Nowa kampania otrzymuje identyfikator **MG-REL-02**, a jej zadania zaczynają się od `MG2-`.

## 2.2. Stan początkowy

Poprzednia iteracja zakończyła się następującymi wynikami.

| Wynik | Znaczenie dla nowej kampanii |
|---|---|
| 0/120 wcześniejszych testów organizacji geometrii zakończonych sukcesem | Lokalne działania na grafach dotychczas nie wykazały emergencji rozciągłej geometrii. |
| Ograniczenie entropowe dla pełnego zespołu grafów regularnych | Ekstensywny Hamiltonian w ustalonej temperaturze może nie wystarczyć do selekcji rodzin geometrii. |
| Ograniczenie przygotowania stanu o dużej entropii | Początkowa koherencja, ograniczenie dostępnych stanów lub mechanizm eksportu entropii są potencjalnie istotnymi założeniami. |
| Gaussowska rodzina CSG została wykluczona w określonym zakresie | Zgodność jednej statystyki przyczynowej jest niewystarczająca. |
| Dynamika koherentna i interferencja zmieniają prawdopodobieństwa grafów | Selekcja konfiguracji zależy od operatora dynamiki. |
| Asynchroniczny wzrost grafów wykazuje trwałe plateau spektralne | Jest kandydatem do dalszego badania, przy zachowaniu kontroli pułapek i wąskich gardeł. |
| Narzucona dynamika harmoniczna daje dla D średnio \(z\approx1{,}52\) | Dotychczasowy mechanizm nie odtwarza relatywistycznego skalowania propagacji. |
| Identyfikowalność geometrii i zegara wymaga niezależnych kalibracji | Czas obliczeniowy, czas dyfuzji i fizyczny czas własny trzeba rozdzielić. |

## 2.3. Najważniejsze wyniki liczbowe do zachowania

Poprzednie badanie osiągnęło grafy o 37 326 węzłach.

- Asynchroniczny graf diamond D: plateau wymiaru spektralnego 11,125 i 12,5 oktawy w dwóch sprawdzonych historiach.
- Graf T zawierający strukturalne pułapki: plateau 10,375 oktawy w obu sprawdzonych historiach.
- Warunkowy wykładnik harmonicznej dynamiki falowej:
  - D asynchroniczny: \(z=1{,}521\pm0{,}044\).
  - T asynchroniczny: \(z=2{,}107\pm0{,}055\).
  - Ścieżka kontrolna: \(z\approx1{,}023\).
  - Ścieżka z dokładnymi odległościami: \(z\approx1{,}00052\).

Wyższe rzędy obliczeń widmowych potwierdziły trwałość plateau w tych samych historiach. Stanowią kontrolę zbieżności numerycznej. Nowe niezależne realizacje muszą mieć inne ziarna.

## 2.4. Źródła przekazywane wprost agentom

Agent otrzymuje listę konkretnych plików potrzebnych w jego pakiecie. Nie szuka samodzielnie odpowiedniego miejsca w innych repozytoriach.

Główny manifest wcześniejszej kampanii:

[mg-evidence-manifest-2026-12-19.json](/home/ppotepa/git/labs/physics/SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-evidence-manifest-2026-12-19.json)

SHA-256:

```text
9fbd67941f208ea970d08d7e19976967dc17001b9893fd9250a0f9033075b7b6
```

Manifest identyfikuje 64 artefakty źródłowe i powiązane raporty `time-matters`. Nowe wyniki znajdują się na lokalnych gałęziach badawczych. Rewizja bazowa STO `f958ecc` poprzedza te artefakty, dlatego identyfikację wyników należy opierać także na ich hashach.

Podstawowy raport kampanii:

[MIDDLEGROUND_ITERATION_2026-12-19.md](/home/ppotepa/git/labs/physics/clickbytes/physics/MIDDLEGROUND_ITERATION_2026-12-19.md)

## 2.5. Zasady obowiązujące wszystkich agentów

- Każdy model otrzymuje jawne założenia, identyfikator i powiązanie z modelem poprzednim.
- Parametry, kryteria sukcesu i kontrprzykłady zamrażamy przed obliczeniami.
- Nie dostosowujemy kryteriów do uzyskanych wyników.
- Zachowujemy wszystkie negatywne wyniki, odrzucone realizacje i rozbieżności.
- Powtórzenie programu jest reprodukcją numeryczną. Niezależna implementacja lub niezależne wyprowadzenie jest osobnym poziomem weryfikacji.
- Wszystkie obliczenia są w pierwszej kolejności bezwymiarowe.
- Nie utożsamiamy liczby aktualizacji grafu z czasem fizycznym.
- Nie utożsamiamy matematycznej przerwy spektralnej z masą cząstki.
- Nie utożsamiamy wymiaru spektralnego z liczbą wymiarów przestrzeni.
- Nie utożsamiamy \(z=1\) z pełną symetrią Lorentza.
- Nie rozwijamy GERG.

Każde twierdzenie otrzymuje status:

`ESTABLISHED`, `DERIVED`, `COMPUTED`, `REPRODUCED`, `CONDITIONAL`, `HYPOTHESIS`, `OPEN`, `REFUTED` lub `UNDERDETERMINED`.

---

# 3. Graf wykonawczy kampanii

```mermaid
flowchart TD
    A["MG2-00<br/>Manifest i zamrożenie protokołów"]

    A --> B["MG2-01<br/>Odporność geometrii na perturbacje"]
    A --> C["MG2-02<br/>Matematyka lokalnego sprzężenia materii"]
    A --> D["MG2-04<br/>Koherentna dynamika kwantowa"]

    B --> E["G1<br/>Bramka stabilnej geometrii"]
    C --> F["MG2-03<br/>Wzrost grafu sprzężony z materią"]
    F --> G["G2<br/>Bramka rzeczywistego sprzężenia"]

    E --> H["MG2-05<br/>Krytyczność i skalowanie"]
    G --> H
    D --> I["MG2-06<br/>Dynamika grafu i pól z bilansem energii"]
    H --> I

    I --> J["MG2-07<br/>Propagacja dwóch niezależnych sektorów"]
    J --> K["G3<br/>Wspólne skalowanie i propagacja"]

    A --> L["MG2-08<br/>Czas, skala i identyfikowalność"]
    K --> M["MG2-09<br/>Testy efektywnej symetrii Lorentza"]
    L --> M

    E --> X["Alternatywny mechanizm / wynik negatywny"]
    G --> X
    K --> X
    M --> N["MG2-10<br/>Niezależna recenzja i dokumentacja"]
    X --> N
```

Strzałki reprezentują zależności wykonawcze. Poszczególne implikacje fizyczne są hipotezami podlegającymi testom.

---

# 4. Koordynacja agentów

Domyślnie działa jeden koordynator i maksymalnie trzech agentów naukowych równolegle.

| Rola | Zadanie |
|---|---|
| **Koordynator** | Zamraża protokoły, rozdziela zasoby, zarządza grafem, zatwierdza wyniki i dokumentację. |
| **Agent A — Geometry** | Generatory grafów, perturbacje, geometria, wymiar, transport dyfuzyjny. |
| **Agent B — Matter** | Lokalne oddziaływania, klasyczna dynamika sprzężona, krytyczność. |
| **Agent C — Quantum** | Mechanizmy koherentne, Hamiltoniany, interferencja, niezależne wyprowadzenia. |

Po zakończeniu własnego pakietu agent otrzymuje zadanie niezależnej recenzji innego pakietu.

### Harmonogram

| Fala | Prace równoległe | Warunek zakończenia |
|---|---|---|
| W0 | MG2-00 | Zamrożone źródła, protokoły, środowisko |
| W1 | MG2-01, MG2-02, MG2-04 | Pierwsze dokładne kontrole modeli |
| W2 | MG2-01 większe rozmiary, MG2-03, recenzja MG2-04 | Wyniki geometrii i sprzężenia |
| W3 | MG2-05, MG2-06, MG2-08 | Krytyczność, jawna dynamika, ograniczenia kalibracji |
| W4 | MG2-07 | Porównanie niezależnych sektorów |
| W5 | MG2-09 tylko po odpowiednich bramkach, MG2-10 | Recenzja i decyzja o następnym modelu |

Założenie wykonawcze: pełna kampania może wymagać kilku sesji. Każda 30-minutowa sesja kończy się checkpointem umożliwiającym wznowienie pracy.

---

# 5. MG2-00 — przygotowanie samowystarczalnych pakietów

**Właściciel:** koordynator.

**Cel:** agenci mogą rozpocząć pracę bez rekonstruowania historii poprzedniego researchu.

## Zadania

1. Zweryfikować manifest źródłowy i jego hashe.
2. Zapisać dokładne rewizje repozytoriów oraz stan lokalnych zmian.
3. Zachować istniejące gałęzie i artefakty.
4. Utworzyć katalog kampanii i pakiety z instrukcjami dla każdego agenta.
5. Zarejestrować nowe węzły jako rozszerzenie dotychczasowego grafu 38 zadań.
6. Zarejestrować rodziców modeli i przestrzegać obowiązującej polityki głębokości mutacji D6.

## Stan środowiska

Ostatnio stwierdzono:

- 16 logicznych CPU.
- Około 30 GiB RAM.
- Python 3.13.5.
- NumPy 2.2.4.
- SciPy 1.15.3.
- Brak potwierdzonego dostępu do CUDA.

Domyślne wykonanie CPU w FP64.

```bash
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
```

Maksymalnie trzy jednoczesne procesy badawcze, domyślny limit pamięci 3 GiB na proces. Koordynator zwiększa limit dopiero po sprawdzeniu dostępnej pamięci.

## Struktura rezultatów

Każdy pakiet otrzymuje osobny katalog:

```text
MG2-XX/
    PROTOCOL.md
    protocol.sha256
    run.py
    results.json
    READOUT.md
    REVIEW.md
```

`PROTOCOL.md` powstaje i otrzymuje hash przed implementacją i obliczeniami. Koordynator zachowuje go jako osobny checkpoint zgodnie z zasadami repozytorium. Zmiany po uzyskaniu wyniku wymagają nowego protokołu.

Każdy `results.json` zawiera:

- identyfikator modelu;
- parametry i założenia;
- ziarna;
- rozmiary układów;
- wyniki wszystkich realizacji;
- wyniki kontroli;
- niepewność numeryczną i statystyczną;
- wykonane polecenia;
- czas obliczeń;
- przyczyny przerwania lub niezaliczenia;
- hashe danych, protokołów i kodu.

Ziarna nowej kampanii stosują niezależną przestrzeń:

```python
np.random.SeedSequence(
    [20261220, packet_id, model_id, replicate_id, stream_id]
)
```

Osobne strumienie dla wzrostu, stanu materii, perturbacji, estymacji spektralnych i próbkowania obserwabli. Modele porównywane parami otrzymują wspólne strumienie tam, gdzie jest to matematycznie uzasadnione.

---

# 6. MG2-01 — czy geometria jest odporna na lokalne perturbacje?

**Agent A. Priorytet: 10/10.**

To najważniejszy pierwszy eksperyment. Jeżeli obserwowana geometria rozpada się przy niewielkiej zmianie relacji, potrzebujemy mechanizmu jej stabilizacji.

## 6.1. Dokładna definicja istniejących modeli

Początkowy graf składa się z jednej krawędzi pomiędzy węzłami 0 i 1.

Każde zastąpienie krawędzi tworzy cztery nowe węzły i sześć krawędzi.

### Model D — diamond

```python
D = [
    (0, 2),
    (2, 3),
    (3, 5),
    (2, 4),
    (4, 5),
    (5, 1),
]
```

Odległość między terminalami gadgetu wynosi 4. Rezystancja efektywna przy jednostkowych oporach krawędzi wynosi 3.

### Model T — dangling-cycle

```python
T = [
    (0, 2),
    (2, 1),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 3),
]
```

Odległość terminali wynosi 2, rezystancja efektywna 2. Model zawiera cykl odgałęziony od głównego połączenia i działa jako kontrola strukturalnych pułapek.

W obu modelach maksymalny stopień węzła wynosi 3. Liczba dodawanych węzłów i krawędzi oraz rozkłady stopni są dopasowane.

Istniejący generator:

`docs/material-time/relational_growth_grammar.py`

Zasady generowania:

- Synchronous: każda krawędź obecna na początku rundy jest zastąpiona jeden raz.
- Asynchronous: wybieramy jedną krawędź jednostajnie z aktualnego grafu i zastępujemy ją wybranym gadgetem.

## 6.2. Rozmiary

Niech \(M=6^g\) będzie liczbą krawędzi. Wtedy:

\[
N=2+\frac{4(6^g-1)}5.
\]

| Generacja | Węzły | Krawędzie |
|---:|---:|---:|
| 3 | 174 | 216 |
| 4 | 1 038 | 1 296 |
| 5 | 6 222 | 7 776 |
| 6 | 37 326 | 46 656 |
| 7 | 223 950 | 279 936 |

Generacja 7 stanowi opcjonalny, z góry określony test ekstrapolacji po zakończeniu generacji 6. Używamy metod rzadkich.

Nowe niezależne historie wzrostu: identyfikatory `31–36`.

## 6.3. Lokalna perturbacja zachowująca stopnie

Wybieramy ścieżkę czterech różnych węzłów:

\[
a-b-c-d.
\]

Zastępujemy krawędzie:

\[
(a,b),(c,d)
\]

krawędziami:

\[
(a,c),(b,d).
\]

Krawędź \(b-c\) pozostaje.

Warunki:

- Cztery węzły są różne.
- Nowe krawędzie wcześniej nie istnieją.
- Operacja nie tworzy pętli ani wielokrotnych krawędzi.
- Zachowuje stopnie wszystkich węzłów.
- Zachowuje spójność, ponieważ usunięte połączenia mają lokalne ścieżki zastępcze.

Wybór:

1. Jednostajnie wybrać zorientowaną krawędź centralną.
2. Jednostajnie wybrać sąsiada pierwszego końca poza drugim końcem.
3. Analogicznie wybrać sąsiada drugiego końca.
4. Wykonać poprawną operację lub zarejestrować odrzucenie.

Przy zachowanych stopniach krawędzi obie orientacje operacji mają symetryczne prawdopodobieństwa propozycji.

## 6.4. Siła perturbacji

Niech \(E_0\) będzie zbiorem krawędzi grafu początkowego.

\[
f_{\mathrm{changed}}=\frac{|E_0\setminus E|}{|E_0|}.
\]

Badamy:

```text
0%, 2%, 10%, 25%
```

netto zmienionych krawędzi.

Stop przy pierwszym osiągnięciu każdego progu. Maksymalnie `20 × M` prób na kolejny próg. Zapisać rzeczywistą liczbę zmienionych krawędzi, liczbę przyjętych operacji, odrzucenia oraz niedostępne przypadki.

Dzięki temu intensywność perturbacji jest porównywalna między rodzinami grafów.

## 6.5. Modele kontrolne

| Kontrola | Cel |
|---|---|
| D bez perturbacji | Odtworzenie wcześniejszego sygnału |
| T bez perturbacji i z perturbacją | Oddzielenie geometrii od pułapek |
| Synchronous D/T | Oddzielenie efektu gadgetu od harmonogramu wzrostu |
| Losowy graf z dopasowaną sekwencją stopni | Kontrola szybkiego wzrostu odległości i losowej topologii |
| Ścieżka o tej samej liczbie węzłów | Dokładny przypadek jednowymiarowej geometrii |

Losową kontrolę tworzymy przez losowe sparowanie półkrawędzi przy ustalonej sekwencji stopni, z odrzuceniem pętli, wielokrotnych krawędzi i niespójnych grafów. Limit 256 prób. Jeśli nie powstanie właściwy graf, wynik jest `BLOCKED`.

## 6.6. Obserwable geometryczne

### A. Odległość i wzrost objętości

Dla grafu \(G\) i węzła \(v\):

\[
V_v(r)=|\{u:d_G(u,v)\leq r\}|.
\]

Mierzymy rozkłady \(V_v(r)\) na 32 jednostajnie wybranych źródłach w grafie.

Promienie:

\[
r=1,2,4,8,16,32,64,128,\ldots
\]

aż do nasycenia objętości.

Do dopasowania lokalnego wymiaru używamy wyłącznie zakresu, w którym mediana \(V_v(r)\) mieści się między 8 a \(N/10\). Wymagamy czterech kolejnych promieni obejmujących trzy oktawy.

\[
d_H=\frac{d\log V(r)}{d\log r}.
\]

Niezależnie mierzymy średnią odległość \(L_N\) i dopasowujemy:

\[
L_N\propto N^\alpha.
\]

Porównujemy dopasowanie potęgowe z alternatywą:

\[
L_N=a+b\log N.
\]

Trzy mniejsze rozmiary służą do dopasowania, kolejny do sprawdzenia predykcji.

Nie wymuszamy \(d_H=3\).

### B. Wymiar spektralny

Dla macierzy sąsiedztwa \(A\) oraz macierzy stopni \(D_g\):

\[
\mathcal L=I-D_g^{-1/2}AD_g^{-1/2}.
\]

\[
P(t)=\frac1N\operatorname{Tr}e^{-t\mathcal L},
\]

\[
d_s(t)=-2\frac{d\log P(t)}{d\log t}.
\]

Zachowujemy dokładne wcześniejsze kryteria:

- \(d_s\geq0{,}8\).
- \(\left|d\log d_s/d\log t\right|\leq0{,}15\).
- \(P(t)\geq10/N\).
- Minimum dwie oktawy plateau.
- Uwzględnienie dwóch błędów standardowych estymacji.
- Kontrola zgodności dwóch niezależnych połówek prób.
- Kontrola zbieżności kolejnych rzędów Lanczosa.

Wykonanie:

- Dokładna diagonalizacja dla \(N\leq1038\).
- 32 próby Rademachera dla większych grafów.
- Podział 16+16.
- Rzędy SLQ 256/512.
- Dodatkowe 512/1024, kiedy wcześniejszy wynik jest ograniczony zbieżnością i pozwala na to budżet.
- Dokładna deflacja zera \(\sqrt{d_i/\sum_jd_j}\).

Gotowe funkcje referencyjne znajdują się w:

`docs/material-time/grammar_spectral.py`

### C. Pułapki i wąskie gardła

Sam długi czas powrotu do węzła może wynikać z topologicznych pułapek.

Mierzymy:

1. Liczbę mostów.
2. Rozkład rozmiarów komponentów powstałych po przecięciu mostu.
3. Ułamek węzłów w małych odgałęzieniach połączonych przez pojedynczy most.
4. Przewodność dla przekrojów mostowych.
5. Przewodność uzyskaną przez spectral sweep.

Definiujemy \(F_R\) jako ułamek węzłów należących do mniejszych stron przekrojów mostowych o rozmiarze nie większym niż \(R\). Badamy \(R=16,64\). Liczymy unię tych węzłów bez wielokrotnego zliczania.

To pozwala odróżniać długą geometrię od sieci z dużą liczbą małych pułapek.

### D. Lokalizacja modów

Wyznaczyć pełne podprzestrzenie najniższych dodatnich wartości własnych do rang co najmniej 8 i 16.

Dla ortogonalnego projektora \(P_{\mathrm{low}}\) rangi \(r\):

\[
\mathrm{PR}=
\frac{r^2}{N\sum_i(P_{\mathrm{low},ii})^2}.
\]

Wymagamy dwóch niezależnych inicjalizacji solvera, kontroli residuali i kompletności multipletu.

Jeżeli degeneracja nie została rozwiązana, wynik lokalizacji jest nieweryfikowalny.

Mierzymy także udział podprzestrzeni niskich modów w zidentyfikowanych pułapkach \(F_R\).

### E. Niezależny wymiar dynamiki dyfuzyjnej

Czas wyjścia losowego spaceru z kuli \(B(v,r)\) obliczamy niezależnie od śladu cieplnego.

Dla spaceru wykonującego kroki po krawędziach rozwiązujemy równanie Dirichleta:

\[
(D_g-A)_{B,B}\,T=d_B.
\]

Wektor \(d_B\) zawiera pełne stopnie węzłów. Poza kulą czas wyjścia wynosi zero.

\[
T_v(r)\propto r^{d_w}.
\]

Porównujemy empirycznie:

\[
d_s,\qquad d_H,\qquad d_w.
\]

Relacja

\[
d_s\approx\frac{2d_H}{d_w}
\]

jest dodatkowym testem zgodności przy odpowiednich założeniach skalowania. Nie stanowi uniwersalnej definicji którejkolwiek z wielkości.

## 6.7. Bramka G1

Przejście do kategorii **stabilnego kandydata geometrycznego** wymaga jednocześnie:

- Poprawnych testów spójności i zachowania stopni.
- Wzrostu odległości i objętości zgodnego z dodatnim wykładnikiem potęgowym w badanym zakresie.
- Stabilnego plateau spektralnego w co najmniej dwóch największych rozmiarach.
- Dodatkowej kontroli lokalizacji i pułapek.
- Rozróżnienia kandydata od losowego grafu i modelu T.
- Zachowania podstawowych własności po 10% zmianie relacji, w granicach prerejestrowanej tolerancji 20% dla wykładników i obserwabli skalowania.

Dla kontrolowanego screeningu wymagamy wspólnego zaliczenia przez co najmniej cztery z sześciu niezależnych historii. Wszystkie pozostałe historie są raportowane.

Tolerancje stanowią kryteria tej konkretnej kampanii. Nie są prawem fizyki.

Jeżeli D i T zachowują się równie dobrze, wynik pozostaje `UNDERDETERMINED`: potrzebny jest dodatkowy mechanizm rozróżniania geometrii od pułapek.

---

# 7. MG2-02 — matematyczny mechanizm sprzężenia materii z relacjami

**Agent B. Priorytet: 10/10.**

Agent definiuje i dokładnie rozwiązuje lokalny model przed przejściem do wielkich symulacji.

## 7.1. Minimalny stan materii

Każdy węzeł posiada dwa niezależne stopnie swobody:

\[
s_i,t_i\in\{-1,+1\}.
\]

Interpretujemy je jako dwa sektory modelowej materii.

Energia krawędzi:

\[
U_{ij}=
\frac{J_s}{2}(s_i-s_j)^2+
\frac{J_t}{2}(t_i-t_j)^2+
\frac{\lambda}{16}(s_i-s_j)^2(t_i-t_j)^2.
\]

Ustalamy:

\[
J_s=1,\qquad J_t=4.
\]

Sektory mają różne parametry mikroskopowe.

Interakcja \(\lambda\) sprzęga występowanie różnic stanów obu sektorów na krawędzi. Zachowuje odwrócenie wszystkich spinów w każdym sektorze.

Warianty:

\[
\lambda\in\{0,1\},
\]

\[
\beta\in\{0,0{,}5,1\}.
\]

Główny model:

\[
\beta=0{,}5,\quad \lambda=1.
\]

Pozostałe wartości są kontrolą wrażliwości oraz przypadków granicznych.

## 7.2. Lokalne sprzężenie przy wzroście grafu

Przy zastąpieniu krawędzi \(a-b\) zachowujemy stan jej dwóch terminali.

Nowe cztery węzły mają łącznie:

\[
4^4=256
\]

możliwych konfiguracji obu sektorów.

Dla każdego gadgetu \(X\in\{D,T\}\):

\[
Z_X(s_a,t_a,s_b,t_b)
=
\sum_{\mathbf s,\mathbf t}
e^{-\beta U_X}.
\]

Gdzie \(U_X\) jest sumą energii jego sześciu krawędzi.

Przy równym prawdopodobieństwie apriorycznym obu gadgetów:

\[
P(X\mid\text{stan terminali})
=
\frac{Z_X}{Z_D+Z_T}.
\]

Następnie stan nowych węzłów losujemy z warunkowego rozkładu:

\[
P(\mathbf s,\mathbf t\mid X,\text{terminal})
=
\frac{e^{-\beta U_X}}{Z_X}.
\]

Wartość energii usuniętej starej krawędzi jest jednakowa dla obu alternatyw, więc nie zmienia względnego prawdopodobieństwa ich wyboru.

W tym modelu:

- Graf wpływa na oddziaływania pomiędzy stanami materii.
- Stany materii wpływają na wybór nowej topologii.

Jest to jawne sprzężenie zwrotne.

## 7.3. Dokładne kontrole

Agent enumeruje wszystkie konfiguracje wewnętrzne dla wszystkich 16 stanów terminali i wszystkich ustalonych parametrów.

Musi sprawdzić:

- Normalizację rozkładów z błędem nie większym niż \(10^{-12}\).
- Niezmienność przy zmianie nazw węzłów.
- Odwrócenie wszystkich spinów każdego sektora.
- Zamianę terminali.
- \(P(D)=P(T)=1/2\) przy \(\beta=0\).
- Dokładną faktoryzację funkcji podziału sektorów przy \(\lambda=0\), w granicach względnego błędu \(10^{-10}\).

Obowiązkowo zapisuje wszystkie wartości \(Z_D,Z_T\) oraz:

\[
\log\frac{P(D)}{P(T)}=\log Z_D-\log Z_T.
\]

## 7.4. Alternatywny model analityczny — ciągłe pola Gaussa

Dodatkowa kontrola polega na zastosowaniu dwóch ciągłych pól \(\phi_i\in\mathbb R^2\) z energią:

\[
U_X=
\frac12\sum_{(i,j)\in E_X}
(\phi_i-\phi_j)^T K(\phi_i-\phi_j),
\]

\[
K=\begin{pmatrix}1&0\\0&4\end{pmatrix}.
\]

Terminale są ustalone. Wewnętrzne pola całkujemy dokładnie.

Dla gadgetów D i T agent weryfikuje przez Schur complement:

- Rezystancje terminalne \(R_D=3\), \(R_T=2\).
- Wyznaczniki wewnętrznych macierzy Dirichleta odpowiednio 12 i 6.

Przewidywana relacja dla jednostkowej \(\beta\):

\[
\log\frac{Z_D}{Z_T}
=
-\log 2+
\frac{(\phi_a-\phi_b)^T K(\phi_a-\phi_b)}{12}.
\]

Dla ogólnej dodatniej \(\beta\) drugi składnik otrzymuje czynnik \(\beta\).

Agent ma tę relację niezależnie sprawdzić, a nie przyjmować bez kontroli.

Jej znaczenie: wybór lokalnej topologii może zależeć od różnicy stanów materii. Jednocześnie preferencja energetyczna i wkład entropowy mogą konkurować.

### Wynik pakietu

Gotowy moduł dokładnych lokalnych funkcji podziału, zapis wszystkich przypadków i weryfikacja dwóch matematycznych reprezentacji.

Ten pakiet nie wymaga założenia dużej geometrii.

---

# 8. MG2-03 — asynchroniczny wzrost grafu sprzężony z materią

**Agent B. Priorytet: 10/10.**

Realizujemy model z MG2-02 na dużych grafach.

## 8.1. Główna pętla

```python
initialize_graph_with_one_edge()
initialize_two_matter_sectors()

while graph_size < target_size:
    edge = choose_edge_uniformly()

    endpoint_state = read_matter_state(edge)

    gadget = sample_D_or_T(
        conditional_partition_weights(endpoint_state)
    )

    new_vertices = replace_edge(edge, gadget)

    sample_conditional_matter_on_new_vertices()

    perform_four_local_heat_bath_updates()

    record_growth_event()
```

Cztery aktualizacje wykonujemy na jednostajnie wybranych węzłach z lokalnego zestawu sześciu węzłów gadgetu, z powtórzeniami.

W pojedynczej aktualizacji losujemy parę \((s_i,t_i)\) spośród czterech stanów według:

\[
P(s_i,t_i\mid\text{sąsiedzi})
\propto
e^{-\beta\sum_{j\sim i}U_{ij}}.
\]

Stany na początkowych dwóch węzłach są losowane niezależnie i jednostajnie.

Agent prowadzi dodatkową księgę składowych energii zmienionych przez dodanie węzłów, usunięcie krawędzi i aktualizacje materii. Wzrost stochastyczny jest procesem otwartym w sensie tego modelu. Nie przedstawiamy go jako izolowanej dynamiki zachowującej energię.

## 8.2. Obowiązkowe warianty

| Model | Reguła |
|---|---|
| C0 | Gadget D/T losowany z prawdopodobieństwem 1/2, bez wpływu materii na wybór. Materia ewoluuje na powstałym grafie. |
| C1 | Pełne sprzężenie przez lokalne \(Z_D,Z_T\). |
| C2 | Kontrola o takim samym składzie gadgetów jak C1, lecz z losowo przemieszczoną kolejnością ich zastosowań. |
| C3 | C1 bez dodatkowych aktualizacji starych stanów materii. |
| C4 | Materia wpływa na tempo wyboru relacji, ale gadget D/T pozostaje losowany jednostajnie. |

W C2 losujemy permutację sekwencji gadgetów osobno w blokach pomiędzy kolejnymi mierzalnymi rozmiarami. Zachowujemy liczbę D i T w każdym bloku. Rozdziela to efekt składu grafu od zależności jego organizacji przestrzennej od stanu materii.

W C4 krawędź wybieramy przy użyciu lokalnej wagi:

\[
w_{ij}=e^{-\eta U_{ij}},
\qquad \eta=0{,}25.
\]

Można zastosować jednostajne propozycje krawędzi z akceptacją proporcjonalną do \(w_{ij}\), ponieważ \(U_{ij}\geq0\). Limit 1000 prób na wybór. Brak wyboru zapisujemy jako błąd lub blokadę realizacji.

C4 bada alternatywny mechanizm, w którym materia zmienia harmonogram organizacji relacji.

## 8.3. Siatka obliczeniowa

- Rozmiary: 174, 1038, 6222 i 37 326.
- Osiem nowych niezależnych historii dla parametrów głównych.
- Historie `51–58`, osobne od MG2-01.
- Pełny zestaw geometrii dla wszystkich głównych historii.
- Kosztowne obliczenia spektralne dla prerejestrowanych historii `51–54`.
- Dodatkowa siatka \(\beta,\lambda\) dla rozmiarów 174 i 1038, bez wybierania parametrów na podstawie uzyskanego \(z\).

Wyniki zawierają również:

- udział gadgetów D i T;
- przestrzenny rozkład obu sektorów;
- korelacje spinowe;
- częstość lokalnych niezgodności;
- zależność między stanem materii a wyborem gadgetu;
- historię energii i zdarzeń.

## 8.4. Test odporności po wzroście

Na końcowych grafach badamy także lokalne operacje MG2-01.

Porównujemy:

- Operacje niezależne od materii.
- Operacje akceptowane zgodnie z:

\[
p_{\mathrm{accept}}=
\min(1,e^{-\beta\Delta U}),
\]

gdzie \(\Delta U\) jest zmianą energii dwóch usuwanych i dwóch dodawanych krawędzi.

To drugi mechanizm sprzężenia: materia może lokalnie stabilizować lub destabilizować wcześniej uformowaną topologię.

Mierzymy te same rzeczywiste progi zmienionych krawędzi, żeby nie pomylić odporności geometrii z małą liczbą przyjętych operacji.

## 8.5. Bramka G2

Agent odpowiada na trzy osobne pytania.

1. Czy materia rzeczywiście zmienia prawdopodobieństwa lokalnych konfiguracji?
2. Czy zmiana wykracza poza różnicę w liczbie gadgetów D i T?
3. Czy sprzężenie poprawia lub stabilizuje geometrię względem odpowiednich kontroli?

Pierwsze dwa pytania mogą zakończyć się pozytywnie również wtedy, gdy trzecie kończy się negatywnie.

Główną miarą porównania pułapek jest \(F_{64}\). Prerejestrowany ekran poprawy wymaga różnicy co najmniej 0,10 w korzystnym kierunku względem kontroli C2, z zachowaniem bramki G1. Raportujemy wszystkie inne obserwable i przedziały niepewności.

Porównania wykonywane są parami, według historii wzrostu. Przedziały bootstrap losują całe niezależne historie, a nie węzły jako niezależne obserwacje.

Jeżeli materia wpływa tylko na procent D i T, bez dalszej dyskryminacji geometrii, pozostaje to wartościowym wynikiem negatywnym.

---

# 9. MG2-04 — koherentna wersja lokalnej dynamiki

**Agent C. Priorytet: 9/10.**

Celem jest sprawdzenie, czy prawdziwa dynamika kwantowa daje informację inną niż wcześniejsza klasyczna selekcja lokalna.

## 9.1. Przestrzeń Hilberta

Używamy jednego gadgetu o dwóch ustalonych terminalach i czterech wewnętrznych węzłach.

Baza:

\[
|G,\mathbf s,\mathbf t\rangle.
\]

\(G\) przyjmuje wszystkie różne etykietowane realizacje D i T uzyskane przez permutację czterech wewnętrznych węzłów.

Oczekiwany wynik enumeracji:

- 12 różnych etykietowanych D.
- 12 różnych etykietowanych T.
- 256 konfiguracji dwóch sektorów na wewnętrznych węzłach.
- Łączny rozmiar przestrzeni: 6144.

Agent sprawdza te liczby wprost.

Stany terminali są ustalone w danym eksperymencie. Dzięki symetriom można analizować cztery reprezentatywne przypadki, po niezależnej kontroli równoważności pozostałych.

## 9.2. Hamiltonian

\[
H=
H_{\mathrm{matter}}
+H_{\mathrm{spin}}
+H_{\mathrm{graph}}.
\]

Część diagonalna:

\[
H_{\mathrm{matter}}|G,s,t\rangle
=
U_G(s,t)|G,s,t\rangle.
\]

Energia \(U_G\) pochodzi z MG2-02.

Część kinetyczna materii:

\[
H_{\mathrm{spin}}=
-h_s\sum_i\sigma_i^x
-h_t\sum_i\tau_i^x.
\]

Domyślnie:

\[
h_s=0{,}5,\quad h_t=1.
\]

Część grafowa łączy realizacje D z realizacjami T poprzez lokalną zmianę połączeń w obrębie gadgetu:

\[
H_{\mathrm{graph}}
=
-\frac{\Gamma}{12}
\sum_{G_D,G_T}
\left(
|G_D\rangle\langle G_T|
+
|G_T\rangle\langle G_D|
\right)\otimes I.
\]

Parametry:

\[
\Gamma\in\{0,0{,}25,1\}.
\]

Macierz musi być hermitowska i niezmienna przy odpowiednich permutacjach etykiet. Ponieważ przestrzeń jest mała, agent bada pełny etykietowany model.

Przestrzeń dostępnych stanów jest ograniczona do lokalnego gadgetu. Nie reprezentuje wszystkich grafów fundamentalnego świata.

## 9.3. Kontrola rzeczywistej koherencji

Definiujemy rozkład klasyczny:

\[
\pi_i\propto e^{-\beta U_i}.
\]

Porównujemy dwa stany:

\[
\rho_{\mathrm{mixed}}=\operatorname{diag}(\pi_i),
\]

\[
|\psi_{\mathrm{coherent}}\rangle
=\sum_i\sqrt{\pi_i}|i\rangle.
\]

Mają identyczne początkowe prawdopodobieństwa pomiaru w bazie grafu i materii.

Ewolucja:

\[
|\psi(\tau)\rangle=e^{-iH\tau}|\psi(0)\rangle.
\]

\(\tau\) jest arbitralnym parametrem tej ewolucji.

Punkty:

\[
\tau=0,\ 0{,}25,\ 0{,}5,\ 1,\ 2,\ 4,\ 8.
\]

Dla mieszanego stanu stosujemy niskokosztowy estymator śladu z 32 niezależnych wektorów losowej fazy. Podział 16+16 pozwala oszacować wrażliwość. Przy niewystarczającej precyzji pojedyncze prerejestrowane rozszerzenie do 128 prób. W małym kontrolnym przypadku \(h_s=h_t=0\) wynik porównujemy z dokładną ewolucją bloków.

Mierzymy:

- Prawdopodobieństwo grafu D i T.
- Zmiany oczekiwanej energii.
- Normę.
- Entropię zredukowanego stanu grafu dla stanów czystych.
- Korelację między grafem i stanem materii.
- Czasową różnicę między przygotowaniem koherentnym a mieszanym.

### Kontrole

- Przy \(\Gamma=0\) prawdopodobieństwo odpowiednich klas grafu musi pozostać stałe.
- Norma stanu i oczekiwana energia pod stałym Hamiltonianem muszą być zachowane.
- Dwie niezależne metody rozwiązania przypadku małego muszą dać zgodność.
- Residual eigensolvera nie większy niż \(10^{-8}\).
- Błąd hermitowskości nie większy niż \(10^{-11}\).

## 9.4. Interferencja z nieusuwalnym znakiem

Dodatkowy wariant amplitud zmiany grafu:

\[
H'_{\mathrm{graph}}\propto-\Gamma\prod_{i=1}^{4}s_i.
\]

Odwrócenie jednego spinu zmienia znak amplitudy zmiany grafu.

Agent wskazuje zamknięty cykl w przestrzeni konfiguracji, w którym iloczyn znaków jest ujemny. Sprawdza, czy odróżnia to model od diagonalnej zmiany fazy bazy.

Kontrola:

- Jawnie zdefiniować diagonalny operator unitarny \(W\).
- Porównać \(H\) z \(WHW^\dagger\).
- Przekształcić także stan początkowy.
- Zweryfikować zgodność widm i właściwych prawdopodobieństw.

Pozwala to odróżnić fizycznie istotną strukturę interferencji w modelu od zmiany konwencji znaków.

## 9.5. Decyzja

Pakiet ustala, czy amplitudy koherentne mają znaczenie dla lokalnej organizacji relacji ponad klasyczne wagi statystyczne.

Nawet pozytywny wynik dotyczy małego układu. Przejście do dużej emergentnej geometrii wymaga odrębnego mechanizmu skalowania koherentnej dynamiki.

Istniejące prace Quantum Graphity są obowiązkowym odniesieniem dla interpretacji modelu, szczególnie w zakresie przestrzeni stanów grafowych i sprzężenia materii. [Quantum Graphity](https://arxiv.org/abs/0801.0861), [Statistical Mechanics of Graphity Models](https://arxiv.org/abs/0805.2283).

---

# 10. MG2-05 — krytyczność i generowanie skali

**Agent B. Priorytet: 9/10.**

Pakiet uruchamiamy po uzyskaniu wiarygodnych artefaktów geometrycznych z MG2-01 lub MG2-03. Jeżeli geometria nie przejdzie bramki, można wykonać ograniczone kontrole na wcześniej zdefiniowanych grafach. Pozostają wtedy diagnostyką modelu warunkowego.

## 10.1. Eksperyment

Na zamrożonych grafach badamy dwa sektory Isinga z energią MG2-02.

Rozmiary:

```text
174, 1038, 6222
```

Zamrożona siatka odwrotnych temperatur:

```text
0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.6, 2.0
```

Dla każdego przypadku cztery niezależne łańcuchy heat bath. Starty uporządkowane i losowe. Początkowy budżet 100 obiegów rozgrzewających oraz 200 obiegów pomiarowych.

Jeżeli autokorelacja lub niezgodność łańcuchów przekracza przyjętą tolerancję, można jednokrotnie podwoić obie długości. Potem oznaczamy wynik jako nierozstrzygnięty, jeśli kontrola nadal nie przechodzi.

## 10.2. Mierzone wielkości

Dla każdego sektora:

- Magnetyzacja.
- Podatność.
- Kumulant Bindera.
- Korelacje w funkcji odległości grafowej.
- Niezależna długość korelacji \(\xi\).
- Zależność \(\xi/L_N\) od rozmiaru.
- Autokorelacja dynamiki stochastycznej.

Przykładowy lokalny estymator długości jest oparty na momencie korelacji:

\[
\xi^2_{\mathrm{proxy}}=
\frac{\sum_{ij}d(i,j)^2 C_{ij}}
{2\sum_{ij}C_{ij}},
\]

przy jawnie zapisanym zakresie i warunkach dobrze określonego ilorazu.

Nie utożsamiamy tego estymatora z fizyczną długością bez niezależnej kalibracji.

## 10.3. Kryterium kontynuacji

Poszukujemy:

1. Stabilnego obszaru zmian \(\xi/L_N\).
2. Zgodności wyników niezależnych historii.
3. Zbieżnych wyników Binder i podatności.
4. Możliwego skalowania skończonych układów.

Nie wybieramy punktu krytycznego dlatego, że dynamika innego eksperymentu daje \(z\) bliskie jedności.

Jeżeli siatka nie ujawnia stabilnego obszaru krytycznego, zapisujemy brak wykazanego mechanizmu w zadeklarowanym zakresie.

Jeżeli obszar występuje, przechodzimy do odrębnie skalibrowanego pomiaru dynamiki. Relaksacja algorytmu heat bath pozostaje inną wielkością od dynamiki Hamiltonianu.

---

# 11. MG2-06 — wspólna dynamika grafu i dwóch pól

**Agenci B i C. Priorytet: 10/10.**

Dotychczasowe eksperymenty często oddzielały organizację grafu od dynamiki falowej. Ten pakiet wprowadza jawny mechanizm sprzężenia z bilansem energii.

## 11.1. Ciągłe pola na grafie

Wprowadzamy dwa pola:

\[
q_{s,i},q_{t,i}
\]

i ich zmienne kanoniczne:

\[
p_{s,i},p_{t,i}.
\]

Hamiltonian:

\[
\begin{aligned}
H_{\mathrm{field}}={}&
\frac12\sum_i
\frac{p_{s,i}^2+p_{t,i}^2}{d_i}\\
&+\frac12\sum_{(i,j)}
\left[
J_s(\Delta q_s)^2+
J_t(\Delta q_t)^2
\right]\\
&+\frac{\lambda}{4}\sum_{(i,j)}
(\Delta q_s)^2(\Delta q_t)^2.
\end{aligned}
\]

Zachowujemy:

\[
J_s=1,\qquad J_t=4.
\]

Masa kinetyczna proporcjonalna do stopnia węzła \(d_i\) jest jawnym założeniem modelu. Pozwala odtworzyć wcześniejszy przypadek znormalizowanej macierzy Laplace’a przy \(\lambda=0\).

Model ciągły stanowi osobny wariant dynamiki materii względem dyskretnego modelu wzrostu MG2-03.

Człon sprzęgający jest dodatni dla \(\lambda\geq0\). Badamy \(\lambda=0\) i \(\lambda=1\).

## 11.2. Wyprowadzenie równań

Agent wyprowadza równania Hamiltona i niezależnie sprawdza pochodną siły metodą różnic skończonych.

Dla sektora \(s\):

\[
\dot q_{s,i}=\frac{p_{s,i}}{d_i},
\]

\[
\dot p_{s,i}
=
-\sum_{j\sim i}
\left[
J_s(q_{s,i}-q_{s,j})
+\frac{\lambda}{2}
(q_{s,i}-q_{s,j})(q_{t,i}-q_{t,j})^2
\right].
\]

Analogicznie dla \(t\).

Obowiązkowe wyprowadzenia:

- Dodatniość energii.
- Zachowanie jej przy stałym grafie.
- Niezależne symetrie przesunięcia obu pól.
- Dwie rodzinne zerowe mody ruchu.
- Współczynniki liniowe wokół konfiguracji zerowej.

Ponieważ człon sprzęgający ma rząd czwarty, liniaryzacja wokół zerowej konfiguracji pozostawia różne mikroskopowe współczynniki propagacji. Jest to konieczny kontrprzykład dla twierdzenia, że dowolne sprzężenie automatycznie wyrównuje prędkości.

## 11.3. Dynamiczna topologia z lokalnym magazynem energii

Wprowadzamy dodatkową nieujemną energię \(e_{ij}\) przypisaną każdej relacji.

\[
H_{\mathrm{total}}
=
H_{\mathrm{field}}+
\sum_{(i,j)}e_{ij}.
\]

Przy lokalnej operacji zamiany relacji z MG2-01:

1. Obliczamy \(\Delta H_{\mathrm{field}}\).
2. Zachowujemy chwilowe \(q,p\).
3. Zmieniamy energię na zachowanej krawędzi centralnej:

\[
e'_{bc}=e_{bc}-\Delta H_{\mathrm{field}}.
\]

4. Akceptujemy operację wyłącznie, gdy \(e'_{bc}\geq0\).
5. Energie usuniętych krawędzi przenosimy do odpowiednich nowych krawędzi przez określone odwracalne przypisanie.

Ponieważ stopnie węzłów pozostają zachowane, część kinetyczna nie doświadcza nagłej zmiany normalizacji.

Agent weryfikuje dokładną odwracalność operacji i zachowanie:

\[
H'_{\mathrm{total}}=H_{\mathrm{total}}.
\]

Magazyn relacji jest dodatkowym stopniem swobody konkurencyjnego modelu. Jego istnienie i pojemność stanowią jawne założenia.

## 11.4. Harmonogram dynamiki

Równania pól rozwiązujemy metodą velocity Verlet.

Kroki:

```text
dt = 0.02
dt = 0.01
dt = 0.005   — walidacja przypadków małych
```

Propozycje zmian topologii występują według procesu Poissona ze stałą szybkością na krawędź.

Warianty:

```text
r = 0
r = 0.01
r = 0.1
```

W modelu numerycznym \(r\) jest parametrem relacji pomiędzy dynamiką pól i zmianą grafu. Jego fizyczne pochodzenie pozostaje otwarte.

Początkowa energia magazynu na krawędź:

```text
e0 = 0.1
```

Gęstości energii pól:

```text
0.01 oraz 0.1
```

Rozpoczynamy od losowych konfiguracji o zerowym ważonym średnim przesunięciu i zerowym całkowitym pędzie każdego sektora. Skalujemy całą konfigurację do ustalonej energii przed ewolucją.

## 11.5. Eksperymenty kontrolne

| Wariant | Cel |
|---|---|
| Stały graf, \(\lambda=0\) | Dokładna kontrola dwóch niezależnych sektorów |
| Stały graf, \(\lambda=1\) | Wpływ oddziaływania materii |
| Dynamiczny graf, \(\lambda=0\) | Sprzężenie przez wspólną topologię bez bezpośredniej interakcji pól |
| Dynamiczny graf, \(\lambda=1\) | Pełny model |
| Brak emisji albo dostatecznej rezerwy relacyjnej | Kontrola odrzucenia zmiany o zbyt dużym koszcie energii |

Zaczynamy od 174 i 1038 węzłów. Następnie 6222, jeżeli kontrola numeryczna przejdzie.

Kryteria numeryczne:

- Brak rozłączenia grafu i przekroczenia stopnia.
- Nieujemna energia relacji.
- Zachowanie energii podczas operacji grafowej do \(10^{-10}\) względnie.
- Względny błąd energii całego przebiegu nie większy niż \(10^{-4}\).
- Porównanie dwóch kroków integracji i zachowania obserwabli.
- Zachowanie wszystkich odrzuconych propozycji.

## 11.6. Oczekiwane rozstrzygnięcie

Chcemy ustalić, czy graf reagujący na energię materii:

- stabilizuje strukturę;
- ulega nadmiernej reorganizacji;
- tworzy pułapki;
- zmienia dynamikę obu sektorów;
- zachowuje użyteczne relacje geometryczne.

To doświadczenie dostarcza jawnej dynamiki sprzężonej. Jej fizyczna interpretacja wciąż wymaga MG2-07 i MG2-08.

---

# 12. MG2-07 — czy dwa sektory uzyskują wspólną strukturę propagacji?

**Agenci A i C. Priorytet: 10/10.**

To najważniejszy etap po uzyskaniu wiarygodnego modelu geometrycznego i poprawnej dynamiki.

## 12.1. Punkt wyjścia

Dla stałego grafu i \(\lambda=0\):

\[
\omega_{s,j}^2=J_s\lambda_j,
\]

\[
\omega_{t,j}^2=J_t\lambda_j.
\]

Stosunek mikroskopowych współczynników częstotliwości wynosi:

\[
\sqrt{J_t/J_s}=2.
\]

Jest to dokładna kontrola, która musi zostać odtworzona.

## 12.2. Niezależne pobudzenia

Przygotowujemy osobno lokalne zaburzenie sektora \(s\) i sektora \(t\).

Mierzymy macierz odpowiedzi:

\[
R(\tau,r)=
\begin{pmatrix}
R_{ss}&R_{st}\\
R_{ts}&R_{tt}
\end{pmatrix}.
\]

Zewnętrzne pobudzenie służy wyłącznie jako kontrolowane wejście eksperymentu numerycznego. Geometria relacji pozostaje generowana przez ściśle określoną regułę.

Dla nieliniowego modelu odpowiedź wyznaczamy poprzez porównanie dwóch trajektorii:

- Trajektorii referencyjnej.
- Trajektorii z małym, z góry ustalonym zaburzeniem.

Amplitudy:

```text
10^-4 oraz 5×10^-5
```

Zgodność wyników obu amplitud jest kontrolą liniowej odpowiedzi.

## 12.3. Dane o propagacji

Dla ustalonej odległości grafowej:

\[
r=2,4,8,16,32,\ldots
\]

mierzymy czas charakterystycznego dotarcia zaburzenia, kwantyle jego rozkładu oraz zmiany częstotliwości modów.

Progi odpowiedzi:

```text
1%, 5%, 10%
```

łącznego znormalizowanego sygnału różnicowego poza badaną kulą.

Raportujemy zależność od progu. Sygnały poniżej rozdzielczości numerycznej nie stanowią dowodu propagacji.

Dla zmieniającego się grafu zapisujemy zarówno początkową odległość, jak i historię zmian połączeń. Rozróżniamy ścieżki dostępne kolejnym zdarzeniom od odległości na jednej zamrożonej strukturze.

## 12.4. Wykładnik dynamiczny

Korzystamy z niezależnie zmierzonej średniej odległości przestrzennej \(L_N\):

\[
\omega_{a,N}\propto L_N^{-z_a}.
\]

Dopasowujemy \(z_s\) i \(z_t\) osobno.

Nie definiujemy liczby falowej poprzez \(\sqrt{\lambda_j}\), aby automatycznie uzyskać liniową dyspersję narzuconą przez operator harmoniczny.

Weryfikacja obejmuje:

- Trzy ostatnie użyteczne rozmiary.
- Co najmniej trzy niezależne historie.
- Kompletny projektor niskich modów.
- Niezależne pobudzenia obu sektorów.
- Niepewność dopasowania i rozmiaru.
- Stabilność względem kroku integracji.
- Stabilność względem amplitudy zaburzenia.

W przypadku braku rozdzielczości niskiej częstotliwości oznaczamy wynik jako niedostępny. Długość obserwacji musi obejmować co najmniej osiem okresów mierzonego modu.

## 12.5. Bramka G3

Kandydat na wspólne niskoenergetyczne skalowanie przechodzi ekran wyłącznie wtedy, gdy:

\[
|z_s-1|\leq0{,}1,
\]

\[
|z_t-1|\leq0{,}1,
\]

a różnica niezależnie zmierzonych charakterystycznych współczynników propagacji wynosi najwyżej 10% w największym zweryfikowanym układzie i maleje wraz ze wzrostem skali.

Ponadto oba sektory muszą zachować niezależne wzbudzenia niskoenergetyczne.

Nie zaliczamy przypadku, w którym oddziaływanie pozostawia jeden wspólny bezmasowy mod i usuwa drugi z badanego przedziału energetycznego.

Wymagana jest kontrola przez zmianę różnicy parametrów mikroskopowych, np. z \(J_t=4\) na \(J_t=3\), w osobno zamrożonym przypadku wrażliwości.

Jeśli wspólne skalowanie występuje tylko dla jednej wartości parametrów lub znika po perturbacji, klasyfikujemy je jako dostrojenie w danym modelu.

Przejście G3 umożliwia rozpoczęcie testów Lorentza. Nie zamyka jeszcze kwestii symetrii.

---

# 13. MG2-08 — niezależna ścieżka czasu i identyfikowalności

**Właściciel:** agent matematyczny pracujący w `time-matters`, przy współpracy PRISM.

**Priorytet: 9/10.**

Ten pakiet jest niezależny od sukcesu grafów, dlatego może przebiegać równolegle.

## 13.1. Znane ograniczenie

W poprzednim modelu obserwacyjnym:

\[
g'_{\mu\nu}=\Omega^2g_{\mu\nu}
\]

zachowuje strukturę przyczynową, a przy odpowiednim przeskalowaniu gęstości zdarzeń zachowuje ich obserwowane zliczenia.

Dla lokalnego modelu 1+1:

\[
\rho'=\rho\,\Omega^{-2}.
\]

Zmiana wspólnej skali może być również skompensowana przez nieznany współczynnik kalibracji zegara.

Poprzednie wyniki:

| Układ pomiarowy | Ranga |
|---|---:|
| Całe równoległe trajektorie | 3/6 |
| Trajektorie podzielone na odcinki | 6/6 |
| Wspólny nieznany współczynnik kalibracji | 6/7 |
| Zliczenia i zegary z nieznaną gęstością oraz kalibracją | 12/13 |
| Dodatkowa niezależna kalibracja | 13/13 |

Źródło:

`SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/clock-volume-tomography-readout.md`

## 13.2. Zadania

1. Zdefiniować osobno licznik aktualizacji grafu, parametr Hamiltonianu, czas dyfuzji i wskazanie zegara.
2. Dla każdego proponowanego zegara wskazać obserwablę wewnętrzną, sposób jej odczytu i niezależną kalibrację.
3. Zbudować tabelę równoważności: które zmiany parametrów zachowują wszystkie obserwacje.
4. Wskazać kalibrację niezbędną do pomiaru dimensionless stosunków czasu oraz skali.
5. Przygotować ilościowy plan niezależnego pomiaru co najmniej dwóch różnych procesów na wspólnej trajektorii.
6. Zweryfikować, czy proponowany eksperyment zawiera niezależnie zmierzoną ścieżkę, prędkość, fazę zegara i model strat.

Bez rzeczywistych danych pakiet kończy się raportem identyfikowalności i listą brakujących pomiarów. Nie zastępujemy danych symulowanym potwierdzeniem fizycznym.

## 13.3. Obowiązkowy audyt istniejącej rozbieżności

`time-matters/tests/test_calibration_transfer.py::test_transfer_and_discovery_control`

Dotychczas:

- Ziarno 30: rozmiar rodziny 70 zamiast archiwalnych 68.
- Trzy zależne obserwable również ulegają niewielkiej zmianie.
- Wynik zbiorczy: 100 kwalifikujących się przypadków, 67 wygranych, 0 remisów.
- 39 wcześniejszych testów ukierunkowanych przeszło.
- Pełny natywny zestaw testów pozostaje niezaliczony i nieukończony.

Agent wykonuje:

```bash
cd /home/ppotepa/git/labs/physics/time-matters

OPENBLAS_NUM_THREADS=1 \
OMP_NUM_THREADS=1 \
PYTHONPATH=src \
python -m pytest -q tests/test_calibration_transfer.py
```

Następnie analizuje bezpośrednio:

```text
directions/d1-duration/calibration-transfer/reproduce.py
```

W szczególności funkcję `InferenceGrid.calibrate_counts`.

Należy porównać dla ziarna 30:

- podpisy i wartości próbek wejściowych;
- progi `er`, `es`;
- odległości kandydatów od progów;
- konkretne konfiguracje niewłączone w poprzednim wyniku;
- wersje NumPy i SciPy.

Zapisać rozbieżność i wpływ na rezultat badawczy. Korekta archiwalnego wyniku wymaga ustalenia przyczyny, a nie zwiększenia tolerancji w teście.

---

# 14. MG2-09 — testy efektywnej symetrii Lorentza

**Agent C wraz z koordynatorem.**

**Warunek:** poprzednie bramki geometryczne, dynamiczne i identyfikowalności dostarczają użytecznych artefaktów.

Nie uruchamiamy kosztownych eksperymentów potwierdzających relatywistyczną dynamikę, jeśli nie istnieje jeszcze poprawnie zdefiniowany parametr fizycznej propagacji.

## Etap A. Efektywna geometria przestrzenna

Z odległości relacyjnych rekonstruujemy kandydackie lokalne układy współrzędnych wyłącznie do pomiarów.

- 32 niezależne lokalne obszary.
- Do 64 punktów na obszar.
- Dopasowanie metryczne dla wymiarów 1–6.
- Osobne dane do sprawdzenia odległości.
- Porównanie błędów między wymiarami i rozmiarami.

Wymagamy, żeby wybór wymiaru był stabilny i wynikał z jakości danych.

Układ współrzędnych nie może być następnie podawany do modelu jako rzekomo fundamentalnie wyprowadzona własność.

## Etap B. Dyspersja

Po określeniu niezależnej skali przestrzennej sprawdzamy:

\[
\omega_a^2=m_a^2+
\mathbf k^T C_a\mathbf k+
\text{poprawki wyższych rzędów}.
\]

Dla każdego sektora mierzymy:

- efektywną przerwę;
- tensor współczynników gradientowych \(C_a\);
- izotropię;
- zależność od kierunku;
- stabilność w kolejnych przedziałach skali.

Wspólny niski stożek wymaga zgodności odpowiednich tensorów kinetycznych po ich jawnej normalizacji.

## Etap C. Stabilność

Badamy:

- różne mikroskopowe prędkości;
- perturbacje struktury grafu;
- zmianę siły oddziaływania;
- różne stany początkowe;
- zachowanie dwóch niezależnych niskoenergetycznych modów.

Dopiero po tym rozważamy dokładniejsze analizy symetrii operatorów, oddziaływań, transformacji pomiędzy układami i poprawek kwantowych.

Przepływ różnych prędkości w kierunku wspólnej wartości występuje w określonych znanych modelach teorii pola. Powinny być kontrolami porównawczymi dla proponowanego mechanizmu. [Roy, Juričić i Herbut — emergentna symetria Lorentza](https://arxiv.org/abs/1510.07650).

## Etap D. Pełne kryterium

Do zgłoszenia emergencji Lorentza wymagamy:

1. Niezależnej kalibracji przestrzeni i czasu.
2. Dwóch lub więcej niezależnych sektorów materii.
3. Wspólnej charakterystycznej propagacji.
4. Izotropowej niskoenergetycznej dyspersji.
5. Stabilności wobec perturbacji.
6. Zgodności transformacji i niezmienników.
7. Kontroli oddziaływań.
8. Porównania ewentualnych odchyleń z właściwymi ograniczeniami eksperymentalnymi.

Jeżeli warunki nie są spełnione, formułujemy wyłącznie uzyskane, ograniczone twierdzenie o modelu.

---

# 15. MG2-10 — niezależna recenzja i dokumentacja

**Właściciel:** koordynator.

Każdy agent po zakończeniu eksperymentu dostarcza:

## Raport

1. Pytanie badawcze.
2. Co było założeniem.
3. Co zostało wyprowadzone.
4. Co zostało obliczone.
5. Co udało się niezależnie odtworzyć.
6. Kontrole pozytywne i negatywne.
7. Które hipotezy zostały wykluczone w zadanym zakresie.
8. Pozostałe nierozstrzygnięte alternatywy.
9. Ograniczenia numeryczne i matematyczne.
10. Najbardziej dyskryminujący następny eksperyment.

## Kontrola zmian

Koordynator sprawdza:

- Czy protokół poprzedza wyniki.
- Czy wszystkie zapowiedziane komórki są obecne lub jawnie oznaczone jako niewykonane.
- Czy wyników negatywnych nie pominięto.
- Czy wszystkie hashe się zgadzają.
- Czy niezależna recenzja faktycznie pochodzi z innej implementacji lub wyprowadzenia.
- Czy graf zależności nadal jest acykliczny.
- Czy nie awansowano statusów bez odpowiedniej podstawy.
- Czy testy repozytorium mają udokumentowany rzeczywisty wynik.

Dla STO należy wykonać natywne testy oraz ponownie sprawdzić odsyłacze dokumentacji. Poprzedni punkt odniesienia to 212 zaliczonych testów i 2 pominięte.

## Miejsca zapisu

Wyniki naukowe:

```text
SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-next/
```

Indeks wyników:

```text
SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time.md
```

Graf decyzji:

```text
clickbytes/physics/MIDDLEGROUND_GRAPH.json
```

Nowa dokumentacja koordynacji:

```text
clickbytes/physics/MIDDLEGROUND_NEXT_CAMPAIGN_PLAN.md
clickbytes/physics/MIDDLEGROUND_NEXT_CAMPAIGN_READOUT.md
```

## Przekazanie do pozostałych projektów

Po zakończeniu kampanii koordynator przedstawia użytkownikowi listę proponowanych aktualizacji:

| Projekt | Kiedy otrzymuje wynik |
|---|---|
| objectivity | Gdy rezultat zmienia interpretację niezmienników, geometrii lub dynamiki |
| time-matters | Gdy rezultat dotyczy czasu, kalibracji, dyspersji lub clock no-go |
| SEED-G | Gdy powstaje nowa relacja matematyczna albo kontrprzykład wymagający zapisu w grafie wiedzy |
| PRISM | Gdy pojawia się test identyfikowalności albo rozróżnienia modeli |
| FRACTALS | Gdy powstaje użyteczny i zweryfikowany algorytm geometryczny lub wzorzec obliczeniowy |

Dalsza dystrybucja następuje po akceptacji użytkownika. Dokumentacja w repozytorium źródłowym jest wykonywana przy każdej iteracji.

---

# 16. Reguły decyzji po eksperymentach

| Wynik | Następne działanie |
|---|---|
| Geometria zanika po małej perturbacji | Zbadać mechanizm stabilizacji lub inną regułę wzrostu. |
| D i T mają nierozróżnialne plateau | Poszukać dodatkowych obserwabli transportowych i strukturalnych. |
| Materia zmienia wyłącznie proporcje gadgetów | Odrzucić interpretację głębszego sprzężenia w badanym modelu. |
| Koherencja zmienia grafy, ale faworyzuje klastry | Zachować wynik o interferencji i odrzucić geometryczną interpretację. |
| Brak stabilnego obszaru krytycznego | Zamknąć test w badanej siatce parametrów. |
| Geometria jest stabilna, ale sektory mają różne \(z\) | Badać niezależny mechanizm dynamiki pól. |
| \(z\approx1\), ale tylko jeden mod pozostaje bezmasowy | Odrzucić wniosek o uniwersalnej propagacji. |
| Wspólne propagowanie zależy od dokładnego dostrojenia | Zbadać dynamikę ochrony lub odtworzenia symetrii. |
| Kalibracja czasu i skali pozostaje nieidentyfikowalna | Wyjaśnić brakujący niezależny standard. |
| Wszystkie bramki przechodzą | Rozpocząć szczegółowe testy pełnej efektywnej symetrii Lorentza. |

---

# 17. Pierwsze polecenia dla agentów po uruchomieniu

**Koordynator:** wykonaj MG2-00, przygotuj protokoły, przydziel pakiety i zarejestruj graf nowych zadań.

**Agent A:** rozpocznij MG2-01 od reprodukcji jednego istniejącego przypadku D/T, implementacji dokładnego generatora lokalnych perturbacji i kontroli zachowania stopni. Następnie uruchom niezależne historie geometryczne.

**Agent B:** wykonaj MG2-02, enumerując dokładne funkcje podziału D/T, uzyskaj matematyczną regułę sprzężenia i oddaj ją do niezależnego sprawdzenia. Rozpocznij MG2-03 po zatwierdzeniu lokalnych kontroli.

**Agent C:** wykonaj MG2-04. Zweryfikuj pełną przestrzeń Hilberta, Hamiltonian, przypadki zerowego sprzężenia i nietrywialną interferencję. Przygotuj matematyczne podstawy MG2-06.

Najpierw porównujemy mechanizmy na małych układach, następnie zwiększamy rozmiar i koszt obliczeń zgodnie z bramkami.

**Ostateczny cel kampanii:** otrzymać uzasadnioną odpowiedź, które elementy geometrii, dynamiki materii, przygotowania kwantowego, skali i czasu można wyprowadzić ze wspólnej lokalnej reguły oraz jakie dodatkowe mechanizmy nadal są konieczne.

