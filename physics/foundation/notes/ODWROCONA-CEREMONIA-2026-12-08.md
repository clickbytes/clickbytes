# Odwrócona ceremonia: dekoder SEED czytany od dołu

*2026-12-08. Kontynuacja FOUNDATION-SEED-2026-12-08.md. Liczby z sekcji 4 policzone na przebiegu RG z iteracji 134 (`rge134.py`, trzy pętle, $g_1,g_2,g_3,y_t,\lambda_H$, od 173.34 GeV do $M_{Pl}=1.22\times10^{19}$ GeV).*

## 0. Co odwracamy

Dotąd zależność szła z góry na dół:

$$\text{SEED} \xrightarrow{\ \text{FOUNDATION}\ } s_{UV} \xrightarrow{\ \Phi_{M_{Pl}\to\mu}\ } g(\mu) \xrightarrow{\ R\ } O .$$

Ziarno i warunek w punkcie Plancka są wejściem. Pomiary $O$ są wyjściem. Odwrócenie oznacza, że **pomiary stają się wejściem, a FOUNDATION staje się testem**, nie założeniem. Odwracamy też drugą zależność: „generator implikuje mosty” zamieniamy na pytanie, kiedy mosty implikują generator.

## 1. Ceremonia w przód, zapisana formalnie

| Element | Symbol | Znaczenie |
| --- | --- | --- |
| przestrzeń ziaren | $\mathcal S \subset \mathbb R^n$ | wartości sprzężeń przy $M_{Pl}$ ($n=5$ w sektorze $g_1,g_2,g_3,y_t,\lambda_H$; 33 w pełnym inwentarzu) |
| klucz | $F:\mathcal S\to\mathbb R^k$ | warunki FOUNDATION, np. $F_1=\lambda_H$, $F_2=\beta_{\lambda_H}$ |
| rozmaitość klucza | $\mathcal M_F=\{s:F(s)=0\}$ | wymiar $n-k$, jeśli warunki są niezależne ($\operatorname{rank}\,\partial F = k$) |
| kanał | $\Phi^{D}_{M_{Pl}\to\mu}$ | przepływ RG przez pustynię; $D$ = nieznane progi i nowa fizyka |
| odczyt | $R$ | przejście od sprzężeń do mas biegunowych i stosunków |
| koder (generator) | $G = R\circ\Phi^D\circ\iota_F$ | $\iota_F$ = zanurzenie $\mathcal M_F\hookrightarrow\mathcal S$ |

Generator działa na rozmaitości wymiaru $n-k$, a pomiarów jest $n$. Jego obraz $G(\mathcal M_F)$ ma więc kowymiar $k$ w przestrzeni obserwabli. **Liczba przewidywań to $k$.** Każde przewidywanie jest mostem $B_j(O)=0$, czyli równaniem obrazu.

## 2. Ceremonia odwrócona

Przepływ RG w przestrzeni sprzężeń to rozwiązanie równania różniczkowego zwyczajnego $\mu\,dg/d\mu=\beta(g)$. Takie rozwiązanie jest dyfeomorfizmem, więc odwrotność istnieje dokładnie:

$$\Phi_{\mu\to M_{Pl}} = \Phi_{M_{Pl}\to\mu}^{-1}.$$

Numerycznie: $J_{\downarrow}J_{\uparrow}=I$ z dokładnością $1.5\times10^{-8}$.

Dekoder:

$$E = \Phi^{D}_{\mu\to M_{Pl}}\circ R^{-1}:\ O\ \mapsto\ \hat s_{UV}.$$

Klucz przestaje być wejściem i staje się **resztą**:

$$\rho(O;D) = F\bigl(E(O)\bigr) \in \mathbb R^k .$$

FOUNDATION jest prawdziwe, gdy $\rho = 0$ w granicach błędu. Dla $F_1=\lambda_H$ ta reszta to dokładnie miernik z projektu dessert: $\rho_1=\lambda_H(M_{Pl})=\lambda_{SM}(M_{Pl})+D$. **Odwrócona ceremonia już istnieje: to jest pustynia.** SEED to koder, dessert to dekoder.

