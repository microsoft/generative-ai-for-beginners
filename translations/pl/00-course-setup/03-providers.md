# Wybór i konfigurowanie dostawcy LLM 🔑

Zadania **można** również skonfigurować do współpracy z jednym lub kilkoma wdrożeniami dużych modeli językowych (LLM) za pośrednictwem obsługiwanego dostawcy usług, takiego jak OpenAI, Azure lub Hugging Face. Udostępniają one _hostowany punkt końcowy_ (API) do którego możemy uzyskać programistyczny dostęp przy użyciu odpowiednich danych uwierzytelniających (klucza API lub tokenu). W tym kursie omawiamy następujących dostawców:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) z różnorodnymi modelami, w tym z podstawową serią GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) dla modeli OpenAI, z naciskiem na zastosowania w przedsiębiorstwach
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dla modeli OpenAI, Meta, Mistral, Cohere, Microsoft i innych, z uwierzytelnianiem za pomocą Microsoft Entra ID lub klucza API zasobu, jeśli obsługuje je dany punkt końcowy
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) dla modeli open source i serwera wnioskowania
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) lub [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) do wnioskowania na urządzeniu po pobraniu modeli; wymagana jest osobna kontrola obsługi/środowiska uruchomieniowego modelu

**Do tych ćwiczeń potrzebne będą własne konta**. Zadania są opcjonalne, więc możesz skonfigurować jednego, wszystkich lub żadnego z dostawców, zależnie od swoich zainteresowań. Oto kilka wskazówek dotyczących rejestracji:

