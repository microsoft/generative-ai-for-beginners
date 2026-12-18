# Wybór i konfiguracja dostawcy LLM 🔑

Zadania **można** również skonfigurować tak, aby korzystały z jednego lub większej liczby wdrożeń dużych modeli językowych (LLM) za pośrednictwem obsługiwanego dostawcy usług, takiego jak OpenAI, Azure lub Hugging Face. Dostawcy ci udostępniają _hostowany punkt końcowy_ (API) do którego możemy programowo uzyskać dostęp, używając odpowiednich danych uwierzytelniających (klucza API lub tokenu). W tym kursie omawiamy następujących dostawców:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) z różnymi modelami, w tym podstawową serią GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) dla modeli OpenAI, z naciskiem na zastosowania korporacyjne
 - [Modele Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dla modeli OpenAI, Meta, Mistral, Cohere, Microsoft i innych, z uwierzytelnianiem Microsoft Entra ID lub kluczem API zasobu, jeśli obsługuje je dany punkt końcowy
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) dla modeli open source i serwerów wnioskowania
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) lub [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jeśli wolisz uruchamiać modele całkowicie lokalnie na swoim urządzeniu, bez konieczności wykupienia subskrypcji chmurowej

**Do tych ćwiczeń musisz użyć własnych kont**. Zadania są opcjonalne, więc możesz skonfigurować jednego, wszystkich lub żadnego z dostawców, zależnie od swoich zainteresowań. Wskazówki dotyczące rejestracji:

| Rejestracja | Koszt | Klucz API | Plac zabaw | Uwagi |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cennik](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na podstawie projektów](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kodu, w przeglądarce](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostępnych jest wiele modeli |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cennik](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Szybki start z SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Szybki start w Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [O dostęp należy wystąpić z wyprzedzeniem](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cennik](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Konfiguracja projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Wymagana subskrypcja Azure; sprawdź opłaty za/użycie modeli, dostępność wersji próbnej i limity |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cennik](https://huggingface.co/pricing) | [Tokeny dostępu](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat udostępnia ograniczoną liczbę modeli](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Bezpłatnie (działa na Twoim urządzeniu) | Nie jest wymagany | [Lokalny interfejs wiersza poleceń/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Całkowicie lokalnie, punkt końcowy zgodny z OpenAI |
| | | | | |

Postępuj zgodnie z poniższymi instrukcjami, aby _skonfigurować_ to repozytorium do pracy z różnymi dostawcami. Zadania wymagające określonego dostawcy będą oznaczone jednym z następujących tagów w nazwie pliku:

- `aoai` - wymaga punktu końcowego i klucza Azure OpenAI
- `oai` - wymaga punktu końcowego i klucza OpenAI
- `hf` - wymaga tokenu Hugging Face
- `githubmodels` - prefiks ze starszej nazwy pliku; te przeniesione przykłady wymagają punktu końcowego i klucza Microsoft Foundry Models

Możesz skonfigurować jednego, żadnego lub wszystkich dostawców. Powiązane zadania po prostu zgłoszą błąd, jeśli zabraknie danych uwierzytelniających.

## Utwórz `.env` plik

Zakładamy, że przeczytałeś już powyższe wskazówki, zarejestrowałeś się u odpowiedniego dostawcy i uzyskałeś wymagane dane uwierzytelniające (API_KEY lub token). W przypadku Azure OpenAI zakładamy również, że masz prawidłowe wdrożenie usługi Azure OpenAI (punkt końcowy) z wdrożonym co najmniej jednym modelem GPT do uzupełniania czatu.

Następnym krokiem jest skonfigurowanie **lokalnych zmiennych środowiskowych** w następujący sposób:

1. W folderze głównym znajdź `.env.copy` plik, który powinien mieć zawartość podobną do poniższej:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Skopiuj ten plik do `.env` za pomocą poniższego polecenia. Ten plik jest _wykluczony przez gitignore_, co pozwala chronić sekrety.

   ```bash
   cp .env.copy .env
   ```

3. Uzupełnij wartości (zastępując symbole zastępcze po prawej stronie `=`) zgodnie z opisem w następnej sekcji.

4. (Opcja) Jeśli korzystasz z GitHub Codespaces, możesz zapisać zmienne środowiskowe jako _sekrety Codespaces_ powiązane z tym repozytorium. W takim przypadku nie musisz konfigurować lokalnego pliku .env. **Pamiętaj jednak, że ta opcja działa tylko w GitHub Codespaces.** Jeśli zamiast tego korzystasz z Docker Desktop, nadal musisz skonfigurować plik .env.

## Uzupełnij `.env` plik

Przyjrzyjmy się krótko nazwom zmiennych, aby zrozumieć, co oznaczają:

| Zmienna  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To token dostępu użytkownika skonfigurowany w Twoim profilu |
| OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z usługi dla punktów końcowych OpenAI innych niż Azure |
| AZURE_OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z tej usługi |
| AZURE_OPENAI_ENDPOINT | To wdrożony punkt końcowy zasobu Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To _generowania tekstu_ punkt końcowy wdrożenia modelu |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To _osadzania tekstu_ punkt końcowy wdrożenia modelu |
| AZURE_INFERENCE_ENDPOINT | To podstawowy punkt końcowy Twojego zasobu Microsoft Foundry (np. `https://<resource-name>.services.ai.azure.com`), używany przez Microsoft Foundry Models. Przykłady dołączają do niego `/openai/v1/` na końcu |
| AZURE_INFERENCE_CREDENTIAL | To klucz API Twojego projektu Microsoft Foundry |
| | |

Uwaga: Dwie ostatnie zmienne Azure OpenAI wskazują domyślny model do uzupełniania czatu (generowania tekstu) i wyszukiwania wektorowego (osadzeń) odpowiednio. Instrukcje dotyczące ich ustawienia zostaną podane w odpowiednich zadaniach.

## Konfiguracja Azure OpenAI: z poziomu portalu

> **Uwaga:** Azure OpenAI Service jest teraz częścią [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Zasoby i wdrożenia nadal są widoczne w Azure Portal, ale codzienne zarządzanie modelami (wdrożenia, plac zabaw i monitorowanie) odbywa się teraz w portalu Foundry, a nie w dawnym, samodzielnym „Azure OpenAI Studio”.

Wartości punktu końcowego i klucza Azure OpenAI znajdziesz w [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) więc zacznijmy właśnie tam.

1. Przejdź do [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknij **Keys and Endpoint** na pasku bocznym (po lewej stronie).
1. Kliknij **Show Keys** — powinny być widoczne następujące pozycje: KEY 1, KEY 2 i Endpoint.
1. Użyj wartości KEY 1 dla AZURE_OPENAI_API_KEY
1. Użyj wartości Endpoint dla AZURE_OPENAI_ENDPOINT

Następnie potrzebujemy punktów końcowych konkretnych wdrożonych modeli.

1. Kliknij **Model deployments** na pasku bocznym (po lewej stronie) dla zasobu Azure OpenAI.
1. Na stronie docelowej kliknij **Go to Microsoft Foundry portal** (lub **Manage Deployments**, w zależności od typu zasobu)

Spowoduje to przejście do portalu Microsoft Foundry, w którym znajdziemy pozostałe wartości opisane poniżej.

## Konfiguracja Azure OpenAI: z poziomu portalu Microsoft Foundry

1. Przejdź do [portalu Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ze strony swojego zasobu** zgodnie z powyższym opisem.
1. Kliknij kartę **Deployments** na karcie (paska bocznego po lewej stronie) aby wyświetlić aktualnie wdrożone modele.
1. Jeśli wybrany model nie został wdrożony, użyj opcji **Deploy model** aby wdrożyć go z [katalogu modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrzebny będzie model do _generowania tekstu_ — polecamy: **gpt-5-mini**
1. Potrzebny będzie model do _osadzania tekstu_ — polecamy **text-embedding-3-small**

Teraz zaktualizuj zmienne środowiskowe, aby wskazywały używaną _nazwę wdrożenia_ . Zazwyczaj będzie ona taka sama jak nazwa modelu, chyba że została jawnie zmieniona. Na przykład może to wyglądać tak:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po zakończeniu pamiętaj o zapisaniu pliku .env**. Możesz teraz zamknąć plik i wrócić do instrukcji uruchamiania notesu.

## Konfiguracja OpenAI: z poziomu profilu

Klucz API OpenAI znajdziesz na swoim [koncie OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jeśli go nie masz, możesz założyć konto i utworzyć klucz API. Gdy już go uzyskasz, użyj go do uzupełnienia zmiennej `OPENAI_API_KEY` w `.env` pliku.

## Konfiguracja Hugging Face: z poziomu profilu

Token Hugging Face znajdziesz w swoim profilu w sekcji [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nie publikuj go ani nie udostępniaj publicznie. Zamiast tego utwórz nowy token na potrzeby tego projektu i skopiuj go do `.env` pliku, w zmiennej `HUGGING_FACE_API_KEY` . _Uwaga:_ Technicznie rzecz biorąc, nie jest to klucz API, ale służy do uwierzytelniania, dlatego dla zachowania spójności pozostawiamy tę konwencję nazewnictwa.

## Konfiguracja Microsoft Foundry Models: z poziomu portalu

> **Uwaga:** Microsoft Foundry Models udostępnia katalog modeli wielu dostawców. Korzystanie z nich niekoniecznie jest bezpłatne: sprawdź rozliczenia subskrypcji, ceny modeli i limity. Istniejące przykłady w kursie korzystają ze standardowego SDK OpenAI, używając punktu końcowego zasobu `/openai/v1/` .

1. Przejdź do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i utwórz (lub otwórz) projekt Foundry.
1. Przejrzyj [katalog modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i wdroż model, na przykład `gpt-5-mini`.
1. Na stronie **Overview** projektu skopiuj **punkt końcowy** i **klucz API**.
1. Użyj wartości klucza dla `AZURE_INFERENCE_CREDENTIAL` a podstawowego adresu URL zasobu dla `AZURE_INFERENCE_ENDPOINT` w swoim `.env` pliku — po prostu `https://<resource-name>.services.ai.azure.com`, bez żadnego `/models` ani `/api/projects/...` sufiksu. Przykłady dopisują do niego `/openai/v1/` i korzystają z `openai` SDK, więc ten sam punkt końcowy działa w przypadku modeli OpenAI (np. `gpt-5-mini`) oraz innych modeli z katalogu (np. `Llama-3.3-70B-Instruct`).

### Lekcja 17: konfiguracja agenta bez klucza

[Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) korzysta z **projektowego
punktu końcowego**, zamiast opisanego powyżej podstawowego adresu URL zasobu. Wymaga Python 3.12+ (lub SDK .NET 8
SDK), wdrożenia modelu i tożsamości Entra z przypisaną rolą **Foundry User** rola
(wcześniej **Azure AI User**) w odpowiednim
zakresie. Utworzenie zasobu i/wdrożenia wymaga dodatkowych uprawnień.
Skorzystaj z [szybkiego startu zasobu Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Uruchom `az login`, wybierz subskrypcję, a następnie skopiuj wartość dla lekcji 17 do
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` katalogu tej lekcji:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Zainstaluj przypięte zależności tej lekcji zamiast dodawać Agent Framework do środowiska
dla całego kursu. Przykłady korzystają z `AzureCliCredential` w Pythonie i
`DefaultAzureCredential` w .NET. W przypadku wdrożonych aplikacji jawnie skonfiguruj tożsamość zarządzaną. Klucz API modelu ani poświadczenia GitHub nie są potrzebne.
Tożsamość

## Dostawcy lokalni / offline

Jeśli wolisz w ogóle nie korzystać z subskrypcji chmurowej, możesz uruchamiać zgodne modele otwarte bezpośrednio na swoim urządzeniu:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — środowisko uruchomieniowe firmy Microsoft działające na urządzeniu. Automatycznie wybiera najlepszy procesor wykonawczy (NPU, GPU lub CPU) i udostępnia punkt końcowy zgodny z OpenAI, dzięki czemu możesz ponownie wykorzystać większość przykładowego kodu z tego kursu, wprowadzając minimalne zmiany. Zobacz [dokumentację Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) aby rozpocząć, lub zainstaluj `winget install Microsoft.FoundryLocal` (w systemie Windows) / `brew install microsoft/foundrylocal/foundrylocal` (w systemie macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — popularna alternatywa do lokalnego uruchamiania modeli otwartych, takich jak Llama, Phi, Mistral i Gemma.

Zobacz [Lekcja 19: Tworzenie aplikacji z SLM-ami](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) aby znaleźć praktyczne przykłady korzystające z obu opcji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->