### Co dekoder widzi z $D$

Gdy $D$ jest małe, $\rho \approx \rho_{SM} + \partial_s F\cdot\delta s_D$. Z $k$ reszt da się odczytać tylko rzut $D$ na $k$ kierunków, które widzi klucz. Przy jednym warunku $F_1$ to jedna liczba. Dlatego w dessert $D$ jest skalarem, a studia P1–P12 mogą rozróżniać modele tylko przez ten jeden rzut. Do rozróżnienia więcej trzeba więcej warunków, i P13 (bieg sprzężeń cechowania jako drugi miernik) jest właśnie drugim kierunkiem.

## 3. Gdzie odwrócenie kosztuje: trzy kanały

Blisko punktu stałego przepływ się linearyzuje:

$$\delta g(\mu)=\sum_a c_a\,v_a\Bigl(\frac{\mu}{M_{Pl}}\Bigr)^{-\theta_a}.$$

Tutaj $\theta_a$ to wykładniki krytyczne; dla operatora wymiaru $d$ klasycznie $\theta = 4-d$. W dół (od $M_{Pl}$ do $\mu$) kierunek mnoży się przez $(M_{Pl}/\mu)^{\theta}$. W górę mnoży się przez odwrotność. Ta sama macierz Jacobiego daje więc dwa przeciwne problemy:

| Kanał | $\theta$ | W dół (koder) | W górę (dekoder) | Przykład |
| --- | --- | --- | --- | --- |
| istotny | $>0$ | wzmocnienie $(M_{Pl}/\mu)^{\theta}$: **dostrajanie** | ściśnięcie: wartość UV ustalona absurdalnie precyzyjnie | $m_H^2$: $\theta=2$, $(M_{Pl}/m_H)^2\approx10^{34}$; $\Lambda$: $\theta=4$, $(M_{Pl}/2.3\,\text{meV})^4\approx10^{123}$ |
| marginalny | $\approx0$ | logarytmy, czynniki rzędu 1–40 | dobrze postawiony | $g_i$, $y_t$, $\lambda_H$ (liczby niżej) |
| nieistotny | $<0$ | tłumienie $(\mu/M_{Pl})^{d-4}$: **odsprzężenie** | wzmocnienie błędu $10^{34}$ dla $d=6$: **nie do odczytania** | operatory wymiaru 6 i wyżej |

Z tego wynika symetria, którą da się wypowiedzieć jako twierdzenie o linearyzacji:

> **Przewidywalność w przód ⇔ niewykonalność odczytu w tył.** Kierunek nieistotny daje przewidywanie przy niskiej energii właśnie dlatego, że niska energia nic o nim nie mówi. Kierunek istotny jest wolnym parametrem w dół, ale w górę wyznacza się go z ogromną precyzją. Problem hierarchii i niemożność odtworzenia fizyki Plancka to ta sama macierz Jacobiego, czytana w dwie strony.

To samo z innej strony: liczba wolnych parametrów teorii (puste pole) to liczba kierunków istotnych, a liczba przewidywań to liczba kierunków nieistotnych, które FOUNDATION zamraża. Odwrócenie zamienia te dwie liczby rolami, ale ich suma się nie zmienia.

## 4. Liczby: sektor marginalny jest odwracalny

Macierz Jacobiego przepływu w dół, $J_\downarrow=\partial x_{IR}/\partial x_{UV}$, ze zmiennymi $x=(g_1^2,g_2^2,g_3^2,y_t^2,\lambda_H)$, wiersze IR, kolumny UV:

$$J_\downarrow=\begin{pmatrix}0.319&-0.001&-0.007&0.000&0\\-0.000&2.692&-0.039&0.001&0\\-0.003&-0.041&33.74&0.020&0\\0.118&1.024&17.52&2.840&0.007\\0.020&0.077&3.055&1.248&0.736\end{pmatrix}$$

