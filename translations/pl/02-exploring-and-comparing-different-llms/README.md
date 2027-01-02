# Poznawanie i porównywanie różnych LLM-ów

[![Poznawanie i porównywanie różnych LLM-ów](../../../translated_images/pl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknij powyższy obraz, aby obejrzeć nagranie z tej lekcji_

W poprzedniej lekcji zobaczyliśmy, jak generatywna sztuczna inteligencja zmienia krajobraz technologiczny, jak działają duże modele językowe (LLM-y) i jak firma — taka jak nasz startup — może wykorzystywać je w swoich przypadkach użycia i rozwijać się! W tym rozdziale chcemy porównać i zestawić różne rodzaje dużych modeli językowych (LLM-ów) aby poznać ich zalety i wady.

Kolejnym krokiem w rozwoju naszego startupu jest poznanie obecnego krajobrazu LLM-ów i ustalenie, które z nich sprawdzą się w naszym przypadku.

## Wprowadzenie

W tej lekcji omówimy:

- Różne rodzaje LLM-ów dostępne obecnie.
- Testowanie, iterowanie i porównywanie różnych modeli pod kątem własnego przypadku użycia w Azure.
- Sposoby wdrażania LLM-a.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wybrać odpowiedni model do danego przypadku użycia.
- Zrozumieć, jak testować model, iterować nad nim i poprawiać jego wydajność.
- Wiedzieć, jak firmy wdrażają modele.

## Poznaj różne rodzaje LLM-ów

LLM-y można podzielić na kategorie na podstawie ich architektury, danych treningowych i zastosowania. Zrozumienie tych różnic pomoże naszemu startupowi wybrać odpowiedni model do danego scenariusza oraz zrozumieć, jak testować model, iterować nad nim i poprawiać jego wydajność.

Istnieje wiele różnych modeli LLM. Wybór zależy od tego, do czego chcesz ich używać, jakimi danymi dysponujesz, ile chcesz wydać i od innych czynników.

Jeśli chcesz używać modeli do generowania tekstu, dźwięku, wideo, obrazów i innych treści, możesz wybrać różne rodzaje modeli.

- **Rozpoznawanie dźwięku i mowy**. Modele typu Whisper nadal dobrze sprawdzają się jako uniwersalne modele rozpoznawania mowy, ale w zastosowaniach produkcyjnych można też dziś wybierać spośród nowszych modeli zamieniających mowę na tekst, takich jak `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, a także wariantów z diarizacją. Wybierając model do danego scenariusza, oceń obsługę języków, diarizację, działanie w czasie rzeczywistym, opóźnienia i koszt. Więcej informacji znajdziesz w [dokumentacji OpenAI dotyczącej zamiany mowy na tekst](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generowanie obrazów**. DALL-E i Midjourney to dobrze znane narzędzia do generowania obrazów, ale obecnie interfejsy API OpenAI do generowania obrazów bazują na modelach GPT Image, takich jak `gpt-image-2`, a także na powszechnie używanych rodzinach modeli, takich jak Stable Diffusion, Imagen, Flux i inne. Porównaj zgodność z poleceniami, możliwości edycji, kontrolę stylu, wymogi bezpieczeństwa i warunki licencyjne. Więcej informacji znajdziesz w [przewodniku OpenAI dotyczącym generowania obrazów](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) oraz w rozdziale 9 tego programu nauczania.

- **Generowanie tekstu**. Modele tekstowe obejmują obecnie modele najnowocześniejsze, modele rozumujące, mniejsze modele o niskich opóźnieniach oraz modele z otwartymi wagami. Przykłady to modele OpenAI GPT-5.x, modele Anthropic Claude 4.x, modele Google Gemini 3.x, modele Meta Llama 4 i modele Mistral. Nie wybieraj modelu wyłącznie na podstawie daty premiery lub ceny; porównaj jakość wykonywania zadań, opóźnienia, długość okna kontekstowego, obsługę narzędzi, zachowanie w zakresie bezpieczeństwa, dostępność regionalną i całkowity koszt. Dobrym miejscem do porównania modeli dostępnych na platformie Azure jest [katalog modeli Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) .

- **Multimodalność**. Wiele współczesnych modeli potrafi przetwarzać nie tylko tekst. Niektóre przyjmują obrazy, dźwięk lub wideo, niektóre mogą wywoływać narzędzia, a wyspecjalizowane modele potrafią generować obrazy, dźwięk lub wideo. Na przykład obecne modele OpenAI obsługują wejściowy tekst i obrazy, modele Gemini — zależnie od wariantu — mogą obsługiwać tekst, kod, obrazy, dźwięk i wideo, a Llama 4 Scout i Maverick to multimodalne modele z otwartymi wagami, zaprojektowane jako multimodalne od podstaw. Zanim oprzesz na danym modelu swój proces pracy, sprawdź na jego karcie obsługiwane modalności wejściowe i wyjściowe.

Wybór modelu zapewnia pewne podstawowe możliwości, które jednak mogą nie wystarczyć. Często firma ma własne dane, które trzeba w jakiś sposób udostępnić LLM-owi. Istnieje kilka różnych sposobów, by to zrobić — omówimy je w kolejnych sekcjach.

### Modele bazowe a LLM-y

Termin „model bazowy” został [stworzony przez naukowców ze Stanfordu](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) i zdefiniowany jako model sztucznej inteligencji spełniający określone kryteria, takie jak:

- **Są trenowane z wykorzystaniem uczenia nienadzorowanego lub samonadzorowanego**, czyli na nieoznaczonych danych multimodalnych, bez konieczności ręcznego opisywania ani etykietowania danych na potrzeby treningu.
- **Są bardzo dużymi modelami**, opartymi na bardzo głębokich sieciach neuronowych, trenowanymi na miliardach parametrów.
- **Zazwyczaj mają stanowić „fundament” dla innych modeli**, co oznacza, że mogą służyć jako punkt wyjścia do tworzenia kolejnych modeli, na przykład przez dostrajanie.

![Modele bazowe a LLM-y](../../../translated_images/pl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Źródło obrazu: [Niezbędny przewodnik po modelach bazowych i dużych modelach językowych | autorstwa Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Aby lepiej wyjaśnić tę różnicę, przyjrzyjmy się ChatGPT jako przykładowi historycznemu. Wczesne wersje ChatGPT wykorzystywały GPT-3.5 jako model bazowy. Następnie OpenAI użyło danych dotyczących rozmów i technik dostrajania, aby stworzyć dostrojoną wersję, która lepiej sprawdzała się w scenariuszach konwersacyjnych, takich jak chatboty. Współczesne usługi AI często przełączają się między kilkoma wariantami modeli, dlatego nazwa usługi i nazwa wykorzystywanego modelu nie zawsze są tym samym.

![Model bazowy](../../../translated_images/pl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Źródło obrazu: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modele z otwartymi wagami/a modele open source i modele własnościowe

Innym sposobem podziału LLM-ów jest rozróżnienie modeli z otwartymi wagami, modeli open source i modeli własnościowych.

Modele open source i modele z otwartymi wagami udostępniają artefakty modelu do wglądu, pobrania lub dostosowania, ale różnią się warunkami licencji. Niektóre są w pełni otwartoźródłowe, a inne to modele z otwartymi wagami objęte ograniczeniami dotyczącymi użytkowania. Mogą być przydatne, gdy firma potrzebuje większej kontroli nad wdrożeniem, lokalizacją danych, kosztami lub możliwością dostosowania. Przed wdrożeniem produkcyjnym zespoły muszą jednak sprawdzić warunki licencji, koszty udostępniania, utrzymanie, aktualizacje zabezpieczeń i jakość ewaluacji. Przykłady obejmują [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), niektóre modele [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), a także wiele modeli hostowanych w serwisie [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Modele własnościowe należą do dostawcy i są przez niego hostowane. Często są zoptymalizowane pod kątem zarządzania nimi w środowisku produkcyjnym i mogą oferować dobre wsparcie, systemy bezpieczeństwa, integrację z narzędziami i skalowalność. Klienci zazwyczaj nie mogą jednak sprawdzić ani zmodyfikować wag modelu, a przed użyciem muszą zapoznać się z warunkami dostawcy dotyczącymi prywatności, przechowywania danych, zgodności z przepisami i dozwolonego użytkowania. Przykłady obejmują [modele OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)oraz [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Osadzanie a generowanie obrazów, tekstu i kodu

LLM-y można też klasyfikować według rodzaju generowanych przez nie wyników.

Osadzenia to zestaw modeli, które mogą przekształcać tekst w postać numeryczną, zwaną embeddingiem, czyli numeryczną reprezentację tekstu wejściowego. Osadzenia ułatwiają maszynom zrozumienie relacji między słowami lub zdaniami i mogą być wykorzystywane jako dane wejściowe przez inne modele, takie jak modele klasyfikacyjne lub modele klasteryzacji, które osiągają lepsze wyniki na danych numerycznych. Modele embeddingów są często używane w uczeniu transferowym, w którym model jest tworzony do zadania zastępczego, dla którego dostępna jest duża ilość danych, a następnie wagi modelu (embeddingi) są ponownie wykorzystywane w innych dalszych zadaniach. Przykładem z tej kategorii są [embeddingi OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Osadzanie](../../../translated_images/pl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modele generowania obrazów to modele, które generują obrazy. Są one często wykorzystywane do edycji, syntezy i translacji obrazów. Modele generowania obrazów są często trenowane na dużych zbiorach danych zawierających obrazy, takich jak [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), i mogą służyć do generowania nowych obrazów lub edytowania istniejących za pomocą technik takich jak inpainting, zwiększanie rozdzielczości i koloryzacja. Przykłady obejmują [modele GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modele Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)oraz modele Imagen.

![Generowanie obrazów](../../../translated_images/pl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modele do generowania tekstu i kodu tworzą tekst lub kod. Często wykorzystuje się je do streszczania, tłumaczenia i odpowiadania na pytania. Modele generujące tekst są zwykle trenowane na dużych zbiorach danych tekstowych, takich jak [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), i mogą służyć do generowania tekstu lub odpowiadania na pytania. Modele generujące kod, takie jak [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), są często trenowane na dużych zbiorach kodu, na przykład z GitHub, i mogą służyć do generowania nowego kodu lub naprawiania błędów w istniejącym kodzie.

![Generowanie tekstu i kodu](../../../translated_images/pl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Architektura enkoder-dekoder a architektura wyłącznie dekoderowa

Aby omówić różne typy architektur LLM-ów, posłużmy się analogią.

Wyobraź sobie, że kierownik zlecił ci przygotowanie quizu dla uczniów. Masz dwoje współpracowników: jedna osoba odpowiada za tworzenie treści, a druga za ich sprawdzanie.

Twórca treści przypomina model wyłącznie dekoderowy: może przyjrzeć się tematowi, zobaczyć, co już napisano, a następnie kontynuować tworzenie treści w oparciu o ten kontekst. Modele te świetnie tworzą angażujące i pouczające treści, ale nie zawsze są najlepszym wyborem, gdy zadanie polega wyłącznie na klasyfikowaniu, wyszukiwaniu lub kodowaniu informacji. Przykładami rodzin modeli wyłącznie dekoderowych są GPT i Llama.

Osoba sprawdzająca przypomina model wyłącznie enkoderowy: analizuje treść kursu i odpowiedzi, dostrzega relacje między nimi i rozumie kontekst, ale nie radzi sobie z generowaniem treści. Przykładem modelu wyłącznie enkoderowego jest BERT.

Wyobraź sobie, że mamy też osobę, która potrafi zarówno tworzyć, jak i sprawdzać quiz — to model enkoder-dekoder. Przykładami takich modeli są BART i T5.

### Usługa a model

Omówmy teraz różnicę między usługą a modelem. Usługa to produkt oferowany przez dostawcę usług chmurowych, często stanowiący połączenie modeli, danych i innych komponentów. Model jest podstawowym składnikiem usługi i często ma postać modelu bazowego, takiego jak LLM.

Usługi są często zoptymalizowane pod kątem zastosowań produkcyjnych i łatwiejsze w obsłudze niż modele, na przykład dzięki graficznemu interfejsowi użytkownika. Nie zawsze są jednak bezpłatne i mogą wymagać subskrypcji lub opłaty. W zamian użytkownik korzysta ze sprzętu i zasobów właściciela usługi, co pomaga optymalizować wydatki i łatwo skalować rozwiązanie. Przykładem usługi jest [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), która oferuje taryfę pay-as-you-go, co oznacza, że użytkownicy płacą proporcjonalnie do stopnia wykorzystania usługi. Azure OpenAI Service zapewnia też zabezpieczenia klasy korporacyjnej i ramy odpowiedzialnej AI, uzupełniające możliwości modeli.

Modele to artefakty sieci neuronowej: parametry, wagi, architektura, tokenizator i konfiguracja pomocnicza. Uruchomienie modelu lokalnie lub w środowisku prywatnym wymaga odpowiedniego sprzętu, infrastruktury do jego udostępniania, monitorowania oraz zgodnej licencji typu open source/licencji open-weight lub licencji komercyjnej. Modele z otwartymi wagami, takie jak Llama 4 czy modele Mistral, można hostować samodzielnie, ale nadal wymagają mocy obliczeniowej i wiedzy operacyjnej.

## Jak testować różne modele i iterować nad nimi, aby poznać ich wydajność na platformie Azure

Gdy nasz zespół pozna już dostępne LLM-y i wybierze kilka dobrych kandydatów do swoich zastosowań, kolejnym krokiem będzie przetestowanie ich na własnych danych i w ramach własnych obciążeń. To iteracyjny proces oparty na eksperymentach i pomiarach.
Większość modeli wymienionych w poprzednich akapitach (modeli OpenAI, modeli z otwartymi wagami, takich jak Llama 4 i Mistral, oraz modeli z Hugging Face) jest dostępna w usłudze [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), dawniej Azure AI Studio/Azure AI Foundry to ujednolicona platforma Azure do tworzenia aplikacji i agentów AI. Pomaga programistom zarządzać całym cyklem życia — od eksperymentowania i ewaluacji po wdrażanie, monitorowanie i zarządzanie. Katalog modeli w Microsoft Foundry umożliwia użytkownikom:

- Wyszukiwanie interesujących modeli bazowych w katalogu, w tym modeli sprzedawanych przez Azure oraz modeli od partnerów i dostawców społecznościowych. Użytkownicy mogą filtrować modele według zadania, dostawcy, licencji, opcji wdrożenia lub nazwy.

![Katalog modeli](../../../translated_images/pl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Przeglądanie karty modelu, zawierającej szczegółowy opis przeznaczenia i danych treningowych, przykładowy kod oraz wyniki ewaluacji w bibliotece ewaluacji wewnętrznych.

![Karta modelu](../../../translated_images/pl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Porównywanie wyników testów porównawczych dla modeli i zbiorów danych dostępnych w branży, aby ocenić, który model najlepiej odpowiada danemu zastosowaniu biznesowemu. Służy do tego panel [Testy porównawcze modeli](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Testy porównawcze modeli](../../../translated_images/pl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Dostrajanie obsługiwanych modeli na własnych danych treningowych, aby poprawić ich wydajność w określonym obciążeniu, z wykorzystaniem możliwości eksperymentowania i śledzenia w Microsoft Foundry.

![Dostrajanie modeli](../../../translated_images/pl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Wdrażanie oryginalnego modelu wstępnie wytrenowanego lub jego dostrojonej wersji w zdalnym punkcie końcowym wnioskowania działającym w czasie rzeczywistym, z użyciem zarządzanych zasobów obliczeniowych lub opcji wdrożenia bezserwerowego, tak aby aplikacje mogły z niego korzystać.

![Wdrażanie modeli](../../../translated_images/pl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nie wszystkie modele z katalogu są obecnie dostępne do dostrajania i/lub wdrażania w modelu płatności za użycie. Szczegółowe informacje o możliwościach i ograniczeniach modelu znajdziesz na jego karcie.

## Poprawianie wyników LLM

Wraz z naszym zespołem startupowym przyjrzeliśmy się różnym rodzajom LLM-ów oraz platformie chmurowej (Microsoft Foundry), która pozwala nam porównywać różne modele, oceniać je na danych testowych, poprawiać ich wydajność i wdrażać je w punktach końcowych wnioskowania.

Kiedy jednak warto rozważyć dostrojenie modelu zamiast używania modelu wstępnie wytrenowanego? Czy istnieją inne sposoby poprawy wydajności modelu w przypadku określonych obciążeń?

Firma może zastosować kilka metod, aby uzyskać potrzebne wyniki z LLM-a. Podczas wdrażania LLM-a w środowisku produkcyjnym można wybrać różne typy modeli o różnym stopniu wytrenowania, różniące się poziomem złożoności, kosztami i jakością. Oto kilka metod:

- **Inżynieria promptów z kontekstem**. Chodzi o to, by dostarczyć wystarczająco dużo kontekstu w prompcie, aby uzyskać potrzebne odpowiedzi.

- **Generowanie wspomagane wyszukiwaniem, RAG**. Twoje dane mogą na przykład znajdować się w bazie danych lub punkcie końcowym w sieci. Aby mieć pewność, że te dane lub ich podzbiór zostaną uwzględnione w prompcie, możesz pobrać istotne dane i dodać je do promptu użytkownika.

- **Dostrojony model**. W tym przypadku model jest dalej trenowany na własnych danych, dzięki czemu staje się dokładniejszy i lepiej odpowiada na Twoje potrzeby, ale może to być kosztowne.

![Wdrażanie LLM-ów](../../../translated_images/pl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Źródło obrazu: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Inżynieria promptów z kontekstem

Wstępnie wytrenowane LLM-y bardzo dobrze radzą sobie z ogólnymi zadaniami przetwarzania języka naturalnego, nawet gdy wywołuje się je krótkim promptem, na przykład zdaniem do dokończenia lub pytaniem – jest to tak zwane uczenie „zero-shot”.

Jednak im lepiej użytkownik sformułuje zapytanie, podając szczegółowe polecenie i przykłady – czyli kontekst – tym dokładniejsza będzie odpowiedź i tym lepiej będzie odpowiadać oczekiwaniom użytkownika. W takim przypadku mówimy o uczeniu „one-shot”, jeśli prompt zawiera tylko jeden przykład, oraz o uczeniu „few-shot”, jeśli zawiera wiele przykładów.
Inżynieria promptów z kontekstem to najbardziej opłacalny sposób na rozpoczęcie pracy.

### Generowanie wspomagane wyszukiwaniem (RAG)

LLM-y mają takie ograniczenie, że do generowania odpowiedzi mogą wykorzystywać tylko dane użyte podczas ich trenowania. Oznacza to, że nie znają faktów, które miały miejsce po zakończeniu procesu trenowania, i nie mają dostępu do informacji niepublicznych (takich jak dane firmy).
Można temu zaradzić za pomocą RAG – techniki, która wzbogaca prompt o zewnętrzne dane w postaci fragmentów dokumentów, z uwzględnieniem limitów długości promptu. Obsługują ją narzędzia do pracy z bazami danych wektorowych (takie jak [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), które pobierają przydatne fragmenty z różnych, wcześniej zdefiniowanych źródeł danych i dodają je do kontekstu promptu.

Ta technika jest bardzo przydatna, gdy firma nie ma wystarczającej ilości danych, czasu ani zasobów, by dostroić LLM-a, ale nadal chce poprawić jego wydajność w przypadku określonego obciążenia i ograniczyć ryzyko występowania halucynacji, nieaktualnych lub nieuzasadnionych odpowiedzi.

### Dostrojony model

Dostrajanie to proces wykorzystujący uczenie transferowe do „przystosowania” modelu do zadania podrzędnego lub rozwiązania konkretnego problemu. W przeciwieństwie do uczenia few-shot i RAG, w jego wyniku powstaje nowy model ze zaktualizowanymi wagami i obciążeniami. Wymaga zestawu przykładów treningowych składających się z pojedynczego wejścia (promptu) i powiązanego z nim wyjścia (uzupełnienia).
Takie podejście jest preferowane, gdy:

- **Używasz mniejszych modeli przeznaczonych do konkretnych zadań**. Firma chce dostroić mniejszy model do wąskiego zakresu zadań, zamiast wielokrotnie wysyłać prompty do większego, zaawansowanego modelu, co pozwala uzyskać bardziej opłacalne i szybsze rozwiązanie.

- **Bierzesz pod uwagę opóźnienia**. Opóźnienie ma znaczenie w danym zastosowaniu, więc nie można używać bardzo długich promptów albo liczba przykładów, na których model powinien się uczyć, przekracza limit długości promptu.

- **Dostosowujesz stabilne zachowanie**. Firma ma wiele przykładów wysokiej jakości i chce, aby model konsekwentnie stosował się do wzorca zadania, formatu wyjściowego, tonu lub stylu właściwego dla danej dziedziny. Jeśli głównym problemem są aktualne fakty lub prywatna wiedza, która często się zmienia, użyj RAG zamiast polegać wyłącznie na dostrajaniu.

### Wytrenowany model

Trenowanie LLM-a od podstaw jest bez wątpienia najtrudniejszym i najbardziej złożonym podejściem, wymagającym ogromnej ilości danych, wykwalifikowanych zasobów i odpowiedniej mocy obliczeniowej. To rozwiązanie warto rozważyć tylko wtedy, gdy firma ma zastosowanie specyficzne dla danej dziedziny i dużą ilość danych związanych z tą dziedziną.

## Sprawdź swoją wiedzę

Jakie podejście może być skuteczne w poprawianiu wyników generowanych przez LLM?

1. Inżynieria promptów z kontekstem
1. RAG
1. Dostrojony model

O: Wszystkie trzy metody mogą pomóc. Zacznij od inżynierii promptów i kontekstu, aby szybko uzyskać poprawę, a RAG zastosuj, gdy model potrzebuje aktualnych faktów lub prywatnych danych firmy. Wybierz dostrajanie, jeśli masz wystarczającą liczbę przykładów wysokiej jakości i potrzebujesz, aby model konsekwentnie stosował się do wzorca zadania, formatu, tonu lub wzorca charakterystycznego dla danej dziedziny.

## 🚀 Wyzwanie

Dowiedz się więcej o tym, jak możesz [wykorzystać RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) w swojej firmie.

## Świetna robota, kontynuuj naukę

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów edukacyjnych o generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej rozwijać swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 3, w której przyjrzymy się temu, jak [odpowiedzialnie tworzyć rozwiązania z generatywną AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->