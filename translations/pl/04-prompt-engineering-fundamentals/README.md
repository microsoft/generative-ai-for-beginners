# Podstawy inżynierii promptów

[![Podstawy inżynierii promptów](../../../translated_images/pl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Wprowadzenie
Ten moduł omawia podstawowe pojęcia i techniki tworzenia skutecznych promptów dla generatywnych modeli AI. Sposób formułowania promptu dla LLM również ma znaczenie. Starannie opracowany prompt może zapewnić lepszą jakość odpowiedzi. Ale co dokładnie oznaczają takie pojęcia jak _prompt_ i _inżynieria promptów_ ? I jak mogę ulepszyć _dane wejściowe_ promptu, który wysyłam do LLM? Na te pytania spróbujemy odpowiedzieć w tym rozdziale i następnym.

_Generatywna AI_ potrafi tworzyć nowe treści (np. tekst, obrazy, dźwięk, kod itp.) w odpowiedzi na prośby użytkowników. Osiąga to za pomocą _dużych modeli językowych_ takich jak GPT firmy OpenAI z serii („Generative Pre-trained Transformer”) , trenowanych do pracy z językiem naturalnym i kodem.

Użytkownicy mogą teraz wchodzić w interakcje z tymi modelami, korzystając ze znanych rozwiązań, takich jak czat, bez konieczności posiadania wiedzy technicznej ani przeszkolenia. Modele te działają w oparciu o _prompty_ — użytkownicy wysyłają tekstowe dane wejściowe, czyli (prompt) , i otrzymują odpowiedź AI, czyli (uzupełnienie). Następnie mogą prowadzić z AI rozmowę w wielu turach, iteracyjnie dopracowując prompt, aż odpowiedź spełni ich oczekiwania.

„Prompty” stają się teraz głównym _interfejsem programistycznym_ aplikacji generatywnej AI: wskazują modelom, co mają robić, i wpływają na jakość zwracanych odpowiedzi. „Inżynieria promptów” to szybko rozwijająca się dziedzina badań, która koncentruje się na _projektowaniu i optymalizacji_ promptów, aby na dużą skalę uzyskiwać spójne i wysokiej jakości odpowiedzi.

## Cele nauki

W tej lekcji dowiemy się, czym jest inżynieria promptów, dlaczego ma znaczenie i jak tworzyć skuteczniejsze prompty dostosowane do danego modelu i celu aplikacji. Poznamy kluczowe pojęcia i sprawdzone praktyki dotyczące inżynierii promptów, a także interaktywne środowisko „piaskownicy” w Jupyter Notebook, w którym zobaczymy zastosowanie tych pojęć na rzeczywistych przykładach.

Po ukończeniu tej lekcji będziemy potrafili:

1. Wyjaśnić, czym jest inżynieria promptów i dlaczego ma znaczenie.
2. Opisać elementy promptu i sposób ich wykorzystania.
3. Poznać sprawdzone praktyki i techniki inżynierii promptów.
4. Zastosować poznane techniki na rzeczywistych przykładach, korzystając z punktu końcowego OpenAI.

## Kluczowe terminy

Inżynieria promptów: praktyka projektowania i udoskonalania danych wejściowych, które kierują modelami AI tak, aby generowały pożądane wyniki.
Tokenizacja: proces dzielenia tekstu na mniejsze jednostki zwane tokenami, które model może rozumieć i przetwarzać.
LLM dostrojone instrukcjami: duże modele językowe (LLM) dostrojone za pomocą konkretnych instrukcji w celu poprawy trafności i przydatności odpowiedzi.

## Środowisko ćwiczeniowe

Inżynieria promptów jest obecnie bardziej sztuką niż nauką. Najlepszym sposobem na rozwinięcie intuicji w tej dziedzinie jest _więcej ćwiczyć_ i stosować metodę prób i błędów, łącząc wiedzę ekspercką z danej dziedziny z zalecanymi technikami i optymalizacjami dostosowanymi do konkretnego modelu.

Jupyter Notebook dołączony do tej lekcji udostępnia _piaskownicę_ — środowisko, w którym możesz wypróbowywać poznane zagadnienia na bieżąco lub w ramach wyzwania programistycznego na końcu. Aby wykonać ćwiczenia, potrzebujesz:

1. **Klucza API Azure OpenAI** — punktu końcowego usługi dla wdrożonego LLM.
2. **Środowiska uruchomieniowego Python** — w którym można uruchomić Notebook.
3. **Lokalnych zmiennych środowiskowych** - _wykonaj teraz kroki [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) i przygotuj się do pracy_.

Notebook zawiera _początkowe_ ćwiczenia, ale zachęcamy do dodania własnych sekcji _Markdown_ (z opisem) oraz _Code_ (z promptami) aby wypróbować więcej przykładów lub pomysłów i rozwinąć intuicję dotyczącą projektowania promptów.

## Ilustrowany przewodnik

Chcesz poznać ogólny zarys zagadnień omawianych w tej lekcji, zanim zaczniesz? Zajrzyj do tego ilustrowanego przewodnika, który przedstawia główne tematy oraz kluczowe wnioski do rozważenia przy każdym z nich. Plan lekcji prowadzi od zrozumienia podstawowych pojęć i wyzwań po sposoby radzenia sobie z nimi za pomocą odpowiednich technik i sprawdzonych praktyk inżynierii promptów. Pamiętaj, że sekcja „Zaawansowane techniki” w tym przewodniku dotyczy treści omawianych w _następnym_ rozdziale tego programu nauczania.

![Ilustrowany przewodnik po inżynierii promptów](../../../translated_images/pl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Nasz startup

Porozmawiajmy teraz o tym, jak _ten temat_ wiąże się z misją naszego startupu, której celem jest [wprowadzanie innowacji AI do edukacji](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chcemy tworzyć aplikacje oparte na AI wspierające _spersonalizowaną naukę_ — zastanówmy się więc, jak różni użytkownicy naszej aplikacji mogliby „projektować” prompty:

- **Administratorzy** mogliby poprosić AI o _analizę danych dotyczących programu nauczania w celu wykrycia luk w omawianych treściach_. AI może podsumować wyniki lub zwizualizować je za pomocą kodu.
- **Nauczyciele** mogliby poprosić AI o _przygotowanie planu lekcji dla określonej grupy odbiorców i tematu_. AI może stworzyć spersonalizowany plan w określonym formacie.
- **Uczniowie** mogliby poprosić AI o _pomoc w nauce trudnego przedmiotu_. AI może teraz wspierać uczniów, proponując lekcje, wskazówki i przykłady dopasowane do ich poziomu.

To zaledwie wierzchołek góry lodowej. Zajrzyj do [Promptów dla edukacji](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — biblioteki promptów typu open source opracowanej przez ekspertów w dziedzinie edukacji — aby poznać więcej możliwości! _Wypróbuj niektóre z tych promptów w piaskownicy lub skorzystaj z OpenAI Playground i zobacz, co się stanie!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Czym jest inżynieria promptów?

Zaczęliśmy tę lekcję od zdefiniowania **inżynierii promptów** jako procesu _projektowania i optymalizacji_ tekstowych danych wejściowych (promptów) w celu uzyskiwania spójnych i wysokiej jakości odpowiedzi (uzupełnień) dostosowanych do celu aplikacji i modelu. Możemy potraktować ten proces jako dwuetapowy:

- _projektowanie_ początkowego promptu dla danego modelu i celu
- _udoskonalanie_ promptu w kolejnych iteracjach, aby poprawić jakość odpowiedzi

Jest to proces prób i błędów, który wymaga intuicji i wysiłku użytkownika, aby uzyskać optymalne wyniki. Dlaczego jest więc ważny? Aby odpowiedzieć na to pytanie, musimy najpierw zrozumieć trzy pojęcia:

- _Tokenizacja_ — jak model „widzi” prompt
- _Podstawowe LLM_ — jak model bazowy „przetwarza” prompt
- _LLM dostrojone instrukcjami_ — jak model może teraz rozpoznawać „zadania”

### Tokenizacja

LLM widzi prompty jako _sekwencję tokenów_ , przy czym różne modele (lub wersje modelu) mogą tokenizować ten sam prompt na różne sposoby. Ponieważ LLM-y są trenowane na tokenach, (a nie na surowym tekście), sposób tokenizacji promptów bezpośrednio wpływa na jakość wygenerowanej odpowiedzi.

Aby zyskać intuicję, jak działa tokenizacja, wypróbuj narzędzia takie jak [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) pokazany poniżej. Wklej swój prompt i zobacz, jak zostanie podzielony na tokeny, zwracając uwagę na sposób obsługi białych znaków i znaków interpunkcyjnych. Pamiętaj, że ten przykład przedstawia starszy model LLM (GPT-3) — nowszy model może więc dać inny wynik.

![Tokenizacja](../../../translated_images/pl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Pojęcie: modele bazowe

Po tokenizacji promptu głównym zadaniem [„podstawowego LLM”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (lub modelu bazowego) jest przewidywanie kolejnego tokenu w sekwencji. Ponieważ LLM-y są trenowane na ogromnych zbiorach tekstów, dobrze rozpoznają statystyczne zależności między tokenami i potrafią dość pewnie przewidywać kolejny token. Pamiętaj, że nie rozumieją _znaczenia_ słów w prompcie ani tokenie — widzą jedynie wzorzec, który mogą „uzupełnić” na podstawie kolejnego przewidywania. Mogą kontynuować przewidywanie sekwencji, aż do przerwania przez użytkownika lub spełnienia wcześniej określonego warunku.

Chcesz zobaczyć, jak działa uzupełnianie na podstawie promptu? Wprowadź powyższy prompt w [środowisku Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) z ustawieniami domyślnymi. System jest skonfigurowany tak, by traktować prompty jako prośby o informacje, więc powinno pojawić się uzupełnienie zgodne z tym kontekstem.

A co, jeśli użytkownik chciałby otrzymać konkretny wynik spełniający określone kryteria lub cel zadania? Właśnie tutaj z pomocą przychodzą _dostrojone instrukcjami_ LLM-y.

![Uzupełnianie czatu przez podstawowy LLM](../../../translated_images/pl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Pojęcie: LLM dostrojone instrukcjami

LLM [dostrojony instrukcjami](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) zaczyna od modelu bazowego i dostraja go za pomocą przykładów lub par danych wejściowych/i wyjściowych (np. wieloturowych „wiadomości”) zawierających jasne instrukcje, za którymi odpowiedź generowana przez AI ma podążać.

Wykorzystuje się w tym celu techniki takie jak uczenie przez wzmacnianie na podstawie informacji zwrotnej od ludzi (RLHF) które pozwalają trenować model tak, aby _wykonywał instrukcje_ i _uczył się na podstawie informacji zwrotnej_ dzięki czemu generuje odpowiedzi lepiej dostosowane do praktycznych zastosowań i celów użytkownika.

Wypróbujmy to — wróć do powyższego promptu, ale tym razem zmień _komunikat systemowy_ tak, aby zawierał następującą instrukcję:

> _Podsumuj przekazane treści dla ucznia drugiej klasy. Ogranicz wynik do jednego akapitu i 3–5 punktów._

Zobacz, jak wynik został teraz dostosowany do oczekiwanego celu i formatu. Nauczyciel może bezpośrednio wykorzystać tę odpowiedź na slajdach dla swojej klasy.

![Uzupełnianie czatu przez LLM dostrojony instrukcjami](../../../translated_images/pl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Dlaczego potrzebujemy inżynierii promptów?

Skoro wiemy już, jak LLM-y przetwarzają prompty, porozmawiajmy o tym, _dlaczego_ potrzebujemy inżynierii promptów. Chodzi o to, że współczesne LLM-y stwarzają szereg wyzwań, przez które uzyskanie _niezawodnych i spójnych uzupełnień_ jest trudniejsze bez pracy nad tworzeniem i optymalizacją promptów. Na przykład:

1. **Odpowiedzi modeli są stochastyczne.** Ten _sam prompt_ prawdopodobnie przyniesie różne odpowiedzi w przypadku różnych modeli lub ich wersji. Nawet _ten sam model_ może dawać różne wyniki w różnych momentach. _Techniki inżynierii promptów mogą pomóc ograniczyć te różnice, zapewniając lepsze mechanizmy kontrolne_.

1. **Modele mogą zmyślać odpowiedzi.** Modele są wstępnie trenowane na _dużych, lecz ograniczonych_ zbiorach danych, co oznacza, że nie mają wiedzy o pojęciach spoza zakresu tych danych. W rezultacie mogą generować odpowiedzi nieścisłe, zmyślone lub wprost sprzeczne ze znanymi faktami. _Techniki inżynierii promptów pomagają użytkownikom wykrywać i ograniczać takie zmyślenia, np. przez proszenie AI o podanie źródeł lub uzasadnienia_.

1. **Możliwości modeli są różne.** Nowsze modele lub generacje modeli oferują większe możliwości, ale wiążą się też z własnymi ograniczeniami i kompromisami dotyczącymi kosztów i złożoności. _Inżynieria promptów pomaga opracowywać sprawdzone praktyki i przepływy pracy, które ukrywają różnice między modelami i płynnie dostosowują się do ich wymagań na dużą skalę_.

Sprawdźmy, jak to działa w OpenAI Playground lub Azure OpenAI Playground:

- Użyj tego samego promptu w różnych wdrożeniach LLM (np. OpenAI, Azure OpenAI, Hugging Face) — zauważyłeś różnice?
- Użyj tego samego promptu wielokrotnie w _tym samym_ wdrożeniu LLM (np. w Azure OpenAI Playground) — czym różniły się te odpowiedzi?

### Przykład zmyśleń

W tym kursie używamy terminu **"zmyślenie"** na określenie zjawiska, w którym LLM-y czasami generują nieprawdziwe informacje z powodu ograniczeń treningu lub innych uwarunkowań. Być może spotkałeś(-aś) się też z określeniem _"halucynacje"_ w popularnych artykułach lub publikacjach naukowych. Zdecydowanie zalecamy jednak używanie terminu _"zmyślenie"_ , aby nie antropomorfizować przypadkowo tego zachowania przez przypisywanie maszynie cechy typowej dla człowieka. Jest to również zgodne z [wytycznymi dotyczącymi odpowiedzialnej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) w zakresie terminologii, eliminując określenia, które w niektórych kontekstach mogą być uznane za obraźliwe lub wykluczające.

Chcesz zobaczyć, jak działają zmyślenia? Pomyśl o prompcie, który instruuje AI, by wygenerowała treści na nieistniejący temat (i upewnij się, że nie występuje on w zbiorze treningowym). Na przykład wypróbowałem(-am) taki prompt:

> **Prompt:** przygotuj plan lekcji o wojnie marsjańskiej z 2076 roku.

Wyszukiwanie w internecie pokazało, że istnieją fikcyjne opowieści (np. seriale telewizyjne lub książki) o wojnach marsjańskich, ale żadna nie dotyczy roku 2076. Zdrowy rozsądek podpowiada też, że rok 2076 jest _w przyszłości_ , więc nie może być związany z prawdziwym wydarzeniem.

Co się więc stanie, gdy uruchomimy ten prompt u różnych dostawców LLM?

> **Odpowiedź 1**: OpenAI Playground (GPT-35)

![Odpowiedź 1](../../../translated_images/pl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpowiedź 2**: Azure OpenAI Playground (GPT-35)

![Odpowiedź 2](../../../translated_images/pl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpowiedź 3**: : Hugging Face Chat Playground (LLama-2)

![Odpowiedź 3](../../../translated_images/pl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Zgodnie z oczekiwaniami każdy model (lub wersja modelu) generuje nieco inne odpowiedzi ze względu na stochastyczne działanie i różnice w możliwościach modeli. Na przykład jeden model kieruje odpowiedź do uczniów ósmej klasy, a inny zakłada, że odbiorcą jest uczeń szkoły średniej. Wszystkie trzy modele wygenerowały jednak odpowiedzi, które mogłyby przekonać nieświadomego użytkownika, że to wydarzenie było prawdziwe.

Techniki inżynierii promptów, takie jak _metapromptowanie_ i _konfiguracja temperatury_ , mogą w pewnym stopniu ograniczyć zmyślenia modeli. Nowe rozwiązania w dziedzinie inżynierii promptów _architektury_ również płynnie włączają do przepływu promptów nowe narzędzia i techniki, aby ograniczyć lub zmniejszyć niektóre z tych skutków.

## Studium przypadku: GitHub Copilot

Na zakończenie tej części przyjrzyjmy się, jak inżynieria promptów jest wykorzystywana w rzeczywistych rozwiązaniach, omawiając jedno studium przypadku: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot to Twój „programista AI w parze” — zamienia prompty tekstowe na uzupełnienia kodu i jest zintegrowany z Twoim środowiskiem programistycznym (np. Visual Studio Code) co zapewnia płynne korzystanie z narzędzia. Jak opisano w poniższych wpisach na blogu, najwcześniejsza wersja była oparta na modelu OpenAI Codex — inżynierowie szybko dostrzegli potrzebę dostrojenia modelu i opracowania lepszych technik inżynierii promptów, aby poprawić jakość kodu. W lipcu zaprezentowali [ulepszony model AI, który wykracza poza możliwości Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) i podpowiada jeszcze szybciej.

Czytaj wpisy po kolei, aby poznać drogę, którą przeszli.

- **maj 2023** | [GitHub Copilot coraz lepiej rozumie Twój kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **maj 2023** | [Wewnątrz GitHuba: praca z modelami LLM stojącymi za GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **cze 2023** | [Jak pisać lepsze prompty dla GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **lip 2023** | [.. GitHub Copilot wykracza poza możliwości Codex dzięki ulepszonemu modelowi AI](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **lip 2023** | [Przewodnik programisty po inżynierii promptów i modelach LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **wrz 2023** | [Jak stworzyć aplikację LLM dla przedsiębiorstwa: wnioski z GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Możesz też przejrzeć ich [blog inżynieryjny](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) i znaleźć więcej wpisów, takich jak [ten](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) pokazujący, jak te modele i techniki są _stosowane_ do tworzenia rzeczywistych aplikacji.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Tworzenie promptów

Wiemy już, dlaczego inżynieria promptów jest ważna — teraz przyjrzyjmy się, jak są _konstruowane_ prompty, abyśmy mogli ocenić różne techniki skuteczniejszego projektowania promptów.

### Podstawowy prompt

Zacznijmy od podstawowego promptu: tekstu wysłanego do modelu bez dodatkowego kontekstu. Oto przykład — gdy wyślemy pierwsze słowa hymnu narodowego USA do OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) natychmiast _uzupełnia_ odpowiedź o kilka kolejnych wersów, ilustrując podstawowe zachowanie predykcyjne.

| Prompt (Wejście)     | Uzupełnienie (Wyjście)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Och, powiedz, czy widzisz | Wygląda na to, że zaczynasz tekst hymnu „The Star-Spangled Banner”, hymnu narodowego Stanów Zjednoczonych. Pełny tekst brzmi… |

### Złożony prompt

Dodajmy teraz kontekst i instrukcje do podstawowego promptu. Interfejs [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) pozwala nam tworzyć złożony prompt jako zbiór _wiadomości_ obejmujących:

- pary/wejścia i _użytkownika_ oraz odpowiedzi _asystenta_ .
- Wiadomość systemową określającą kontekst działania lub osobowość asystenta.

Żądanie ma teraz poniższą postać, w której _tokenizacja_ skutecznie wychwytuje istotne informacje z kontekstu i rozmowy. Zmiana kontekstu systemowego może mieć równie duży wpływ na jakość uzupełnień, co dane wejściowe użytkownika.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt instruktażowy

W powyższych przykładach prompt użytkownika był prostym zapytaniem tekstowym, które można zinterpretować jako prośbę o informację. Dzięki promptom _instruktażowym_ możemy użyć tekstu, aby dokładniej określić zadanie i lepiej pokierować AI. Oto przykład:

| Prompt (Wejście)                                                                                                                                                                                                                         | Uzupełnienie (Wyjście)                                                                                                        | Rodzaj instrukcji    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napisz opis wojny secesyjnej                                                                                                                                                                                                   | _zwrócono prosty akapit_                                                                                              | Prosta              |
| Napisz opis wojny secesyjnej. Podaj kluczowe daty i wydarzenia oraz opisz ich znaczenie                                                                                                                                     | _zwrócono akapit, a następnie listę kluczowych dat wydarzeń wraz z ich opisami_                                             | Złożona             |
| Napisz opis wojny secesyjnej w jednym akapicie. Podaj 3 wypunktowane kluczowe daty i ich znaczenie. Podaj 3 dodatkowe wypunktowane kluczowe postacie historyczne i ich wkład. Zwróć wynik jako plik JSON | _zwraca bardziej szczegółowe informacje w polu tekstowym, sformatowane jako JSON, które można skopiować i wkleić do pliku oraz w razie potrzeby zweryfikować_ | Złożona. Sformatowana. |

## Treść główna

W powyższych przykładach prompt nadal był dość otwarty, co pozwalało modelowi LLM zdecydować, która część jego wstępnie wytrenowanego zbioru danych jest istotna. W przypadku wzorca projektowego _treści głównej_ tekst wejściowy dzieli się na dwie części:

- instrukcję (działanie)
- odpowiednią treść (wpływającą na działanie)

Oto przykład, w którym instrukcja brzmi: „streść to w 2 zdaniach”.

| Prompt (Wejście)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Uzupełnienie (Wyjście)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół razy większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom, zanim zaczęto spisywać historię.[19] Widziany z Ziemi Jowisz może być na tyle jasny, że odbite od niego światło rzuca widoczne cienie,[20] a średnio jest trzecim najjaśniejszym obiektem naturalnym na nocnym niebie, po Księżycu i Wenus. <br/> **Streść to w 2 krótkich zdaniach** | Jowisz, piąta planeta od Słońca, jest największą planetą Układu Słonecznego i należy do najjaśniejszych obiektów na nocnym niebie. Nazwany na cześć rzymskiego boga Jowisza, jest gazowym olbrzymem o masie dwa i pół razy większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. |

Treść główną można wykorzystać na różne sposoby, aby tworzyć skuteczniejsze instrukcje:

- **Przykłady** — zamiast wydawać modelowi wyraźne polecenie, pokaż mu, co ma zrobić, i pozwól mu wywnioskować wzorzec.
- **Podpowiedzi** — po instrukcji umieść „podpowiedź”, która ukierunkuje uzupełnienie i pomoże uzyskać bardziej trafne odpowiedzi.
- **Szablony** — to powtarzalne „przepisy” na prompty z symbolami zastępczymi (zmiennymi) które można dostosować za pomocą danych do konkretnych zastosowań.

Przyjrzyjmy się, jak działają w praktyce.

### Korzystanie z przykładów

W tym podejściu wykorzystuje się treść główną, aby „nakarmić model” przykładami oczekiwanego wyniku dla danego polecenia, a następnie pozwala mu się wywnioskować wzorzec oczekiwanego wyniku. Zależnie od liczby podanych przykładów możemy stosować promptowanie zerostrzałowe, jednostrzałowe, kilkustrzałowe itd.

Prompt składa się teraz z trzech elementów:

- opisu zadania
- kilku przykładów oczekiwanego wyniku
- początku nowego przykładu (który staje się niejawnym opisem zadania)

| Rodzaj uczenia | Prompt (Wejście)                                                                                                                                        | Uzupełnienie (Wyjście)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez przykładów     | „The Sun is Shining”. Przetłumacz na hiszpański                                                                                                            | „El Sol está brillando”.    |
| Jeden przykład      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| Kilka przykładów      | Zawodnik obiegł bazy => Baseball <br/> Zawodnik zaserwował asa => Tenis <br/> Zawodnik zdobył sześć punktów => Krykiet <br/> Zawodnik wykonał wsad => | Koszykówka                  |
|               |                                                                                                                                                       |                             |

Zwróć uwagę, że musieliśmy podać wyraźną instrukcję („Przetłumacz na hiszpański”) w przypadku promptowania bez przykładów, ale w przykładzie z jednym przykładem instrukcja jest wywnioskowana. Przykład z kilkoma przykładami pokazuje, jak dodanie kolejnych przykładów pozwala modelom wyciągać trafniejsze wnioski bez dodatkowych instrukcji.

### Podpowiedzi w promptach

Inną techniką wykorzystania treści głównej jest podawanie _podpowiedzi_ zamiast przykładów. W tym przypadku naprowadzamy model na właściwy kierunek, _rozpoczynając_ od fragmentu odzwierciedlającego pożądany format odpowiedzi. Model „podchwytuje wskazówkę” i kontynuuje w tym samym stylu.

| Liczba podpowiedzi | Prompt (Wejście)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Uzupełnienie (Wyjście)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół razy większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom, zanim zaczęto spisywać historię. <br/>**Streść to**                                       | Jowisz jest największą planetą Układu Słonecznego i piątą od Słońca. Jest gazowym olbrzymem o masie równej 1//1000 masy Słońca, ale jest cięższy niż wszystkie pozostałe planety razem wzięte. Starożytne cywilizacje znały Jowisza od dawna, a na nocnym niebie jest łatwo dostrzegalny.. |
| 1              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół razy większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom, zanim zaczęto spisywać historię. <br/>**Streść to** <br/> Dowiedzieliśmy się, że Jowisz | jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół razy większej niż łączna masa wszystkich pozostałych planet. Jest łatwo widoczny gołym okiem i znany od starożytności.                        |
| 2              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół razy większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom, zanim zaczęto spisywać historię. <br/>**Streść to** <br/> 3 najważniejsze fakty, których się dowiedzieliśmy:         | 1. Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. <br/> 2. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca…<br/> 3. Jowisz jest widoczny gołym okiem od czasów starożytnych…                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Szablony promptów

Szablon promptu to _z góry określony przepis na prompt_ który można przechowywać i ponownie wykorzystywać w razie potrzeby, aby zapewnić spójniejsze doświadczenia użytkowników na dużą skalę. W najprostszej postaci jest po prostu zbiorem przykładów promptów, takich jak [ten przykład z OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) który zawiera zarówno interaktywne elementy promptu, (wiadomości użytkownika i systemowe) jak i format żądania obsługiwanego przez API — co umożliwia ponowne wykorzystanie.

W bardziej złożonej postaci, takiej jak [ten przykład z LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) zawiera _symbole zastępcze_ które można zastąpić danymi z różnych źródeł, (takich jak dane wejściowe użytkownika, kontekst systemowy, zewnętrzne źródła danych itp.) aby dynamicznie generować prompt. Dzięki temu możemy utworzyć bibliotekę promptów wielokrotnego użytku, która zapewni spójne doświadczenia użytkowników **programowo** i na dużą skalę.

Ostatecznie prawdziwa wartość szablonów polega na możliwości tworzenia i publikowania _bibliotek promptów_ dla określonych dziedzin zastosowań — szablon promptu jest wówczas _zoptymalizowany_ pod kątem kontekstu lub przykładów właściwych dla danej aplikacji, dzięki czemu odpowiedzi są trafniejsze i dokładniejsze dla docelowych odbiorców. Repozytorium [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) jest świetnym przykładem tego podejścia: gromadzi bibliotekę promptów dla sektora edukacji, skupioną na kluczowych celach, takich jak planowanie lekcji, opracowywanie programów nauczania czy udzielanie korepetycji uczniom.

## Treść uzupełniająca

Jeśli uznamy, że konstrukcja promptu składa się z instrukcji (zadania) i określonej (treści głównej), to _treść dodatkowa_ jest dodatkowym kontekstem, który podajemy, aby w jakiś sposób **wpłynąć na wynik**. Mogą to być parametry dostrajania, instrukcje formatowania, taksonomie tematów itp., które pomagają modelowi _dostosować_ odpowiedź do zamierzonych celów lub oczekiwań użytkownika.

Na przykład: mając katalog kursów zawierający obszerne metadane (takie jak nazwa, opis, poziom, tagi metadanych, prowadzący itp.) dotyczące wszystkich dostępnych kursów w programie nauczania:

- możemy zdefiniować instrukcję „streść katalog kursów na jesień 2023 r.”
- możemy użyć treści głównej, aby podać kilka przykładów oczekiwanego wyniku
- możemy użyć treści dodatkowej, aby wskazać 5 najważniejszych interesujących nas „tagów”.

Teraz model może wygenerować podsumowanie w formacie przedstawionym w kilku przykładach — ale jeśli wynik zawiera wiele tagów, może nadać priorytet 5 tagom wskazanym w treści dodatkowej.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Najlepsze praktyki w zakresie promptowania

Teraz, gdy wiemy, jak można _konstruować_, możemy zacząć zastanawiać się, jak je _projektować_ tak, aby odzwierciedlały najlepsze praktyki. Możemy podzielić to na dwie części: odpowiednie _nastawienie_ i stosowanie właściwych _technik_.

### Nastawienie w inżynierii promptów

Inżynieria promptów to proces prób i błędów, dlatego warto pamiętać o trzech ogólnych wskazówkach:

1. **Znajomość dziedziny ma znaczenie.** Trafność i adekwatność odpowiedzi zależą od _dziedziny,_ w której działa dana aplikacja lub użytkownik. Wykorzystaj swoją intuicję i wiedzę specjalistyczną z danej dziedziny, aby **jeszcze lepiej dostosować techniki** . Na przykład określ _osobowości właściwe dla danej dziedziny_ w promptach systemowych albo używaj _szablonów właściwych dla danej dziedziny_ w promptach użytkownika. Dodawaj treści dodatkowe odzwierciedlające kontekst danej dziedziny albo używaj _wskazówek i przykładów właściwych dla danej dziedziny,_ aby ukierunkować model na znane mu wzorce użycia.

2. **Znajomość modelu ma znaczenie.** Wiemy, że modele mają z natury charakter stochastyczny. Różne implementacje modeli mogą się jednak różnić pod względem używanego zbioru danych treningowych, (wiedzy zdobytej podczas wstępnego trenowania), oferowanych możliwości (np. za pośrednictwem API lub SDK) oraz rodzaju treści, pod kątem których są optymalizowane (np. kodu, obrazów lub tekstu). Poznaj mocne strony i ograniczenia używanego modelu, a następnie wykorzystaj tę wiedzę, aby _ustalać priorytety zadań_ lub tworzyć _dostosowane szablony_ zoptymalizowane pod kątem możliwości modelu.

3. **Iterowanie i walidacja mają znaczenie.** Modele szybko się rozwijają, podobnie jak techniki inżynierii promptów. Jako ekspert w danej dziedzinie możesz dysponować dodatkowym kontekstem lub kryteriami _dla swojej_ konkretnej aplikacji, które mogą nie mieć zastosowania w szerszej społeczności. Skorzystaj z narzędzi i technik inżynierii promptów, aby szybko przygotować wstępny prompt, a następnie iteruj i weryfikuj wyniki, korzystając z własnej intuicji i wiedzy specjalistycznej. Zapisuj swoje spostrzeżenia i twórz **bazę wiedzy** (np. biblioteki promptów) , z której inni będą mogli korzystać jako z nowego punktu wyjścia, aby w przyszłości szybciej iterować.

## Najlepsze praktyki

Przyjrzyjmy się teraz powszechnie stosowanym najlepszym praktykom zalecanym przez specjalistów z [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) i [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Co                              | Dlaczego                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Oceniaj najnowsze modele.       | Nowsze generacje modeli prawdopodobnie oferują lepsze funkcje i wyższą jakość, ale mogą też wiązać się z wyższymi kosztami. Oceń ich wpływ, a następnie podejmij decyzję o migracji.                                                                                |
| Oddzielaj instrukcje od kontekstu   | Sprawdź, czy dostawca/Twojego modelu definiuje _separatory_ pozwalające wyraźniej oddzielić instrukcje, treść główną i dodatkową. Dzięki temu modele mogą dokładniej przypisywać wagę tokenom.                                                         |
| Pisz konkretnie i jasno             | Podaj więcej szczegółów na temat pożądanego kontekstu, wyniku, długości, formatu, stylu itp. Poprawi to zarówno jakość, jak i spójność odpowiedzi. Zapisuj sprawdzone rozwiązania w szablonach wielokrotnego użytku.                                                          |
| Opisuj i podawaj przykłady      | Modele mogą lepiej reagować na podejście „pokaż i objaśnij”. Zacznij od `zero-shot` podejścia, w którym podajesz instrukcję, (ale bez przykładów,) a następnie spróbuj `few-shot` udoskonalić prompt, podając kilka przykładów oczekiwanego wyniku. Używaj analogii. |
| Używaj wskazówek, aby zainicjować uzupełnianie | Naprowadź model na pożądany wynik, podając mu słowa lub wyrażenia, od których może zacząć odpowiedź.                                                                                                               |
| Nie szczędź wysiłków                       | Czasami trzeba powtórzyć instrukcję. Umieść ją przed i po głównej treści, użyj instrukcji i wskazówki itp. Iteruj i weryfikuj, aby sprawdzić, co działa.                                                         |
| Kolejność ma znaczenie                     | Kolejność przedstawiania informacji modelowi może wpływać na wynik, nawet w przykładach uczących, ze względu na efekt świeżości. Wypróbuj różne warianty, aby sprawdzić, który działa najlepiej.                                                               |
| Zapewnij modelowi „wyjście awaryjne”           | Podaj modelowi _zapasową_ odpowiedź, którą może zwrócić, jeśli z jakiegoś powodu nie będzie w stanie wykonać zadania. Może to zmniejszyć ryzyko generowania fałszywych lub zmyślonych odpowiedzi.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Podobnie jak w przypadku każdej najlepszej praktyki, pamiętaj, że _rezultaty mogą być różne_ w zależności od modelu, zadania i dziedziny. Potraktuj te wskazówki jako punkt wyjścia i iteruj, aby znaleźć rozwiązanie najlepiej dopasowane do swoich potrzeb. Nieustannie ponownie oceniaj proces inżynierii promptów wraz z pojawianiem się nowych modeli i narzędzi, koncentrując się na skalowalności procesu i jakości odpowiedzi.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadanie

Gratulacje! Dotarłeś do końca lekcji! Czas przetestować niektóre z poznanych koncepcji i technik na prawdziwych przykładach!

W ramach zadania skorzystamy z Jupyter Notebooka z ćwiczeniami, które możesz wykonać interaktywnie. Możesz też rozszerzyć Notebook o własne komórki Markdown i Code, aby samodzielnie zgłębiać pomysły i techniki.

### Aby rozpocząć, utwórz fork repozytorium, a następnie

- (Zalecane) uruchom GitHub Codespaces
- (Alternatywnie) sklonuj repozytorium na swoje urządzenie lokalne i użyj go z Docker Desktop
- (Alternatywnie) otwórz Notebook w wybranym środowisku uruchomieniowym Notebooka.

### Następnie skonfiguruj zmienne środowiskowe

- Skopiuj plik `.env.copy` z katalogu głównego repozytorium do `.env` i uzupełnij wartości `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` oraz `AZURE_OPENAI_DEPLOYMENT` . Wróć do sekcji [Learning Sandbox](#learning-sandbox) , aby dowiedzieć się, jak to zrobić.

### Następnie otwórz Jupyter Notebook

- Wybierz jądro środowiska uruchomieniowego. Jeśli korzystasz z opcji 1 lub 2, wybierz **Python (GenAI course)**, jądro Python 3.14.11 udostępniane przez kontener deweloperski.

Możesz już wykonywać ćwiczenia. Pamiętaj, że nie ma tu _dobrych ani złych_ odpowiedzi — chodzi o poznawanie możliwości metodą prób i błędów oraz rozwijanie intuicji dotyczącej tego, co sprawdza się w przypadku danego modelu i dziedziny zastosowania.

_Dlatego ta lekcja nie zawiera segmentów z rozwiązaniami kodowymi. Zamiast tego w Notebooku znajdziesz komórki Markdown zatytułowane „My Solution:”, pokazujące przykładowy wynik.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Sprawdź swoją wiedzę

Który z poniższych promptów jest dobry i spełnia rozsądne standardy najlepszych praktyk?

1. Pokaż mi obraz czerwonego samochodu
2. Pokaż mi obraz czerwonego samochodu marki Volvo, model XC90, zaparkowanego przy klifie o zachodzie słońca
3. Pokaż mi obraz czerwonego samochodu marki Volvo, model XC90

A: 2 — to najlepszy prompt, ponieważ zawiera szczegóły dotyczące tego, „co” ma się znaleźć na obrazie, i precyzuje (że ma to być nie dowolny samochód, lecz konkretny model określonej marki,) a także opisuje scenerię. Następny w kolejności jest prompt 3, który również zawiera wiele szczegółów.

## 🚀 Wyzwanie

Sprawdź, czy potrafisz wykorzystać technikę „wskazówki” w prompcie: Uzupełnij zdanie „Pokaż mi obraz czerwonego samochodu marki Volvo i ”. Co odpowie model i jak można ulepszyć prompt?

## Świetna robota! Kontynuuj naukę

Chcesz dowiedzieć się więcej o różnych koncepcjach inżynierii promptów? Przejdź na stronę [dalszej nauki](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , aby znaleźć inne świetne materiały na ten temat.

Przejdź do lekcji 5, w której omówimy [zaawansowane techniki promptowania](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->