- Wartości osobliwe: 38.2, 3.21, 2.35, 0.66, 0.32. Wskaźnik uwarunkowania 120, wyznacznik 60.
- Wniosek: **pustynia nie kasuje informacji o pięciu sprzężeniach marginalnych.** Dekoder jest dobrze postawiony. Najgorszy kierunek traci czynnik około 120, a nie $10^{34}$.
- Quasi-punkt stały Pendletona–Rossa widać jako ściśnięcie: $y_t(M_{Pl})$ od 0.38 do 1.0 (×2.6) daje $y_t(m_t)$ od 0.934 do 1.219 (×1.3); od 1.0 do 2.0 daje już tylko od 1.219 do 1.281. Duże $y_t$ w UV jest nieczytelne z IR. Przy obecnej wartości (0.38) ściśnięcie jest jeszcze łagodne.

Czułość miernika z dessert:

$$\frac{\partial\lambda_H(M_{Pl})}{\partial y_t(m_t)}=-1.13,\qquad \frac{\partial\lambda_H(M_{Pl})}{\partial\lambda_H(m_t)}=1.36 .$$

Przybliżenie $y_t\propto M_t$ daje około $-0.0061$ na GeV masy topu. Błąd $\sigma(M_t)=0.29$ GeV przenosi się więc na około 0.0018 w $\lambda_H(M_{Pl})$. To praktycznie budżet $B=0.0019$ z dessert. Różnica $172.57-170.8=1.8$ GeV daje około 0.011, czyli tyle, ile wynosiło $\lambda_H(M_{Pl})$ w iteracji 134. **Budżet pustyni to błąd masy topu przeniesiony dekoderem w górę.** Wartość $\lambda_H(M_{Pl})=-0.0144$ w tym przebiegu różni się od $-0.0106$ z iteracji 134, bo tutaj skala końcowa to $1.22\times10^{19}$ GeV. Zależy ona od tego, którą masę Plancka przyjąć.

## 5. Odwrócenie drugiej zależności: kiedy mosty dają generator

W przód: generator $G$ ⇒ wszystkie mosty $B_j(O)=0$, $j=1..k$.

W tył: zestaw mostów $\{B_j\}$ wyznacza generator tylko wtedy, gdy spełnione są trzy warunki:

1. **Niezmienniczość względem RG.** Zbiór $\{B=0\}$ musi być rozmaitością niezmienniczą przepływu: $\mathcal L_\beta B_j = \sum_i \beta_i\,\partial_i B_j = 0$ na $\{B=0\}$. Dla mostu postaci $g_i=f_i(\lambda)$ to dokładnie równanie redukcji Zimmermanna $\beta_i=\beta_\lambda f_i'$. Most, który zachodzi przy jednej skali, a nie spełnia tego warunku, to zbieg okoliczności przy skali $\mu^*$, a nie generator.
2. **Zgodność.** Różniczki $dB_j$ muszą być liniowo niezależne na całym zbiorze, a jego przecięcia z $\mathcal S$ nie mogą być puste. Wtedy jest to rozmaitość wymiaru $n-k$, którą można sparametryzować ziarnem.
3. **Liczenie.** Wymiar ziarna wynosi $n-k$. Każdy most wnosi co najwyżej jedno przewidywanie.

Bateria mostów z 2026-12-08 czytana tą miarą:
- Gatto–Sartori–Tonin ($\sqrt{m_d/m_s}=|V_{us}|$) jest w przybliżeniu niezmiennicza (stosunki mas lekkich kwarków biegną razem, $V_{us}$ prawie nie biegnie). Spełnia warunek 1, więc to jedyny kandydat na fragment generatora.
- b–τ i Georgi–Jarlskog przecinają 1 przy jednej skali, ale $\mathcal L_\beta B\neq0$. Nie podnoszą się do generatora.
- 26% losowych stosunków przecina 1 gdzieś po drodze. To liczbowa miara warunku 1: zbiegi przy jednej skali są tanie, a niezmienniczość nie.

