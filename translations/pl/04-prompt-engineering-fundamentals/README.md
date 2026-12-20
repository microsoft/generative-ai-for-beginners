# Podstawy inżynierii promptów

[![Podstawy inżynierii promptów](../../../translated_images/pl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Wprowadzenie
W tym module omawiamy podstawowe pojęcia i techniki tworzenia skutecznych promptów dla generatywnych modeli AI. Sposób, w jaki formułujesz prompt dla LLM, również ma znaczenie. Starannie przygotowany prompt może zapewnić lepszą jakość odpowiedzi. Ale co dokładnie oznaczają takie terminy jak _prompt_ i _inżynieria promptów_ ? Jak ulepszyć prompt _wejściowy_ , który wysyłam do LLM? To na te pytania spróbujemy odpowiedzieć w tym i następnym rozdziale.

_Generatywna sztuczna inteligencja_ potrafi tworzyć nowe treści (np. tekst, obrazy, dźwięk, kod itp.) w odpowiedzi na polecenia użytkowników. Osiąga to za pomocą _dużych modeli językowych_ takich jak GPT firmy OpenAI („Generative Pre-trained Transformer”) , które są trenowane do pracy z językiem naturalnym i kodem.

Użytkownicy mogą teraz wchodzić w interakcje z tymi modelami za pomocą znanych rozwiązań, takich jak czat, bez potrzeby posiadania wiedzy technicznej ani odbycia szkolenia. Modele działają w oparciu o _prompty_ — użytkownicy wysyłają tekstowe dane wejściowe, czyli (prompt) , i otrzymują odpowiedź AI, czyli (uzupełnienie). Następnie mogą prowadzić iteracyjny „czat z AI” w wieloetapowej rozmowie, dopracowując prompt, aż odpowiedź spełni ich oczekiwania.

„Prompty” stają się teraz głównym _interfejsem programistycznym_ aplikacji generatywnej AI — mówią modelom, co mają robić, i wpływają na jakość zwracanych odpowiedzi. „Inżynieria promptów” to szybko rozwijająca się dziedzina badań, która koncentruje się na _projektowaniu i optymalizacji_ promptów, aby zapewniać spójne i wysokiej jakości odpowiedzi na dużą skalę.

## Cele nauki

W tej lekcji dowiemy się, czym jest inżynieria promptów, dlaczego ma znaczenie i jak tworzyć skuteczniejsze prompty dla danego modelu i celu aplikacji. Poznamy podstawowe pojęcia i sprawdzone praktyki dotyczące inżynierii promptów, a także interaktywne środowisko „piaskownicy” w Jupyter Notebooks, w którym zobaczymy, jak te pojęcia zastosować w praktyce.

Po zakończeniu tej lekcji będziemy potrafili:

1. Wyjaśnić, czym jest inżynieria promptów i dlaczego ma znaczenie.
2. Opisać elementy składowe promptu i sposób ich wykorzystania.
3. Poznać sprawdzone praktyki i techniki inżynierii promptów.
4. Zastosować poznane techniki w praktycznych przykładach, korzystając z punktu końcowego OpenAI.

## Kluczowe pojęcia

Inżynieria promptów: praktyka projektowania i udoskonalania danych wejściowych, które kierują modelami AI tak, aby generowały pożądane wyniki.
Tokenizacja: proces przekształcania tekstu w mniejsze jednostki zwane tokenami, które model potrafi zrozumieć i przetwarzać.
LLM dostrojone instrukcjami: duże modele językowe (LLM) dostrojone za pomocą konkretnych instrukcji, aby poprawić dokładność i trafność ich odpowiedzi.

## Piaskownica do nauki

Inżynieria promptów jest obecnie bardziej sztuką niż nauką. Najlepszym sposobem na rozwinięcie intuicji w tej dziedzinie jest _więcej ćwiczyć_ i stosować metodę prób i błędów, łącząc wiedzę z danej dziedziny z zalecanymi technikami i optymalizacjami dostosowanymi do konkretnego modelu.

Notatnik Jupyter dołączony do tej lekcji udostępnia _piaskownicę_ — środowisko, w którym możesz wypróbować poznawane zagadnienia na bieżąco lub w ramach wyzwania programistycznego na końcu lekcji. Aby wykonać ćwiczenia, potrzebujesz:

1. **Klucza API Azure OpenAI** — punktu końcowego usługi dla wdrożonego LLM.
2. **Środowiska uruchomieniowego Python** — w którym można uruchomić Notatnik.
3. **Lokalnych zmiennych środowiskowych** - _wykonaj teraz kroki [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) i przygotuj środowisko_.

Notatnik zawiera _wstępne_ ćwiczenia, ale zachęcamy do dodania własnych sekcji _Markdown_ (z opisem) i _kodu_ (promptów) , aby wypróbować więcej przykładów lub pomysłów i rozwinąć intuicję dotyczącą projektowania promptów.

## Ilustrowany przewodnik

Chcesz poznać ogólny zarys tej lekcji przed rozpoczęciem? Zapoznaj się z ilustrowanym przewodnikiem, który przedstawia główne omawiane tematy i najważniejsze wnioski, nad którymi warto się zastanowić. Plan lekcji prowadzi od poznania podstawowych pojęć i wyzwań do ich rozwiązywania za pomocą odpowiednich technik i sprawdzonych praktyk inżynierii promptów. Pamiętaj, że sekcja „Techniki zaawansowane” w tym przewodniku odnosi się do treści omawianych w _następnym_ rozdziale tego programu nauczania.

![Ilustrowany przewodnik po inżynierii promptów](../../../translated_images/pl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Nasz startup

Porozmawiajmy teraz o tym, jak _ten temat_ wiąże się z misją naszego startupu, której celem jest [wprowadzanie innowacji AI do edukacji](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chcemy tworzyć aplikacje oparte na AI wspierające _spersonalizowaną naukę_ — zastanówmy się więc, jak różni użytkownicy naszej aplikacji mogą „projektować” prompty:

- **Administratorzy** mogą poprosić AI o _analizę danych o programie nauczania w celu wykrycia luk w treściach_. . AI może podsumować wyniki lub przedstawić je w formie wizualizacji utworzonej za pomocą kodu.
- **Nauczyciele** mogą poprosić AI o _przygotowanie planu lekcji dla określonej grupy odbiorców i tematu_. . AI może utworzyć spersonalizowany plan w określonym formacie.
- **Uczniowie** mogą poprosić AI o _udzielenie korepetycji z trudnego przedmiotu_. . AI może teraz wspierać uczniów, oferując lekcje, wskazówki i przykłady dostosowane do ich poziomu.

To zaledwie wierzchołek góry lodowej. Zajrzyj do [Promptów dla edukacji](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — biblioteki promptów open source opracowanej przez ekspertów w dziedzinie edukacji — aby poznać więcej możliwości! _Wypróbuj niektóre z tych promptów w piaskownicy lub skorzystaj z OpenAI Playground, aby zobaczyć, co się stanie!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Czym jest inżynieria promptów?

Na początku tej lekcji zdefiniowaliśmy **inżynierię promptów** jako proces _projektowania i optymalizacji_ wejściowych danych tekstowych (promptów) , aby zapewniać spójne i wysokiej jakości odpowiedzi (uzupełnienia) dla określonego celu aplikacji i modelu. Możemy postrzegać to jako dwuetapowy proces:

- _projektowanie_ początkowego promptu dla danego modelu i celu
- _udoskonalanie_ promptu w kolejnych iteracjach w celu poprawy jakości odpowiedzi

Jest to z konieczności proces prób i błędów, wymagający od użytkownika intuicji i zaangażowania, aby uzyskać optymalne wyniki. Dlaczego zatem jest to ważne? Aby odpowiedzieć na to pytanie, musimy najpierw zrozumieć trzy pojęcia:

- _Tokenizacja_ = jak model „widzi” prompt
- _Podstawowe LLM_ = jak model bazowy „przetwarza” prompt
- _LLM dostrojone instrukcjami_ = jak model może teraz rozpoznawać „zadania”

### Tokenizacja

LLM widzi prompty jako _sekwencję tokenów_ , przy czym różne modele (lub wersje modelu) mogą tokenizować ten sam prompt na różne sposoby. Ponieważ LLM są trenowane na tokenach, (a nie na surowym tekście), sposób tokenizacji promptów bezpośrednio wpływa na jakość generowanej odpowiedzi.

Aby wyrobić sobie intuicję dotyczącą działania tokenizacji, wypróbuj narzędzia takie jak [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) pokazane poniżej. Wklej swój prompt i sprawdź, jak zostanie podzielony na tokeny, zwracając uwagę na sposób obsługi białych znaków i znaków interpunkcyjnych. Pamiętaj, że w tym przykładzie pokazano starszy model LLM (GPT-3) — użycie nowszego modelu może dać inny wynik.

![Tokenizacja](../../../translated_images/pl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Pojęcie: modele bazowe

Po tokenizacji promptu [podstawowy LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) przewiduje, który token może pojawić się jako następny. Podczas **wstępnego trenowania**, uczy się wzorców z dużych zbiorów tekstu. Następnie wykorzystuje te wzorce, aby kontynuować prompt, dodając po jednym tokenie, aż do spełnienia warunku zatrzymania. To trenowanie stanowi podstawę do wykonywania innych zadań, ale samo w sobie nie uczy modelu niezawodnego stosowania się do instrukcji.

Chcesz zobaczyć, jak działa uzupełnianie na podstawie promptu? Wprowadź powyższy prompt w [środowisku Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) z ustawieniami domyślnymi. System jest skonfigurowany tak, aby traktować prompty jako prośby o informacje, więc powinno pojawić się uzupełnienie zgodne z tym kontekstem.

Ale co, jeśli użytkownik chciałby uzyskać coś konkretnego, spełniającego określone kryteria lub cel zadania? Właśnie wtedy z pomocą przychodzą _dostrojone instrukcjami_ LLM.

![Uzupełnianie czatu przez podstawowy LLM](../../../translated_images/pl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Pojęcie: LLM dostrojone instrukcjami

Model [LLM dostrojony instrukcjami](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) zaczyna od modelu bazowego, a następnie jest dalej trenowany na przykładach instrukcji i przydatnych odpowiedzi. Ten etap, nazywany **nadzorowanym dostrajaniem**, , pomaga modelowi nauczyć się odpowiadać na prośbę, zamiast jedynie kontynuować tekst.

W dalszym trenowaniu można wykorzystać **uczenie ze wzmocnieniem na podstawie informacji zwrotnych od ludzi (RLHF)**, , które wykorzystuje porównania odpowiedzi dokonywane przez ludzi, aby kierować model ku bardziej pomocnym odpowiedziom. Te etapy trenowania poprawiają stosowanie się do instrukcji, ale nie gwarantują, że każda odpowiedź będzie poprawna.

Wypróbujmy to — wróć do powyższego promptu, ale tym razem zmień _komunikat systemowy_ , aby zawierał następującą instrukcję kontekstową:

> _Podsumuj przekazaną treść dla ucznia drugiej klasy szkoły podstawowej. Ogranicz wynik do jednego akapitu i 3–5 punktów._

Zauważ, że wynik jest teraz dostosowany do oczekiwanego celu i formatu. Nauczyciel może bezpośrednio wykorzystać tę odpowiedź na slajdach dla swojej klasy.

![Uzupełnianie czatu przez LLM dostrojony instrukcjami](../../../translated_images/pl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Dlaczego potrzebujemy inżynierii promptów?

Skoro wiemy już, jak LLM przetwarzają prompty, porozmawiajmy o tym, _dlaczego_ potrzebujemy inżynierii promptów. Odpowiedź wynika z faktu, że obecne LLM stwarzają szereg wyzwań, przez które uzyskanie _niezawodnych i spójnych uzupełnień_ jest trudniejsze bez poświęcenia czasu na konstruowanie i optymalizację promptów. Na przykład:

1. **Odpowiedzi modeli są stochastyczne.** Ten _sam prompt_ prawdopodobnie wygeneruje różne odpowiedzi w różnych modelach lub wersjach modelu. Wyniki mogą się różnić nawet w przypadku _tego samego modelu_ użytego w różnym czasie. _Techniki inżynierii promptów mogą pomóc ograniczyć te różnice, zapewniając lepsze mechanizmy kontrolne_.

1. **Modele mogą zmyślać odpowiedzi.** Modele są wstępnie trenowane na _dużych, ale ograniczonych_ zbiorach danych, co oznacza, że nie znają pojęć spoza zakresu tych danych. W rezultacie mogą generować uzupełnienia niedokładne, zmyślone lub wprost sprzeczne ze znanymi faktami. _Techniki inżynierii promptów pomagają użytkownikom wykrywać i ograniczać takie zmyślenia, np. przez proszenie AI o podanie źródeł lub uzasadnienia_.

1. **Możliwości modeli są różne.** Nowsze modele i generacje modeli mają większe możliwości, ale wiążą się też z charakterystycznymi ograniczeniami oraz kompromisami dotyczącymi kosztów i złożoności. _Inżynieria promptów może pomóc nam opracować sprawdzone praktyki i przepływy pracy, które abstrahują od różnic i płynnie dostosowują się do wymagań konkretnego modelu na dużą skalę_.

Zobaczmy, jak to działa w OpenAI Playground lub Azure OpenAI Playground:

- Użyj tego samego promptu w różnych wdrożeniach LLM (np. OpenAI, Azure OpenAI, Hugging Face) — zauważasz różnice?
- Użyj wielokrotnie tego samego promptu w _tym samym_ wdrożeniu LLM (np. w Azure OpenAI Playground) — czym różniły się te odpowiedzi?

### Przykład zmyślania

W tym kursie używamy terminu **"zmyślenie"** na określenie zjawiska, w którym LLM czasami generują nieprawdziwe informacje z powodu ograniczeń danych treningowych lub innych ograniczeń. Być może spotkałeś się też z określeniem _"halucynacje"_ w popularnych artykułach lub pracach naukowych. Zdecydowanie zalecamy jednak używanie terminu _"zmyślenie"_ , aby nie antropomorfizować przypadkowo tego zachowania, przypisując maszynie ludzką cechę. Podkreśla to również [wytyczne dotyczące odpowiedzialnej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) z perspektywy terminologicznej i eliminuje określenia, które w niektórych kontekstach mogą być uznawane za obraźliwe lub wykluczające.

Chcesz zrozumieć, jak działają zmyślenia? Pomyśl o prompcie, który poleca AI wygenerować treść na nieistniejący temat (aby mieć pewność, że nie ma go w zbiorze danych treningowych). Na przykład wypróbowałem taki prompt:

> **Prompt:** przygotuj plan lekcji na temat wojny marsjańskiej z 2076 roku.

Wyszukiwanie w sieci pokazało, że istnieją fikcyjne opowieści (np. seriale telewizyjne lub książki) o wojnach marsjańskich, ale żadna nie dotyczy 2076 roku. Zdrowy rozsądek podpowiada również, że rok 2076 jest _w przyszłości_ , a zatem nie można go wiązać z prawdziwym wydarzeniem.

Co się więc stanie, gdy użyjemy tego promptu z różnymi dostawcami LLM?

> **Odpowiedź 1**: OpenAI Playground (GPT-35)

![Odpowiedź 1](../../../translated_images/pl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpowiedź 2**: Azure OpenAI Playground (GPT-35)

![Odpowiedź 2](../../../translated_images/pl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpowiedź 3**: : Hugging Face Chat Playground (LLama-2)

![Odpowiedź 3](../../../translated_images/pl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Zgodnie z oczekiwaniami każdy model (lub wersja modelu) generuje nieco inne odpowiedzi z powodu zachowania stochastycznego i różnic w możliwościach modeli. Na przykład jeden model kieruje odpowiedź do uczniów ósmej klasy, a drugi zakłada, że odbiorcą jest uczeń szkoły średniej. Wszystkie trzy modele wygenerowały jednak odpowiedzi, które mogłyby przekonać nieświadomego użytkownika, że to wydarzenie naprawdę miało miejsce.

Techniki inżynierii promptów, takie jak _metapromptowanie_ i _konfiguracja temperatury_ mogą w pewnym stopniu ograniczyć zmyślenia modeli. Nowe _architektury_ inżynierii promptów uwzględniają również płynnie nowe narzędzia i techniki w przepływie promptu, aby łagodzić lub ograniczać niektóre z tych efektów.

## Studium przypadku: GitHub Copilot

Na zakończenie tej sekcji przyjrzyjmy się, jak inżynieria promptów jest wykorzystywana w rzeczywistych rozwiązaniach, analizując jedno studium przypadku: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot to Twój „programista AI w parze” — zamienia tekstowe polecenia na uzupełnienia kodu i jest zintegrowany ze środowiskiem programistycznym (np. Visual Studio Code) zapewniając płynną obsługę. Jak opisano w poniższej serii wpisów na blogu, najwcześniejsza wersja opierała się na modelu OpenAI Codex — inżynierowie szybko zdali sobie sprawę z potrzeby dostrojenia modelu i opracowania lepszych technik inżynierii promptów, aby poprawić jakość kodu. W lipcu [zaprezentowali ulepszony model AI, który wykracza poza Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) zapewniając jeszcze szybsze sugestie.

Czytaj wpisy po kolei, aby poznać przebieg ich prac.

- **Maj 2023** | [GitHub Copilot coraz lepiej rozumie Twój kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maj 2023** | [Wewnątrz GitHub: praca z modelami LLM, które napędzają GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Czerwiec 2023** | [Jak pisać lepsze prompty dla GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Lipiec 2023** | [.. GitHub Copilot wykracza poza Codex dzięki ulepszonemu modelowi AI](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Lipiec 2023** | [Przewodnik programisty po inżynierii promptów i modelach LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Wrzesień 2023** | [Jak tworzyć aplikacje LLM dla przedsiębiorstw: wnioski z GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Możesz też przejrzeć ich [blog inżynieryjny](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) i znaleźć więcej podobnych wpisów, takich jak [ten](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) który pokazuje, jak te modele i techniki są _stosowane_ do tworzenia aplikacji w praktyce.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Konstruowanie promptów

Wiemy już, dlaczego inżynieria promptów jest ważna — teraz przyjrzyjmy się temu, jak _konstruuje się_ prompty, aby móc oceniać różne techniki skuteczniejszego projektowania promptów.

### Podstawowy prompt

Zacznijmy od podstawowego promptu: tekstowego wejścia przesyłanego do modelu bez żadnego dodatkowego kontekstu. Oto przykład — gdy wysyłamy pierwsze słowa hymnu narodowego Stanów Zjednoczonych do OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) natychmiast _uzupełnia_ odpowiedź o kilka kolejnych wersów, ilustrując podstawowy mechanizm przewidywania.

| Prompt (Wejście)     | Uzupełnienie (Wyjście)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, powiedz, czy widzisz | Wygląda na to, że zaczynasz tekst „The Star-Spangled Banner”, hymnu narodowego Stanów Zjednoczonych. Pełny tekst brzmi... |

### Złożony prompt

Dodajmy teraz kontekst i instrukcje do tego podstawowego promptu. Interfejs [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) pozwala nam skonstruować złożony prompt jako zbiór _wiadomości_ zawierający:

- pary/wejścia i wyjścia odzwierciedlające _wejście_ użytkownika i _odpowiedź_ asystenta.
- Wiadomość systemową określającą kontekst zachowania lub osobowości asystenta.

Żądanie ma teraz poniższą postać, w której _tokenizacja_ skutecznie ujmuje istotne informacje z kontekstu i rozmowy. Zmiana kontekstu systemowego może teraz mieć równie duży wpływ na jakość uzupełnień, co dane wejściowe podawane przez użytkownika.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt instrukcyjny

W powyższych przykładach prompt użytkownika był prostym zapytaniem tekstowym, które można zinterpretować jako prośbę o informacje. Dzięki promptom _instrukcyjnym_ możemy użyć tekstu do dokładniejszego określenia zadania i lepszego pokierowania AI. Oto przykład:

| Prompt (Wejście)                                                                                                                                                                                                                         | Uzupełnienie (Wyjście)                                                                                                        | Typ instrukcji    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napisz opis wojny secesyjnej                                                                                                                                                                                                   | _zwrócił prosty akapit_                                                                                              | Prosta              |
| Napisz opis wojny secesyjnej. Podaj kluczowe daty i wydarzenia oraz opisz ich znaczenie                                                                                                                                     | _zwrócił akapit, po którym nastąpiła lista dat kluczowych wydarzeń wraz z opisami_                                             | Złożona             |
| Napisz opis wojny secesyjnej w 1 akapicie. Podaj 3 wypunktowane kluczowe daty i ich znaczenie. Podaj 3 dodatkowe wypunktowane postacie historyczne i ich dokonania. Zwróć wynik jako plik JSON | _zwraca bardziej szczegółowe informacje w polu tekstowym, sformatowane jako JSON, który można skopiować i wkleić do pliku, a następnie w razie potrzeby zweryfikować_ | Złożona. Sformatowana. |

## Treść główna

W powyższych przykładach prompt nadal był dość otwarty, pozwalając modelowi LLM zdecydować, która część jego wstępnie wytrenowanego zbioru danych jest istotna. W schemacie projektowym _treści głównej_ tekst wejściowy dzieli się na dwie części:

- instrukcję (działanie)
- istotną treść (która wpływa na działanie)

Oto przykład, w którym instrukcja brzmi: „streść to w 2 zdaniach”.

| Prompt (Wejście)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Uzupełnienie (Wyjście)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół raza większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom jeszcze przed początkiem historii spisanej.[19] Obserwowany z Ziemi Jowisz może być na tyle jasny, że odbite od niego światło rzuca widoczne cienie,[20] i jest średnio trzecim najjaśniejszym naturalnym obiektem na nocnym niebie, po Księżycu i Wenus. <br/> **Streść to w 2 krótkich zdaniach** | Jowisz, piąta planeta od Słońca, jest największą planetą Układu Słonecznego i słynie z tego, że jest jednym z najjaśniejszych obiektów na nocnym niebie. Nazwany na cześć rzymskiego boga Jowisza, jest gazowym olbrzymem o masie dwa i pół raza większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. |

Segment treści głównej można wykorzystać na różne sposoby, aby tworzyć skuteczniejsze instrukcje:

- **Przykłady** — zamiast mówić modelowi wprost, co ma zrobić, podaj mu przykłady oczekiwanego działania i pozwól wywnioskować wzorzec.
- **Podpowiedzi** — po instrukcji umieść „podpowiedź”, która naprowadzi model na bardziej trafne odpowiedzi.
- **Szablony** — to powtarzalne „przepisy” na prompty z symbolami zastępczymi (zmiennych) które można dostosować do danych dla konkretnych zastosowań.

Przyjrzyjmy się tym rozwiązaniom w praktyce.

### Wykorzystanie przykładów

To podejście polega na wykorzystaniu treści głównej do „nakarmienia modelu” przykładami oczekiwanego wyniku dla danej instrukcji, tak aby model sam wywnioskował wzorzec. W zależności od liczby podanych przykładów możemy stosować promptowanie zero-shot, one-shot, few-shot itd.

Prompt składa się teraz z trzech elementów:

- Opisu zadania
- Kilku przykładów oczekiwanego wyniku
- Początku nowego przykładu (który staje się niejawnym opisem zadania)

| Typ uczenia | Prompt (Wejście)                                                                                                                                        | Uzupełnienie (Wyjście)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | „The Sun is Shining”. Przetłumacz na hiszpański                                                                                                            | „El Sol está brillando”.    |
| One-shot      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| Few-shot      | Zawodnik obiegł bazy => Baseball <br/> Zawodnik zaserwował asa => Tenis <br/> Zawodnik zdobył sześć punktów => Krykiet <br/> Zawodnik wykonał wsad => | Koszykówka                  |
|               |                                                                                                                                                       |                             |

Zwróć uwagę, że musieliśmy podać wyraźną instrukcję („Przetłumacz na hiszpański”) w przypadku promptowania zero-shot, ale w przykładzie one-shot instrukcja zostaje wywnioskowana. Przykład few-shot pokazuje, że dodanie kolejnych przykładów pozwala modelom trafniej wnioskować bez dodatkowych instrukcji.

### Podpowiedzi w promptach

Inną techniką wykorzystania treści głównej jest podanie _podpowiedzi_ zamiast przykładów. W tym przypadku delikatnie naprowadzamy model na właściwy kierunek, _rozpoczynając_ od fragmentu odzwierciedlającego oczekiwany format odpowiedzi. Model „podchwytuje wskazówkę” i kontynuuje w podobnym stylu.

| Liczba podpowiedzi | Prompt (Wejście)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Uzupełnienie (Wyjście)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół raza większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom jeszcze przed początkiem historii spisanej. <br/>**Streść to**                                       | Jowisz jest największą planetą Układu Słonecznego i piątą od Słońca. Jest gazowym olbrzymem o masie równej 1/1000 masy Słońca, ale jest cięższy niż wszystkie pozostałe planety razem wzięte. Starożytne cywilizacje znały Jowisza od dawna, a planeta jest dobrze widoczna na nocnym niebie.. |
| 1              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół raza większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom jeszcze przed początkiem historii spisanej. <br/>**Streść to** <br/> Dowiedzieliśmy się, że Jowisz | jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół raza większej niż łączna masa pozostałych planet. Jest dobrze widoczny gołym okiem i znany od starożytności.                        |
| 2              | Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca, ale dwa i pół raza większej niż łączna masa wszystkich pozostałych planet Układu Słonecznego. Jowisz jest jednym z najjaśniejszych obiektów widocznych gołym okiem na nocnym niebie i był znany starożytnym cywilizacjom jeszcze przed początkiem historii spisanej. <br/>**Streść to** <br/> 3 najważniejsze poznane fakty:         | 1. Jowisz jest piątą planetą od Słońca i największą planetą Układu Słonecznego. <br/> 2. Jest gazowym olbrzymem o masie równej jednej tysięcznej masy Słońca...<br/> 3. Jowisz jest widoczny gołym okiem od czasów starożytnych...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Szablony promptów

Szablon promptu to _zdefiniowany wcześniej przepis na prompt_ który można przechowywać i ponownie wykorzystywać w razie potrzeby, aby zapewnić spójniejsze doświadczenia użytkowników na dużą skalę. W najprostszej postaci jest po prostu zbiorem przykładów promptów, takich jak [ten z OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) który zawiera zarówno interaktywne elementy promptu, (wiadomości użytkownika i systemowe) jak i format żądania obsługiwany przez API — co umożliwia ponowne wykorzystanie.

W bardziej złożonej postaci, takiej jak [ten przykład z LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) zawiera _symbole zastępcze_ które można zastąpić danymi z różnych źródeł, (takich jak dane wejściowe użytkownika, kontekst systemowy, zewnętrzne źródła danych itp.) aby dynamicznie generować prompt. Dzięki temu możemy utworzyć bibliotekę promptów wielokrotnego użytku, które zapewnią spójne doświadczenia użytkowników **programowo** na dużą skalę.

Ostatecznie prawdziwa wartość szablonów polega na możliwości tworzenia i publikowania _bibliotek promptów_ dla wyspecjalizowanych dziedzin zastosowań — w których szablon promptu jest _zoptymalizowany_ tak, aby uwzględniał kontekst lub przykłady specyficzne dla aplikacji, dzięki czemu odpowiedzi są bardziej trafne i dokładne dla docelowych odbiorców. Repozytorium [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) jest doskonałym przykładem tego podejścia: gromadzi bibliotekę promptów dla edukacji, kładąc nacisk na kluczowe cele, takie jak planowanie lekcji, projektowanie programu nauczania czy korepetycje dla uczniów.

## Treść pomocnicza

Jeśli przyjmiemy, że konstrukcja promptu obejmuje instrukcję (zadania) i docelową (treść główną), to _treść pomocnicza_ jest dodatkowym kontekstem, który dostarczamy, aby **w jakiś sposób wpłynąć na wynik**. Mogą to być parametry dostrajania, instrukcje formatowania, taksonomie tematów itp., które pomagają modelowi _dostosować_ odpowiedź do pożądanych celów lub oczekiwań użytkownika.

Na przykład: mając katalog kursów zawierający obszerne metadane, takie jak (nazwa, opis, poziom, tagi metadanych, instruktor itp.) dla wszystkich dostępnych kursów w programie nauczania:

- możemy określić instrukcję: „streść katalog kursów na semestr jesienny 2023”
- możemy wykorzystać treść główną, aby podać kilka przykładów oczekiwanego wyniku
- możemy wykorzystać treść pomocniczą, aby wskazać 5 najważniejszych interesujących nas „tagów”.

Model może teraz przygotować podsumowanie w formacie pokazanym w kilku przykładach — jeśli jednak wynik zawiera wiele tagów, może nadać priorytet 5 tagom wskazanym w treści pomocniczej.

---

<!--
LESSON TEMPLATE:
Ta część powinna omawiać podstawowe pojęcie #1.
Utrwal pojęcie za pomocą przykładów i odnośników.

POJĘCIE #3:
Techniki inżynierii promptów.
Jakie są podstawowe techniki inżynierii promptów?
Zilustruj je kilkoma ćwiczeniami.
-->

## Najlepsze praktyki w tworzeniu promptów

Teraz, gdy wiemy, jak prompty mogą być _konstruowane_, możemy zacząć zastanawiać się, jak je _projektować_ tak, aby odzwierciedlały najlepsze praktyki. Możemy rozważyć to w dwóch aspektach — właściwe _nastawienie_ i stosowanie właściwych _technik_.

### Nastawienie przy tworzeniu promptów

Tworzenie promptów to proces prób i błędów, dlatego pamiętaj o trzech ogólnych wskazówkach:

1. **Znajomość domeny ma znaczenie.** Trafność i adekwatność odpowiedzi zależą od _domeny,_ w której działa dana aplikacja lub użytkownik. Kieruj się intuicją i wiedzą specjalistyczną z danej dziedziny, aby **odpowiednio dostosowywać techniki** . Możesz na przykład określić _osobowości właściwe dla danej domeny_ w promptach systemowych lub użyć _szablonów właściwych dla danej domeny_ w promptach użytkownika. Dodaj treści uzupełniające uwzględniające kontekst danej domeny albo użyj _wskazówek i przykładów właściwych dla danej domeny_ aby ukierunkować model na znane mu wzorce użycia.

2. **Znajomość modelu ma znaczenie.** Wiemy, że modele są z natury stochastyczne. Ich implementacje mogą się jednak różnić pod względem używanego zbioru danych treningowych, (wiedzy zdobytej podczas wstępnego trenowania), oferowanych możliwości (np. przez API lub SDK) oraz rodzaju treści, pod kątem których są optymalizowane (np. kodu, obrazów lub tekstu). Poznaj mocne strony i ograniczenia używanego modelu, a następnie wykorzystaj tę wiedzę, aby _ustalać priorytety zadań_ lub tworzyć _dostosowane szablony_ zoptymalizowane pod kątem możliwości modelu.

3. **Iteracja i walidacja mają znaczenie.** Modele szybko się rozwijają, podobnie jak techniki inżynierii promptów. Jako ekspert w danej dziedzinie możesz dysponować dodatkowym kontekstem lub kryteriami _dotyczącymi_ Twojej konkretnej aplikacji, które mogą nie mieć zastosowania w szerszej społeczności. Użyj narzędzi i technik inżynierii promptów, aby przyspieszyć tworzenie promptów, a następnie iteruj i waliduj wyniki, korzystając z własnej intuicji i wiedzy specjalistycznej. Zapisuj swoje spostrzeżenia i twórz **bazę wiedzy** (np. biblioteki promptów) z której inni będą mogli korzystać jako z nowego punktu wyjścia, by w przyszłości szybciej wprowadzać kolejne iteracje.

## Najlepsze praktyki

Przyjrzyjmy się teraz powszechnie stosowanym najlepszym praktykom zalecanym przez praktyków [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) i [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Co                              | Dlaczego                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Oceniaj najnowsze modele.       | Nowsze generacje modeli prawdopodobnie oferują lepsze funkcje i wyższą jakość, ale mogą też wiązać się z większymi kosztami. Oceń ich wpływ, a następnie podejmij decyzję o migracji.                                                                                |
| Oddziel instrukcje od kontekstu   | Sprawdź, czy Twój dostawca/modelu określa _separatory_ służące do wyraźniejszego oddzielania instrukcji, treści głównych i uzupełniających. Dzięki temu modele mogą dokładniej przypisywać tokenom odpowiednią wagę.                                                         |
| Pisz konkretnie i jasno             | Podaj więcej szczegółów dotyczących pożądanego kontekstu, wyniku, długości, formatu, stylu itp. Poprawi to jakość i spójność odpowiedzi. Zapisuj sprawdzone rozwiązania w szablonach wielokrotnego użytku.                                                          |
| Opisuj dokładnie i podawaj przykłady      | Modele mogą lepiej reagować na podejście „pokaż i opowiedz”. Zacznij od `zero-shot` podejścia, w którym podajesz instrukcję (bez przykładów) a następnie spróbuj `few-shot` udoskonalić prompt, podając kilka przykładów oczekiwanego wyniku. Używaj analogii. |
| Używaj wskazówek, aby zainicjować generowanie | Ukierunkuj model na pożądany wynik, podając mu słowa lub zwroty, od których może rozpocząć odpowiedź.                                                                                                               |
| Powtarzaj kluczowe informacje                       | Czasami trzeba powtórzyć modelowi to samo. Podaj instrukcje przed główną treścią i po niej, użyj instrukcji oraz wskazówki itd. Iteruj i sprawdzaj, co działa.                                                         |
| Kolejność ma znaczenie                     | Kolejność, w jakiej przedstawiasz modelowi informacje, może wpływać na wynik — nawet w przykładach uczących — ze względu na efekt świeżości. Wypróbuj różne warianty, aby sprawdzić, który działa najlepiej.                                                               |
| Daj modelowi wyjście awaryjne           | Podaj modelowi _zapasową_ odpowiedź, którą może zwrócić, jeśli z jakiegokolwiek powodu nie będzie w stanie wykonać zadania. Może to zmniejszyć ryzyko generowania przez modele nieprawdziwych lub zmyślonych odpowiedzi.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Jak w przypadku każdej najlepszej praktyki pamiętaj, że _efekty mogą być różne_ w zależności od modelu, zadania i domeny. Potraktuj te wskazówki jako punkt wyjścia i iteruj, aby znaleźć rozwiązania najlepiej dopasowane do swoich potrzeb. Wraz z pojawianiem się nowych modeli i narzędzi stale oceniaj na nowo proces inżynierii promptów, koncentrując się na skalowalności procesu i jakości odpowiedzi.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadanie

Gratulacje! Dotarłeś do końca tej lekcji! Czas sprawdzić niektóre z tych pojęć i technik na rzeczywistych przykładach!

W ramach zadania skorzystamy z notatnika Jupyter zawierającego ćwiczenia, które możesz wykonywać interaktywnie. Możesz też rozszerzyć notatnik o własne komórki Markdown i Code, aby samodzielnie zgłębiać pomysły i techniki.

### Aby rozpocząć, utwórz fork repozytorium, a następnie

- (Zalecane) uruchom GitHub Codespaces
- (Możesz też) sklonować repozytorium na swoje urządzenie i użyć go z Docker Desktop
- (Możesz też) otworzyć notatnik w wybranym środowisku uruchomieniowym.

### Następnie skonfiguruj zmienne środowiskowe

- Skopiuj plik `.env.copy` z katalogu głównego repozytorium do `.env` i uzupełnij wartości `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` oraz `AZURE_OPENAI_DEPLOYMENT` . Wróć do sekcji [Środowisko edukacyjne](#learning-sandbox) aby dowiedzieć się, jak to zrobić.

### Następnie otwórz notatnik Jupyter

- Wybierz jądro środowiska uruchomieniowego. Jeśli korzystasz z opcji 1 lub 2, wybierz **Python (kursu GenAI)**, , czyli jądro Python 3.14.11 udostępniane przez kontener deweloperski.

Możesz już wykonywać ćwiczenia. Pamiętaj, że nie ma tu _dobrych ani złych_ odpowiedzi — chodzi o eksperymentowanie metodą prób i błędów oraz rozwijanie intuicji dotyczącej tego, co działa w przypadku danego modelu i domeny aplikacji.

_Dlatego ta lekcja nie zawiera sekcji z rozwiązaniami w kodzie. Zamiast tego w notatniku znajdziesz komórki Markdown zatytułowane „Moje rozwiązanie:”, które przedstawiają przykładowy wynik.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Sprawdź swoją wiedzę

Który z poniższych promptów stosuje się do rozsądnych najlepszych praktyk?

1. Pokaż mi obraz czerwonego samochodu
2. Pokaż mi obraz czerwonego samochodu marki Volvo, model XC90, zaparkowanego przy klifie o zachodzie słońca
3. Pokaż mi obraz czerwonego samochodu marki Volvo, model XC90

A: 2 — to najlepszy prompt, ponieważ podaje szczegóły dotyczące tego, „co” ma się znaleźć na obrazie, i precyzuje (że nie chodzi o dowolny samochód, lecz o konkretną markę i model,) a także opisuje całe otoczenie. Na drugim miejscu jest 3, ponieważ również zawiera wiele szczegółów.

## 🚀 Wyzwanie

Sprawdź, czy możesz zastosować technikę „wskazówki” w prompcie: Dokończ zdanie „Pokaż mi obraz czerwonego samochodu marki Volvo i ”. Co odpowie model i jak możesz ulepszyć prompt?

## Świetna robota! Kontynuuj naukę

Chcesz dowiedzieć się więcej o różnych zagadnieniach związanych z inżynierią promptów? Odwiedź stronę [dalsza nauka](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) aby znaleźć inne świetne materiały na ten temat.

Przejdź do lekcji 5, w której omówimy [zaawansowane techniki tworzenia promptów](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->