| Rejestracja | Koszt | Klucz API | Piaskownica | Uwagi |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cennik](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Oparte na projektach](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kodu, przez przeglądarkę](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostępnych jest wiele modeli |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cennik](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Szybki start z SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Szybki start w Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Dostęp wymaga wcześniejszego złożenia wniosku](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cennik](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Konfiguracja projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Piaskownica Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Wymagana subskrypcja Azure; sprawdź opłaty za/narzędzia, kwalifikację do wersji próbnej i limity |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cennik](https://huggingface.co/pricing) | [Tokeny dostępu](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat oferuje ograniczoną liczbę modeli](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Działa na urządzeniu; wymagane są zasoby sprzętowe i/miejsce na dysku | Nie jest wymagane | [Lokalny interfejs wiersza poleceń](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Wersja zapoznawcza; wnioskowanie offline po pobraniu modeli, bez pełnej zgodności z chmurowym API |
| | | | | |

Postępuj zgodnie z poniższymi instrukcjami, aby _skonfigurować_ to repozytorium do współpracy z różnymi dostawcami. Zadania wymagające konkretnego dostawcy będą oznaczone jednym z następujących tagów w nazwie pliku:

- `aoai` - wymaga punktu końcowego Azure OpenAI i klucza
- `oai` - wymaga punktu końcowego OpenAI i klucza
- `hf` - wymaga tokenu Hugging Face
- `githubmodels` - prefiks starszej nazwy pliku; te przykłady korzystają z Microsoft Foundry Models. Większość wymaga klucza; samodzielny skrypt z przepisem Python z lekcji 06 obsługuje również Entra ID.

Możesz skonfigurować jednego, żadnego lub wszystkich dostawców. Powiązane zadania po prostu zgłoszą błąd, jeśli zabraknie danych uwierzytelniających.

## Przegląd cyklu życia modelu

Przed wdrożeniem sprawdź, czy wybrany model będzie dostępny przez wymagany okres. **Wycofanie** może uniemożliwić nowym uczestnikom wdrożenie modelu, nawet jeśli istniejące wdrożenia nadal działają; **zakończenie dostępności** uniemożliwia wnioskowanie. Ten przegląd przeprowadzono **11 grudnia 2026 r.** dla okresu nauki kończącego się **11 czerwca 2027 r.**.

Poniższe wybory opierają się na aktualnie opublikowanych informacjach i nie stanowią obietnicy, że dostawcy nie ogłoszą nowych zmian. Harmonogramy Azure i bezpośredniej usługi OpenAI różnią się. Sprawdź dokładną **wersję**, usługę hostującą, region i typ wdrożenia (sposób, w jaki Azure udostępnia model i nalicza za niego opłaty), zamiast polegać wyłącznie na nazwie modelu.

| Przykładowa ścieżka | Wybór lub istniejące ograniczenie | Wynik przeglądu |
| --- | --- | --- |
| Azure/Tekst Foundry, Responses API | `gpt-6-luna`, wersja `2026-09-22` | **Zgodność z cyklem życia przewidzianym przez standardowe zasady; ograniczone testy tekstowe na żywo zakończone powodzeniem.** Jego potwierdzona data ogólnej dostępności to **22 września 2026 r.** a dwunastomiesięczna polityka Azure wyznacza **wynikającą z polityki graniczną datę wycofania: 22 września 2027 r.**. Osobno zaplanowane zakończenie dostępności przypada na **11 marca 2028 r.**, co potwierdzają harmonogram i Models API. Obie daty przypadają po dacie granicznej przeglądu; daty cyklu życia nie potwierdzają poprawności całego laboratorium. Zobacz poniżej zakres testów kontrolnych. |
| Ćwiczenia dotyczące parametru temperature, lekcje 04/06 | `gpt-6-luna` i nowsze, korzystają z Chat Completions | Ustaw `reasoning_effort="none"` i używaj `max_completion_tokens`. Parametry próbkowania pozostają częścią ćwiczenia; nie jest to ogólna zasada dotycząca wszystkich modeli rozumujących. |
| Bezpośrednia usługa OpenAI, tekst, Responses API | `gpt-6-luna` | Aktywna, bez ogłoszonego wyłączenia w sprawdzonym harmonogramie; samo to **nie potwierdza braku wycofania przez sześć miesięcy**. Bezpośrednia usługa OpenAI `gpt-5-mini` zostanie wyłączona **11 grudnia 2026 r.**, w przeciwieństwie do harmonogramu Azure. |
| Osadzenia Azure, w tym lekcja 20 | `text-embedding-3-small`, wersja `1` | Obecnie ogólnie dostępne; planowane zakończenie dostępności **9 lutego 2028 r.** zapewnia wymagany okres wnioskowania dla subskrypcji, które wdrożą model, gdy będą do tego uprawnione. **Nie potwierdzono dostępności dla nowych subskrypcji przez cały okres nauki.** Późniejsza data zakończenia dostępności nie przedłuża dostępu dla nowych klientów. Używaj jednego wdrożenia i zgodnych wymiarów dla dokumentów i zapytań; przy zmianie modelu ponownie utwórz wszystkie zapisane wektory i indeksy. |
| Generowanie obrazów, lekcja 09 | Python/TypeScript: `gpt-image-2.5-flare` za pośrednictwem interfejsu Images API v1 | **Zablokowane w ścisłym okresie obowiązywania cyklu życia; migracja tylko w trybie offline.** Harmonogram Azure podaje wersję `2026-09-09` i wycofanie **9 września 2027 r.**, natomiast dokumentacja API podaje migawkę `2026-09-08`; tych wartości nie można stosować zamiennie. W sprawdzonym regionalnym katalogu zasobu nie znaleziono wpisu Flare. OpenAI bezpośrednio podaje migawkę `gpt-image-2.5-flare-2026-09-08` bez ogłoszonego terminu wyłączenia, ale dla modeli obrazów obowiązuje jedynie minimalny trzymiesięczny okres powiadomienia o wycofaniu. Ścieżka SDK .NET pozostaje niezweryfikowana. |
| Trenowanie SFT, lekcja 18 | Istniejące `gpt-4.1-mini` ćwiczenie | **Zablokowane.** Samodzielne dostrajanie w OpenAI bezpośrednio dla użytkowników zostanie zamknięte **15 grudnia 2026 r.**. Azure podaje, że wycofanie trenowania nastąpi nie wcześniej niż **14 kwietnia 2027 r.** (obecnych klientów) a wycofanie wdrożeń dostrojonych **14 października 2027 r.**; to różne gwarancje. Model przeznaczony wyłącznie do inferencji nie zastępuje SFT. |
| Generowanie w Mistral, lekcja 20 | Istniejące ćwiczenia dotyczące Mistral Small/Large | **Zablokowane.** `mistral-small-2503` jest przestarzały i zostanie wycofany **15 lutego 2027 r.**. `Mistral-Large-3` jest w wersji zapoznawczej i nie opublikowano daty jej wycofania. Sugerowany zamiennik Small korzysta z zarządzanych zasobów obliczeniowych i nie jest zweryfikowanym zamiennikiem typu drop-in. |
| Hostowana inferencja Meta, lekcja 21 | Istniejące oferty Llama 3.3/4 | **Zablokowane.** Te hostowane oferty zostaną wycofane **3 lutego 2027 r.**. Zastąpienie Meta innym dostawcą zmieniłoby cel lekcji. |
| Inne przykłady z hostowanego katalogu | Rodzina Phi-4; osadzenia Cohere v3 | **Nie są alternatywami na ten okres.** Hostowane oferty Phi-4 zostaną wycofane **17 stycznia 2027 r.**; Hostowane oferty osadzeń Cohere v3 zostaną wycofane **15 lutego 2027 r.**. Daty te nie dotyczą wag pobranych lokalnie. |
| Pobrane modele/tokenizery, lekcja 19 i lokalne części lekcji 20/21 | Lokalne wagi i pliki tokenizera | Wycofanie hostowanej oferty nie powoduje wycofania **tych** pobranych plików. Osobno zweryfikuj licencję, sprzęt i lokalne środowisko uruchomieniowe; nie potwierdzamy tutaj dalszej dostępności pobierania. |
| Diagnostyka Foundry Local, lekcja 19 | CLI `0.14.0`, z pamięci podręcznej `Phi-4-mini-instruct-generic-cpu:5` | Żądania tekstowe CLI i OpenAI SDK zwróciły niepuste odpowiedzi. **Zatwierdzenie sześciomiesięcznego wsparcia pozostaje zablokowane:** CLI/REST API jest w wersji zapoznawczej, a dokumentacja dopuszcza zmiany powodujące niezgodność bez powiadomienia. To dowód na to, że ścieżka tekstowa działa obecnie, a nie obietnica dotycząca cyklu życia ani weryfikacja całej lekcji. |

Dla porównania Azure `gpt-5-mini` wersja `2025-08-07` jest obecnie ogólnie dostępna (GA), a jej
zaplanowane wycofanie inferencji przypada na **13 lipca 2027 r.**. Ta data przypada po terminie granicznym,
ale nie określa, kiedy rozpocznie się wycofywanie dostępu dla nowych klientów. OpenAI bezpośrednio
ogłosiło wycofanie `gpt-5-mini` / `gpt-5-mini-2025-08-07` w dniu **11 czerwca 2026 r.**
i podaje termin wyłączenia **11 grudnia 2026 r.**. Żadnego z tych harmonogramów nie można zastąpić
drugim. Dla aktywnych modeli ogólnego przeznaczenia OpenAI obowiązuje minimalny sześciomiesięczny okres powiadomienia o
wycofaniu, z zastrzeżeniem wyjątków związanych z bezpieczeństwem i/zgodnością; nie jest to obietnica,
że wycofanie nie zostanie ogłoszone.

Wstępna kontrola tylko do odczytu nie wykazała żadnych wdrożeń modeli. Po uzyskaniu osobnej zgody
**7 żądań tekstowych i 4 żądania dotyczące osadzeń zakończyły się powodzeniem** w ograniczonych testach na żywo z użyciem tymczasowych wdrożeń
Azure `gpt-6-luna` i `text-embedding-3-small` . Test **podstawowy** to
niewielki, ograniczony czasowo test wybranych zachowań, a nie pełne uruchomienie lekcji. Oba
tymczasowe wdrożenia usunięto po testach.

Testy te obejmowały przepis na lekcję 06 niewymagający klucza, wybrane funkcje pomocnicze z lekcji 04, porównanie osadzeń z lekcji 08 oraz krótkie
sondy interfejsu API funkcji czatu./sondy interfejsu API funkcji czatu.
Nie **weryfikują** wszystkich ścieżek w przykładzie, całych notesów, przykładów TypeScript ani całego kursu. Testy funkcji pomocniczych w notesach korzystały z klienta Entra ID
dostarczonego przez program uruchamiający testy, a nie z komórek konfiguracji opartych na kluczu. Konfiguracje
oparte na kluczach pozostają niezgodne z zasobami, w których klucze API są wyłączone, o ile nie zostaną osobno
dostosowane. Podczas udostępniania
wyników nie ujawniaj prawdziwych informacji o koncie, zasobie ani punkcie końcowym.
Wyniki.

Korzystaj łącznie z [harmonogramu wycofywania Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [zasad cyklu życia](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)oraz [bezpośrednich informacji OpenAI o wycofaniu](https://developers.openai.com/api/docs/deprecations) . Standardowe zasady Azure przewidują rozpoczęcie wycofywania po 12 miesiącach i wyłączenie po 18 miesiącach, z wyjątkami zależnymi od wydawcy. Nie obliczaj dokładnej daty rozpoczęcia wycofywania na podstawie ciągu wersji modelu ani nie zakładaj, że przedłużony termin wyłączenia przedłuża dostęp dla nowych klientów.

W przypadku Azure Luna [oficjalne ogłoszenie o uruchomieniu wersji GA](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) określa datę **22 września 2026 r.** niezależnie od ciągu wersji. Dodanie dwunastu miesięcy przewidzianych w zasadach daje datę **22 września 2027 r.**. Jest to granica wynikająca z zasad, a nie odrębnie opublikowana data wycofania konkretnego modelu. Zaplanowaną datę wycofania **11 marca 2028 r.** traktuj osobno, nie przeliczaj jej ponownie. Zobowiązania wynikające ze standardowych zasad stanowią wystarczającą podstawę planowania na potrzeby tego przeglądu; nie znoszą ograniczeń regionalnej dostępności ani wyjątkowych wycofań z przyczyn bezpieczeństwa.

Azure definiuje obecnego klienta na poziomie **subskrypcji i dokładnej wersji modelu** : ta subskrypcja musi wcześniej wdrożyć daną wersję. Nowa subskrypcja w tej samej dzierżawie nie dziedziczy dostępu. Ma to znaczenie w przypadku osadzeń: wdrożenie obecnie kwalifikującej się wersji umożliwia dalsze korzystanie z niej do zaplanowanej daty wycofania, ale nie określa, kiedy nowa subskrypcja przyszłego uczestnika kursu będzie mogła po raz pierwszy ją wdrożyć.

• **Sprawdź wdrożenie**: Sprawdź `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` oraz jednostkę SKU każdego modelu w `deprecationDate` interfejsie [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Mapowanie interfejsu API w pełnych zasadach cyklu życia](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) jawnie definiuje `GenerallyAvailable` jako GA, `Deprecating` jako przestarzały, ale nadal obsługujący obecnych klientów, a `Deprecated` jako wycofany. Interpretuj status i daty łącznie: `deprecation.inference` to graniczna data wycofania inferencji, a nie początek wycofywania dostępu dla nowych klientów. Porównaj ją z aktualnym harmonogramem i odróżniaj opublikowane daty, granice wynikające z zasad oraz nierozstrzygnięte daty.
• **Sprawdź żądanie**: Potwierdź [obsługę Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametrów rozumowania i próbkowania](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)oraz [wskazówki dotyczące migracji GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). W naszych krótkich przykładach z limitem tokenów wyłączamy rozumowanie, aby niewielki budżet pozwalał wygenerować widoczny tekst. Nie zastępuj `max_tokens` przez `max_output_tokens`.
• **Przetestuj mały przykład**: Przed przeprowadzeniem całej lekcji sprawdź na własnym wdrożeniu reprezentatywne prompty, wywołania funkcji, embeddingi i wyniki generowania obrazów. Testy lokalnej składni lub testy z atrapami żądań nie potwierdzają dostępności usługi, jakości odpowiedzi ani kosztów. Według [karty modelu GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) jest to opcja zapewniająca korzystny stosunek kosztów do możliwości; sprawdź rzeczywiste ceny i limity swojego dostawcy.
• **Chroń poufność konfiguracji**: Umieszczaj prawdziwe klucze i adresy endpointów wyłącznie w ignorowanym pliku `.env`. W kodzie źródłowym, zrzutach ekranu i wynikach notatnika udostępniaj wartości zastępcze. Przed każdym uruchomieniem kursu ponownie sprawdź daty wycofania i monitoruj komunikaty dostawcy.

## Utwórz `.env` plik

Zakładamy, że zapoznano się już z powyższymi wskazówkami, zarejestrowano u odpowiedniego dostawcy i uzyskano wymagane dane uwierzytelniające (API_KEY lub token). W przypadku Azure OpenAI zakładamy również, że masz prawidłowe wdrożenie usługi Azure OpenAI (punktu końcowego) z wdrożonym co najmniej jednym modelem GPT do uzupełniania czatu.

Następnym krokiem jest skonfigurowanie **lokalnych zmiennych środowiskowych** w następujący sposób:

1. Poszukaj w folderze głównym pliku `.env.copy` który powinien zawierać mniej więcej:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Skopiuj ten plik do `.env` za pomocą poniższego polecenia. Ten plik jest _objęty regułą gitignore_, co pomaga chronić poufne dane.

   ```bash
   cp .env.copy .env
   ```

3. Uzupełnij wartości (zastępując symbole zastępcze po prawej stronie pliku `=`) zgodnie z opisem w następnej sekcji.

4. (Opcja) Jeśli korzystasz z GitHub Codespaces, możesz zapisać zmienne środowiskowe jako _sekrety Codespaces_ powiązane z tym repozytorium. W takim przypadku nie trzeba konfigurować lokalnego pliku .env. **Pamiętaj jednak, że ta opcja działa tylko w GitHub Codespaces.** Jeśli zamiast tego korzystasz z Docker Desktop, nadal musisz skonfigurować plik .env.

## Uzupełnianie pliku `.env` pliku

Przyjrzyjmy się pokrótce nazwom zmiennych, aby zrozumieć, do czego służą:

| Zmienna  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To token dostępu użytkownika skonfigurowany w profilu |
| OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z usługi w przypadku punktów końcowych innych niż Azure OpenAI |
| OPENAI_IMAGE_MODEL | Opcjonalne zastąpienie migawki obrazu w bezpośrednim skrypcie OpenAI; jego cykl życia należy sprawdzić oddzielnie od Azure |
| AZURE_OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z tej usługi |
| AZURE_OPENAI_ENDPOINT | To wdrożony punkt końcowy zasobu Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To wdrożenie modelu _generowania tekstu_ punktu końcowego |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To wdrożenie modelu _wektorów osadzeń tekstu_ punktu końcowego |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | To osobna nazwa wdrożenia _generowania obrazów_ używana w lekcji 09 |
| AZURE_INFERENCE_ENDPOINT | To podstawowy punkt końcowy zasobu Microsoft Foundry (np. `https://<resource-name>.services.ai.azure.com`), używany w przypadku modeli Microsoft Foundry. Przykłady dołączają do niego `/openai/v1/` tę wartość |
| AZURE_INFERENCE_CREDENTIAL | Klucz API zasobu dla przykładów Microsoft Foundry uwierzytelnianych kluczem, tylko tam, gdzie jest to dozwolone |
| AZURE_INFERENCE_AUTH | Tylko samodzielny przykład w Pythonie z lekcji 06 odczytuje ten opcjonalny przełącznik: `key` (domyślnie) lub `entra`. Nie zmienia on innych notesów ani aplikacji. |
| AZURE_INFERENCE_CHAT_MODEL | Nazwa wdrożenia używana w ćwiczeniach dotyczących temperatury oraz w samodzielnym skrypcie z przepisu z lekcji 06, z użyciem `gpt-6-luna` przy wyłączonym rozumowaniu |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nazwa wdrożenia wektorów osadzeń z lekcji 20; używaj tego samego modelu dla dokumentów i zapytań |
| | |

Uwaga: zmienne wdrożenia Azure OpenAI rozdzielają modele tekstowe, modele wektorów osadzeń i modele obrazów. Podczas ich konfigurowania postępuj zgodnie z wymaganiami danego zadania dotyczącymi modelu i jego cyklu życia; wdrożenie tekstowe nie może generować obrazów.

## Konfigurowanie Azure OpenAI: z poziomu portalu

> **Uwaga:** Azure OpenAI Service jest teraz częścią [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Zasoby i wdrożenia nadal są widoczne w Azure Portal, ale codzienne zarządzanie modelami (wdrożeniami, środowiskiem testowym i monitorowaniem) odbywa się teraz w portalu Foundry, a nie w dawnej samodzielnej aplikacji „Azure OpenAI Studio”.

Wartości punktu końcowego i klucza Azure OpenAI znajdziesz w [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) zacznijmy więc od niego.

1. Przejdź do [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknij **Klucze i punkt końcowy** na pasku bocznym (po lewej stronie).
1. Kliknij **Pokaż klucze** — powinny być widoczne: KEY 1, KEY 2 i Endpoint.
1. Użyj wartości KEY 1 dla AZURE_OPENAI_API_KEY
1. Użyj wartości Endpoint dla AZURE_OPENAI_ENDPOINT

Następnie potrzebujemy punktów końcowych konkretnych wdrożonych modeli.

1. Kliknij **Wdrożenia modeli** na pasku bocznym (po lewej stronie) dla zasobu Azure OpenAI.
1. Na stronie docelowej kliknij **Przejdź do portalu Microsoft Foundry** (lub **Zarządzaj wdrożeniami**, w zależności od typu zasobu)

Spowoduje to przejście do portalu Microsoft Foundry, w którym znajdziemy pozostałe wartości opisane poniżej.

## Konfigurowanie Azure OpenAI: z poziomu portalu Microsoft Foundry

1. Przejdź do [portalu Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **dla swojego zasobu** zgodnie z opisem powyżej.
1. Kliknij kartę **Wdrożenia** na karcie (na lewym pasku bocznym) aby wyświetlić obecnie wdrożone modele.
1. Jeśli wybrany model nie został wdrożony, użyj opcji **Wdróż model** aby wdrożyć go z [katalogu modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrzebujesz modelu _generowania tekstu_ — użyj **gpt-6-luna**, w wersji **2026-09-22**, po wykonaniu powyższych kontroli cyklu życia.
1. Potrzebujesz modelu _wektorów osadzeń tekstu_ — zalecamy **text-embedding-3-small**

Teraz zaktualizuj zmienne środowiskowe, aby odzwierciedlały używaną _nazwę wdrożenia_ . Zazwyczaj będzie ona taka sama jak nazwa modelu, chyba że jawnie ją zmieniono. Na przykład może to wyglądać tak:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po zakończeniu nie zapomnij zapisać pliku .env**. Możesz teraz zamknąć plik i wrócić do instrukcji uruchamiania notesu.

## Konfigurowanie OpenAI: z poziomu profilu

Klucz API OpenAI znajdziesz na swoim [koncie OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jeśli go nie masz, możesz założyć konto i utworzyć klucz API. Po uzyskaniu klucza możesz użyć go do uzupełnienia `OPENAI_API_KEY` zmiennej w `.env` pliku.

## Konfigurowanie Hugging Face: z poziomu profilu

Token Hugging Face znajdziesz w swoim profilu w sekcji [Tokeny dostępu](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nie publikuj go ani nie udostępniaj publicznie. Zamiast tego utwórz nowy token na potrzeby tego projektu i skopiuj go do `.env` pliku, do zmiennej `HUGGING_FACE_API_KEY` . _Uwaga:_ Technicznie rzecz biorąc, nie jest to klucz API, ale służy do uwierzytelniania, dlatego dla zachowania spójności stosujemy tę konwencję nazewnictwa.

## Konfigurowanie modeli Microsoft Foundry: z poziomu portalu

> **Uwaga:** Microsoft Foundry Models oferuje katalog modeli wielu dostawców. Korzystanie z niego nie musi być bezpłatne: sprawdź rozliczenia subskrypcji, ceny modeli i limity. Istniejące przykłady kursowe korzystają ze standardowego pakietu OpenAI SDK za pośrednictwem `/openai/v1/` punktu końcowego zasobu.

1. Przejdź do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i utwórz (lub otwórz) projekt Foundry.
1. Przejrzyj [katalog modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i wdróż `gpt-6-luna` wersję `2026-09-22` w obsługiwanym regionie i typie wdrożenia.
1. Skopiuj **bazowy adres URL zasobu** dla `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, bez `/models` ani `/api/projects/...`.
1. W przypadku przykładu uwierzytelnianego kluczem uzyskaj klucz zasobu tylko wtedy, gdy Twoja organizacja zezwala na lokalne uwierzytelnianie/kluczem, i ustaw `AZURE_INFERENCE_CREDENTIAL`. Jeśli klucze są wyłączone, użyj poniższego przykładu bez klucza, zamiast zmieniać ustawienia zabezpieczeń zasobu. Przykłady dołączają `/openai/v1/`; każdy model nadal wymaga własnego wdrożenia i sprawdzenia zgodności.

### Lekcja 06: generowanie tekstu bez klucza

Samodzielny przykład z przepisem [obsługuje](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
Microsoft Entra ID **, które używa tożsamości zalogowanego użytkownika zamiast**, zapisanego klucza modelu. Dzięki temu ćwiczenie z przepisem można wykonać na zasobie, w którym klucze
są wyłączone. Inne
przykłady nadal wymagają udokumentowanych kluczy; `githubmodels-*` ten przełącznik nie przenosi ich automatycznie na inną metodę.
Użyj tożsamości z uprawnieniem do wywoływania modelu, na przykład

Cognitive Services **OpenAI User
w odpowiednim zakresie zasobu, i postępuj zgodnie z** przykładem żądania bez klucza
[.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Zaloguj się za pomocą `az login` w razie potrzeby i wybierz subskrypcję. Administrator
musi rozwiązać wszelkie problemy z brakującymi uprawnieniami; ten przykład nie tworzy ról, zasobów ani
wdrożeń.

W ignorowanym przez Git repozytorium pliku `.env`ustaw:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Pierwsza wartość wybiera metodę uwierzytelniania. Druga to adres zasobu, a nie
adres projektu. Trzecia to nazwa **istniejącego wdrożenia**, , która może się różnić
od nazwy modelu w katalogu. `AZURE_INFERENCE_CREDENTIAL` jest ignorowana w trybie Entra.

Utwórz osobne środowisko Python z lekcji 06, opisane w przewodniku konfiguracji lokalnej,
a następnie uruchom te polecenia z katalogu głównego repozytorium:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Przykład używa `AzureCliCredential` oraz dostawcy tokenu z możliwością odświeżania dla zakresu
`https://cognitiveservices.azure.com/.default` . Wysyła jedno rozliczane żądanie
Responses z ograniczonym budżetem generowanych tokenów. Zachowaj domyślną konfigurację opartą na kluczu, jeśli korzystasz z istniejącego, dozwolonego klucza. Nieprawidłowe metody uwierzytelniania kończą się jawnym błędem
zamiast przełączać się na inną tożsamość.
Lekcja 17: konfiguracja agenta bez klucza

### Lekcja 17

[korzysta z](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) punktu końcowego projektu **,
a nie z bazowego adresu URL zasobu podanego powyżej. Wymaga Python 3.12+**, lub SDK .NET 8 (albo
, wdrożenia modelu oraz tożsamości Entra z rolą)Foundry User **— wcześniej** Azure AI User
(— w **odpowiednim zakresie. Utworzenie zasobu i wdrożenia**) wymaga dodatkowych uprawnień.
Skorzystaj z/przewodnika szybkiego uruchamiania zasobu Foundry
. [Uruchom](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, wybierz subskrypcję, a następnie skopiuj wartość Lesson 17 dla `az login`do
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) w katalogu tej lekcji: `.env` Zainstaluj przypięte zależności lekcji zamiast dodawać Agent Framework do

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

wspólnego środowiska kursowego. Przykłady używają
w Pythonie oraz `AzureCliCredential` w .NET. W przypadku wdrożonych aplikacji jawnie skonfiguruj zarządzaną
`DefaultAzureCredential` tożsamość. Klucz API modelu ani poświadczenia GitHub nie są potrzebne.
Tryb offline

## Dostawcy lokalni / Wnioskowanie na urządzeniu oznacza, że model przetwarza prompt na Twoim komputerze, zamiast

wysyłać go do zasobu w chmurze. Może to być przydatne przy eksperymentowaniu z małymi
modelami językowymi, ale zainstalowanie lokalnego środowiska uruchomieniowego nie sprawia, że każde zadanie kursowe
staje się z nim zgodne.
Zacznij od

diagnostyki tekstowej z lekcji 19 [na swoim komputerze. Foundry Local wymaga dostępu do Internetu w celu pobrania początkowych modeli i](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
dostawców wykonawczych. Jego
interfejs wiersza poleceń [oraz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [nadal są w wersji zapoznawczej; nie określono sześciomiesięcznego okresu wsparcia.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Cel kursu

| Status Foundry Local w tym przeglądzie | Podstawowe generowanie tekstu i prosty prompt |
| --- | --- |
| Diagnostyka tekstowa z użyciem buforowanego Phi przeszła pomyślnie przez CLI i OpenAI Chat Completions; opcjonalna ścieżka w wersji zapoznawczej. | Porównania temperatury w lekcjach 04 |
| Pojedyncza lokalna odpowiedź nie jest ćwiczeniem porównawczym ani walidacją jakości modelu. Ścieżka próbkowania GPT-6 w chmurze pozostaje odrębna./06 | Wektory osadzeń i RAG w lekcjach 07 |
| Niezweryfikowane lokalnie. Sprawdź rzeczywisty model wektorów osadzeń i wygeneruj ponownie wszystkie zapisane wektory; obsługa generowania tekstu nie wystarczy./08/15/20 | Generowanie obrazów |
| i edycja w lekcji 09/Nie zweryfikowano równoważnego lokalnego laboratorium generowania obrazów. Obraz wejściowy dla modelu wizyjnego to nie to samo co wygenerowanie obrazu. | Narzędzia funkcyjne i hostowani agenci w lekcjach 11 |
| Niezweryfikowane lokalnie. Flaga w katalogu/17 | nie dowodzi, że wywołania narzędzi działają. W tym przeglądzie `supportsToolCalling` miał tę flagę, ale Foundry Local zwrócił błąd serwera, gdy żądanie zawierało narzędzie funkcyjne. Nie zaliczył testu lokalnej pętli narzędzi, hostowanej usługi ani zarządzania stanem. `mistral-nemo-12b-instruct-generic-cpu:1` SFT w lekcji 18 |
| Nie jest dostępne w lokalnej diagnostyce tekstowej; nie zastępuj trenowania wnioskowaniem. | Generowanie za pomocą Mistral w lekcji 20 |
| Pobrany | wariant `mistral-nemo-12b-instruct-generic-cpu:1` o wielkości około 7 GB (odpowiedział na jeden krótki prompt i jedno polecenie tłumaczenia na hiszpański. Żądanie użycia narzędzia funkcyjnego nie powiodło się. Te testy nie potwierdzają przydatności do ćwiczenia porównawczego Large) Small ani ćwiczenia RAG./Narzędzia Meta |
| i wizja w lekcji 21/W sprawdzonym lokalnym katalogu nie znaleziono wpisu Meta | Llama. Nie deklarujemy dostępności zamiennika w Foundry Local./Ollama |

[to osobne lokalne](https://ollama.com/?WT.mc_id=academic-105485-koreyst) środowisko uruchomieniowe omawiane w lekcji 19. Obsługiwane modele i ich cykl życia wymagają własnych
kontroli; nie jest to automatycznie zatwierdzona alternatywa dla laboratoriów Foundry, do których dostęp jest zablokowany.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->