## 6. Cała ceremonia w obu kierunkach

| Rola | W przód (SEED) | W tył (dessert) |
| --- | --- | --- |
| wejście | ziarno $s\in\mathcal M_F$ | pomiary $O\pm\Sigma_O$ |
| klucz | $F(s)=0$ narzucone | $\rho=F(E(O))$ zmierzone |
| kanał | $\Phi^D$ w dół | $(\Phi^D)^{-1}$ w górę |
| szum kanału | nieznane $D$ | ten sam, widoczny tylko jako rzut na $\partial F$ |
| suma kontrolna | mosty $B_j(O)=0$ | $\mathcal L_\beta B=0$ (czy most w ogóle może być kluczem) |
| niepewność | $\Sigma_O=J\Sigma_sJ^{T}$ | $\Sigma_s=J^{-1}\Sigma_OJ^{-T}$ |
| podpis (test uczciwości) | przewidywanie spoza dopasowania | reszta $\rho$ zapieczętowana przed nowym pomiarem $M_t$ |
| informacja tracona | nic w sektorze marginalnym | kierunki nieistotne, wzmocnienie $\sim10^{34}$ |

Rozkład a posteriori dekodera z FOUNDATION jako miękkim priorem:

$$p(s\mid O)\ \propto\ \exp\Bigl[-\tfrac12\bigl(O-G_D(s)\bigr)^{T}\Sigma_O^{-1}\bigl(O-G_D(s)\bigr)\Bigr]\ \exp\Bigl[-\tfrac{\|F(s)\|^2}{2\tau^2}\Bigr]\,p(D).$$

Przy $\tau\to0$ to ceremonia w przód (klucz twardy). Przy $\tau\to\infty$ to czysty dekoder (klucz tylko mierzony). Czynnik Bayesa między tymi granicami to ilościowa odpowiedź na pytanie, czy FOUNDATION jest prawdą.

## 7. Poprawki i co jest znane

- **Popraw mnie, jeśli tak myślisz:** odwrócenie samego biegu sprzężeń niczego nie zmienia fizycznie, bo równanie przepływu jest odwracalne. Nieodwracalne jest wilsonowskie całkowanie modów (twierdzenia c i a: Zamolodchikov 1986, Komargodski–Schwimmer 2011). To dlatego kierunki nieistotne giną. Sektor pięciu sprzężeń odwraca się bez straty.
- Utrata informacji w kierunkach nieistotnych to twierdzenie o odsprzężeniu (Appelquist–Carazzone 1975), nie nowy wynik.
- Dostrajanie jako czułość $\partial\ln O/\partial\ln s$ to miara Barbieriego–Giudice (1988). Tabela z sekcji 3 przepisuje ją w języku kodera i dekodera.
- Bieg „w górę” od pomiarów to standardowa analiza stabilności próżni (Buttazzo i in. 2013). Nowe jest tylko ujęcie: FOUNDATION jako klucz, dessert jako jego dekoder, mosty jako sumy kontrolne z warunkiem $\mathcal L_\beta B=0$.

## 8. Co da się policzyć dalej

1. Dołożyć do $J$ jeden operator wymiaru 6 (np. $|H|^6/M^2$) i pokazać liczbowo wartość osobliwą rzędu $10^{-34}$. To domyka tabelę z sekcji 3 rachunkiem, a nie tylko szacunkiem.
2. Policzyć $\mathcal L_\beta B$ dla każdego mostu z baterii przy trzech pętlach i ułożyć je według niezmienniczości, a nie według trafienia przy jednej skali.
3. Dla P13 policzyć drugi wiersz $\partial F$ (warunek cechowania) i sprawdzić, czy razem z $F_1$ daje rząd 2. Wtedy $D$ przestaje być skalarem.
4. Policzyć czynnik Bayesa z sekcji 6 dla $F_1$ i $F_2$ na obecnych danych $M_t$, $\alpha_s$, $M_H$.

## Na chłopski rozum

