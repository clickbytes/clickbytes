# Physics Lab i sąsiednie domeny

Stan na 2026-12-12. Porównanie publicznych repozytoriów [clickbytes](https://github.com/clickbytes?tab=repositories) z [domains.json](https://github.com/clickbytes/clickbytes/blob/HEAD/domains.json) i lokalnym indeksem Git. Obejmuje 49 publicznych repozytoriów, z czego 46 przypisano w rejestrze. Przejrzano początki README 46 repozytoriów. Dla md2-markdown-rs i md2-llms-txt podstawą jest rejestr. FEVER pozostaje bez klasyfikacji. To przegląd zakresu projektów, bez weryfikacji wyników naukowych.

## Obecny podział publicznych repozytoriów

| Domena | Liczba | Repozytoria |
| --- | ---: | --- |
| physics | 13 | [SEED](https://github.com/clickbytes/SEED), [dessert](https://github.com/clickbytes/dessert), [AVED](https://github.com/clickbytes/AVED), [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY), [time-matters](https://github.com/clickbytes/time-matters), [time-matters-paradox-studies](https://github.com/clickbytes/time-matters-paradox-studies), [time-will-tell](https://github.com/clickbytes/time-will-tell), [mass-confusion](https://github.com/clickbytes/mass-confusion), [NICEIL](https://github.com/clickbytes/NICEIL), [SEED-G](https://github.com/clickbytes/SEED-G), [PRISM](https://github.com/clickbytes/PRISM), [ASAP](https://github.com/clickbytes/ASAP), [TRUTH](https://github.com/clickbytes/TRUTH) |
| astrophysics | 3 | [quasars](https://github.com/clickbytes/quasars), [GERG](https://github.com/clickbytes/GERG), [BABE](https://github.com/clickbytes/BABE) |
| origins | 9 | [recurrent-abiogenesis](https://github.com/clickbytes/recurrent-abiogenesis), [recurrent-abiogenesis-supplement](https://github.com/clickbytes/recurrent-abiogenesis-supplement), [lifeform-wannabies](https://github.com/clickbytes/lifeform-wannabies), [fate-of-carbon](https://github.com/clickbytes/fate-of-carbon), [half-life-3](https://github.com/clickbytes/half-life-3), [half-life-3-demo](https://github.com/clickbytes/half-life-3-demo), [reasoning-trail](https://github.com/clickbytes/reasoning-trail), [origins-of-organization](https://github.com/clickbytes/origins-of-organization), [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE) |
| computation | 5 | [NOVA](https://github.com/clickbytes/NOVA), [NOVA-X](https://github.com/clickbytes/NOVA-X), [MATTER](https://github.com/clickbytes/MATTER), [FRACTALS](https://github.com/clickbytes/FRACTALS), [LAMB](https://github.com/clickbytes/LAMB) |
| systems | 6 | [MOSAIC](https://github.com/clickbytes/MOSAIC), [SENSILICA](https://github.com/clickbytes/SENSILICA), [RELIVE](https://github.com/clickbytes/RELIVE), [powershellx](https://github.com/clickbytes/powershellx), [UUL](https://github.com/clickbytes/UUL), [POSTPAPER](https://github.com/clickbytes/POSTPAPER) |
| tooling | 8 | [md-squared](https://github.com/clickbytes/md-squared), [md2-commonmark-spec](https://github.com/clickbytes/md2-commonmark-spec), [md2-llms-txt](https://github.com/clickbytes/md2-llms-txt), [md2-markdown-rs](https://github.com/clickbytes/md2-markdown-rs), [md2-repomix](https://github.com/clickbytes/md2-repomix), [clickbytes.github.io](https://github.com/clickbytes/clickbytes.github.io), [prompt-syntax-operators](https://github.com/clickbytes/prompt-syntax-operators), [model-context-language](https://github.com/clickbytes/model-context-language) |
| lab | 2 | [research-boilerplate](https://github.com/clickbytes/research-boilerplate), [LINKZ](https://github.com/clickbytes/LINKZ) |
| Poza rejestrem | 3 | [clickbytes](https://github.com/clickbytes/clickbytes), [omnithreads](https://github.com/clickbytes/omnithreads), [FEVER](https://github.com/clickbytes/FEVER) |

clickbytes pełni funkcję nadrzędnego indeksu. OmniThreads pasuje do tooling jako środowisko projektowania oprogramowania. Dla FEVER GitHub zwraca rozmiar 0 i nie uzyskano README.

## Proponowany zakres Physics Lab

| Program | Projekty | Odpowiedzialność |
| --- | --- | --- |
| Parametry i oddziaływania | SEED, dessert, AVED, NICEIL | SEED bada pochodzenie parametrów, dessert testuje hipotezę pustyni, AVED bada sektor skalarny, NICEIL modele jądrowe. |
| Czas i opis fizyczny | SPECIAL-THEORY-OF-OBJECTIVITY, time-matters, time-matters-paradox-studies, time-will-tell, mass-confusion | Oddzielić wyniki o niezmienniczości i dynamice zegarów od zastosowań do paradoksów i hipotez o losowości. |
| Zależności i pomiar | SEED-G, PRISM, TRUTH | SEED-G opisuje zależności równań, PRISM bada rozróżnialność parametrów, TRUTH projektuje pomiar. |

Proponuję przypisać ASAP do Astrophysics Lab, jeśli o przynależności decyduje główne pytanie z README o odtwarzanie historii materii z widm galaktyk. Jeśli priorytetem stanie się ogólna teoria błędów pomiaru, utrzymać obecny wpis w physics. W obu wariantach TRUTH korzysta z analizy utraty informacji w ASAP.

## Powiązania między labami

| Projekt poza physics | Związek | Decyzja |
| --- | --- | --- |
| GERG, BABE, quasars | GERG rekonstruuje stan galaktyk, BABE bada ich początki, quasars wywodzi się z SEED. | Zachować w astrophysics. Porównać dane i kryteria oceny GERG i ASAP przed współdzieleniem obliczeń. |
| FRACTALS | README opisuje plan silnika i hipotezy o skalach. PRISM wskazuje te hipotezy jako wejście do testów. | Silnik w computation. W physics rejestrować testy i ich założenia. Brak gotowego silnika według README. |
| origins-of-organization, half-life-3, fate-of-carbon | Transport fizyczny, datowanie i wymiana węgla w pytaniach o organizację materii. | Zachować w origins. Współdzielić konkretne modele lub metody pomiaru po porównaniu założeń. |
| NOVA-X, SENSILICA | Potencjalne metody redukcji obliczeń i przetwarzania sygnałów. | Brak podstaw do przeniesienia. Wymaga konkretnego wspólnego testu. |
| MATTER | Rejestr opisuje model wiedzy w kontekście. Nazwa pojawia się też w diagramie PRISM. | Wyjaśnić znaczenie odwołania w PRISM przed uznaniem zależności fizycznej. |

## Lokalna kolejność porządkowania

1. BABE występuje w physics i astrophysics z tym samym origin, ale na różnych commitach (odpowiednio fe30eb2 i 5b125bc). Porównać historię i zachować unikatowe prace przed konsolidacją. Rejestr wskazuje astrophysics.
2. Traktować asap-b0-pilot jako eksperyment ASAP, a TRUTH-X jako lokalną pracę nad odczytem TRUTH. Zachować protokoły i historię. Nie ma jeszcze przesłanek do tworzenia kolejnych labów.
3. Dla każdej domeny generować z domains.json listę projektów i powiązań z innymi domenami. Korzystać z istniejących STATUS.md i QUEUE.md. Dla każdego powiązania zapisać źródło, odbiorcę, konkretny wynik lub zbiór danych i wersję. Oddzielić planowane zależności od użytych.
4. Submoduł przypisać raz do domeny głównej. W innych domenach stosować odnośniki. Osobne repozytorium dla labu ma sens, gdy wymaga niezależnego wersjonowania lub uprawnień.