Dotąd było tak: wkładasz ziarno na górze, puszczasz w dół przez pustynię i patrzysz, co wychodzi. Odwrotnie: bierzesz to, co zmierzyliśmy na dole, i puszczasz w górę, a FOUNDATION przestaje być założeniem i staje się sprawdzianem. Okazuje się, że to już robisz: projekt pustyni jest właśnie tym odwróconym dekoderem. Rachunek mówi trzy rzeczy. Pięć głównych sprzężeń da się bez problemu odczytać w górę; pustynia ich nie zamazuje. Drobne, wysokoenergetyczne szczegóły fizyki Plancka są zamazane mniej więcej $10^{34}$ razy i nikt ich z dołu nie odczyta; to dlatego teoria może cokolwiek przewidzieć. A twój budżet 0.0019 to po prostu błąd masy topu przeniesiony w górę. Most między liczbami staje się prawdziwą regułą tylko wtedy, gdy trzyma się przy każdej energii, a nie przy jednej przypadkowej.

---

## Iteracja 2 (20:34)

**Operator wymiaru 6.** $c_6|H|^6/M_{Pl}^2$ zmienia $\lambda_H$ przy niskiej energii o $\delta\lambda\sim c_6\,v^2/M_{Pl}^2\approx4\times10^{-34}\,c_6$. Szósta wartość osobliwa macierzy Jacobiego to około $10^{-34}$, a uwarunkowanie rośnie ze 120 do około $10^{35}$. Szacunek z sekcji 3 się potwierdza.

**Niezmienniczość mostów** (jedna pętla, $t=\ln\mu$, jednostki $1/16\pi^2$):

| Most | $\mathcal L_\beta B$ | Przy $m_t$ | Przy $M_{Pl}$ | Niezmienniczy? | $B=0$? |
| --- | --- | --- | --- | --- | --- |
| GST $\sqrt{m_d/m_s}=\lvert V_{us}\rvert$ | $O(y_b^2,y_c^2)$ | $\sim10^{-6}$ | $\sim10^{-6}$ | tak | tak |
| Koide (leptony) | $O(y_\tau^2)$ | $\sim10^{-6}$ | $\sim10^{-6}$ | tak | nie (0.18%) |
| b–τ | $-\tfrac32y_t^2-8g_3^2+2g_1^2$ | −0.075 | −0.009 | nie | — |
| Georgi–Jarlskog $m_s/m_\mu$ | $-8g_3^2+2g_1^2$ | −0.066 | −0.007 | nie | — |
| $g_1=g_2$ | $\propto b_1g_1^4-b_2g_2^4$ | ≠0 | ≠0 | nie | — |

**Wynik strukturalny.** Na poziomie jednej pętli przepływ działa na masy jako mnożenie przez czynnik zależny tylko od ładunków cechowania. Most jest więc niezmienniczy wtedy i tylko wtedy, gdy zależy od stosunków mas o tych samych ładunkach (u/c/t, d/s/b, e/μ/τ) oraz od kątów mieszania, z dokładnością do poprawek Yukawy. To dokładnie około 13 liczb zapachu. **Generator złożony z mostów może istnieć tylko w sektorze zapachu.** Sprzężenia cechowania, $\lambda_H$, $y_t$ i stosunki między różnymi ładunkami mogą być ustalone tylko przez warunek w punkcie (FOUNDATION), a nie przez most.

**Bilans po dwóch iteracjach.**
- Sektor marginalny: dekodowalny, uwarunkowanie około 120. FOUNDATION daje tu co najwyżej $k$ przewidywań w punkcie ($F_1$, $F_2$).
- Sektor zapachu: jedyne miejsce na niezmiennicze mosty. Jeden działa (GST), jeden jest niezmienniczy, ale chybia (Koide).
- Sektor istotny ($m_H^2$, $\Lambda$): wolne parametry w dół, dostrajanie $10^{34}$ i $10^{123}$.
- Sektor nieistotny: niedekodowalny, $10^{-34}$.

**Następny krok:** grupy symetrii zapachu, których niezmienniki dają GST (np. tekstury Fritzscha, $U(2)$). Policzyć, ile z 13 liczb zapachu każda z nich zamienia w mosty, i porównać to z kontrolami losowymi.

---

## Iteracja 3 (20:35): przeszukanie sektora zapachu

**Przestrzeń.** 9 stosunków mas w obrębie sektora ładunku (u/c, c/t, u/t, d/s, s/b, d/b, e/μ, μ/τ, e/τ) × 10 wielkości mieszania (moduły CKM, $|V_{ub}/V_{cb}|$, $|V_{td}/V_{ts}|$, $\sin\theta_{12,13,23}$ PMNS) × 7 potęg ($\tfrac14,\tfrac13,\tfrac12,\tfrac23,1,\tfrac32,2$) = **630 kandydatów** na niezmienniczy most. Dane: FLAG ($m_s/m_{ud}=27.23$, $m_u/m_d=0.465$, $m_c/m_s=11.768$, $m_b/m_c=4.577$), PDG 2024 (CKM, masy leptonów), NuFIT 6.0 (NO), $m_c/m_t$ przy $m_t$ przybliżone jako 0.62/162.5.

**Wynik.**

| Próg $\lvert R-1\rvert$ | Trafienia | Oczekiwane przypadkiem |
| --- | --- | --- |
| 0.5% | 2 | 0.66 |
| 5% | 5 | ~6.6 |

- Trafienia poniżej 0.5%: $\sqrt{m_d/m_s}=\lvert V_{us}\rvert$ (R = 0.998, GST) oraz $m_c/m_t=\lvert V_{ub}\rvert$ (R = 0.999).
- Prawdopodobieństwo co najmniej dwóch trafień przypadkiem: $P(\ge2\mid0.66)\approx0.14$.
- Drugie trafienie jest pozorne, bo błędy wejść są rzędu 3–5% ($m_c(m_t)$, rozbieżność inkluzywne/ekskluzywne w $V_{ub}$). Także GST przy realnym błędzie $m_s/m_d$ (~1.3%) jest mniej ostre, niż wygląda.

**Poprawka do iteracji wcześniejszych:** p ≈ 0.0003 dla GST z baterii mostów to p dla jednej relacji wskazanej z góry. Po uwzględnieniu przeszukania całej przestrzeni zapachu same liczby nie wyróżniają GST. Broni się ona tylko teoretycznym powodem: zerem w elemencie (1,1) macierzy mas kwarków dolnych (Weinberg 1977, Fritzsch 1977).

**Znane symetrie zapachu na tych samych danych:**

| Model | Most | R | Status |
| --- | --- | --- | --- |
| Fritzsch, 6 zer | $\lvert V_{cb}\rvert=\lvert\sqrt{m_s/m_b}-\sqrt{m_c/m_t}\rvert$ | ≥ 1.8 | wykluczony (znane) |
| minimalne $U(2)$ | $\lvert V_{ub}/V_{cb}\rvert=\sqrt{m_u/m_c}$ | 0.48 | wykluczony (znane) |
| minimalne $U(2)$ | $\lvert V_{td}/V_{ts}\rvert=\sqrt{m_d/m_s}$ | 1.09 | odchylenie ~9% |
| zero (1,1) w sektorze d | GST | 0.998 | przeżywa |

**Bilans.** W sektorze zapachu jest jedno uzasadnione zero tekstury i dokładnie jeden most. Proste symetrie, które dawałyby więcej mostów, są wykluczone. Tekstury z czterema zerami przeżywają, ale mają tyle parametrów, ile obserwabli, więc niczego nie przewidują.

**Następny krok:** policzyć dokładnie liczbę przewidywań tekstur z 4 zerami (Xing–Zhang) i modeli z modularną symetrią zapachu (Feruglio 2017), w których same stosunki mas wynikają z jednego modułu τ. To jest ten sam schemat co FOUNDATION: jeden „punkt” w przestrzeni modułów ustala wiele liczb.
