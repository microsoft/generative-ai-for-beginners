# Wybór i konfiguracja dostawcy LLM 🔑

Zadania **można** również skonfigurować do pracy z co najmniej jednym wdrożeniem dużego modelu językowego (LLM) za pośrednictwem obsługiwanego dostawcy usług, takiego jak OpenAI, Azure lub Hugging Face. Dostawcy ci udostępniają _hostowany punkt końcowy_ (API) do którego możemy uzyskać dostęp programowo przy użyciu odpowiednich danych uwierzytelniających (klucza API lub tokenu). W tym kursie omawiamy następujących dostawców:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) oferuje różnorodne modele, w tym podstawową serię GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) oferuje modele OpenAI z naciskiem na gotowość do zastosowań korporacyjnych
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) oferuje modele OpenAI, Meta, Mistral, Cohere, Microsoft i innych dostawców, z uwierzytelnianiem za pomocą Microsoft Entra ID lub klucza API zasobu, zależnie od obsługi punktu końcowego
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) oferuje modele open source i serwer inferencyjny
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) lub [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jeśli wolisz uruchamiać modele całkowicie offline na własnym urządzeniu, bez konieczności korzystania z subskrypcji chmurowej

**Do tych ćwiczeń musisz używać własnych kont**. Zadania są opcjonalne, więc możesz skonfigurować jednego, wszystkich lub żadnego dostawcę, zależnie od swoich zainteresowań. Kilka wskazówek dotyczących rejestracji:

| Rejestracja | Koszt | Klucz API | Środowisko testowe | Uwagi |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cennik](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Według projektu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kodu, w przeglądarce](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostępnych wiele modeli |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cennik](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Szybki start z SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Szybki start ze Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Wymagane wcześniejsze zgłoszenie dostępu](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cennik](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Konfiguracja projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Środowisko testowe Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Wymagana subskrypcja Azure; sprawdź opłaty za model/narzędzia, uprawnienia do wersji próbnej i limity |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cennik](https://huggingface.co/pricing) | [Tokeny dostępu](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat oferuje ograniczoną liczbę modeli](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Bezpłatnie (działa na Twoim urządzeniu) | Niewymagany | [Lokalny interfejs CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | W pełni offline, punkt końcowy zgodny z OpenAI |
| | | | | |

Postępuj zgodnie z poniższymi instrukcjami, aby _skonfigurować_ to repozytorium do pracy z różnymi dostawcami. Zadania wymagające konkretnego dostawcy będą zawierać jeden z poniższych znaczników w nazwie pliku:

- `aoai` - wymaga punktu końcowego i klucza Azure OpenAI
- `oai` - wymaga punktu końcowego i klucza OpenAI
- `hf` - wymaga tokenu Hugging Face
- `githubmodels` - starszy prefiks nazwy pliku; te przeniesione przykłady wymagają punktu końcowego i klucza Microsoft Foundry Models

Możesz skonfigurować jednego, żadnego lub wszystkich dostawców. W powiązanych zadaniach przy braku danych uwierzytelniających po prostu wystąpi błąd.

## Utwórz `.env` plik

Zakładamy, że zapoznano się już z powyższymi wskazówkami, zarejestrowano się u odpowiedniego dostawcy i uzyskano wymagane dane uwierzytelniające (API_KEY lub token). W przypadku Azure OpenAI zakładamy również, że masz prawidłowe wdrożenie usługi Azure OpenAI (punkt końcowy) z co najmniej jednym wdrożonym modelem GPT do generowania odpowiedzi w czacie.

Następnym krokiem jest skonfigurowanie **lokalnych zmiennych środowiskowych** w następujący sposób:

1. Poszukaj w folderze głównym `.env.copy` pliku, którego zawartość powinna wyglądać tak:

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

2. Skopiuj ten plik do `.env` za pomocą poniższego polecenia. Ten plik jest _wykluczony przez gitignore_, co chroni dane poufne.

   ```bash
   cp .env.copy .env
   ```

3. Uzupełnij wartości (zastąp wartości zastępcze po prawej stronie `=`) zgodnie z opisem w następnej sekcji.

4. (Opcjonalnie) Jeśli używasz GitHub Codespaces, możesz zapisać zmienne środowiskowe jako _sekrety Codespaces_ powiązane z tym repozytorium. W takim przypadku nie musisz konfigurować lokalnego pliku .env. **Pamiętaj jednak, że ta opcja działa tylko w GitHub Codespaces.** Jeśli korzystasz z Docker Desktop, nadal musisz skonfigurować plik .env.

## Uzupełnij `.env` plik

Przyjrzyjmy się pokrótce nazwom zmiennych, aby zrozumieć, co oznaczają:

| Zmienna  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To token dostępu użytkownika skonfigurowany w Twoim profilu |
| OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z usługi za pośrednictwem punktów końcowych OpenAI poza Azure |
| AZURE_OPENAI_API_KEY | To klucz autoryzacyjny umożliwiający korzystanie z tej usługi |
| AZURE_OPENAI_ENDPOINT | To punkt końcowy wdrożonego zasobu Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To punkt końcowy wdrożenia modelu _generowania tekstu_ w usłudze |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To punkt końcowy wdrożenia modelu _embeddingów tekstu_ w usłudze |
| AZURE_INFERENCE_ENDPOINT | To bazowy punkt końcowy zasobu Microsoft Foundry (np. `https://<resource-name>.services.ai.azure.com`), używany przez Microsoft Foundry Models. Przykłady dołączają `/openai/v1/` do niego |
| AZURE_INFERENCE_CREDENTIAL | To klucz API projektu Microsoft Foundry |
| | |

Uwaga: Dwie ostatnie zmienne Azure OpenAI odpowiadają domyślnym modelom do generowania odpowiedzi w czacie (generowania tekstu) oraz wyszukiwania wektorowego (embeddingów) odpowiednio. Instrukcje ich ustawiania zostaną podane w odpowiednich zadaniach.

## Konfiguracja Azure OpenAI: w portalu

> **Uwaga:** Azure OpenAI Service jest teraz częścią [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Zasoby i wdrożenia nadal są widoczne w Azure Portal, ale bieżące zarządzanie modelami (wdrożenia, środowisko testowe, monitorowanie) odbywa się teraz w portalu Foundry zamiast w dawnym samodzielnym „Azure OpenAI Studio”.

Wartości punktu końcowego i klucza Azure OpenAI znajdziesz w [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) więc zacznijmy od tego miejsca.

1. Przejdź do [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknij opcję **Keys and Endpoint** na pasku bocznym (menu po lewej stronie).
1. Kliknij **Show Keys** — powinny pojawić się następujące elementy: KEY 1, KEY 2 i Endpoint.
1. Użyj wartości KEY 1 dla AZURE_OPENAI_API_KEY
1. Użyj wartości Endpoint dla AZURE_OPENAI_ENDPOINT

Następnie potrzebujemy punktów końcowych konkretnych wdrożonych modeli.

1. Kliknij opcję **Model deployments** na pasku bocznym (menu po lewej stronie) zasobu Azure OpenAI.
1. Na stronie docelowej kliknij **Go to Microsoft Foundry portal** (lub **Manage Deployments**, zależnie od typu zasobu)

Nastąpi przejście do portalu Microsoft Foundry, gdzie znajdziemy pozostałe wartości zgodnie z poniższym opisem.

## Konfiguracja Azure OpenAI: w portalu Microsoft Foundry

1. Przejdź do [portalu Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ze swojego zasobu** zgodnie z powyższym opisem.
1. Kliknij kartę **Deployments** w menu (na pasku bocznym po lewej) aby wyświetlić aktualnie wdrożone modele.
1. Jeśli wybrany model nie jest wdrożony, użyj opcji **Deploy model** aby wdrożyć go z [katalogu modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrzebny będzie model _generowania tekstu_ — zalecamy: **gpt-5-mini**
1. Potrzebny będzie model _embeddingów tekstu_ — zalecamy **text-embedding-3-small**

Teraz zaktualizuj zmienne środowiskowe, aby odzwierciedlały używaną _nazwę wdrożenia_ . Zazwyczaj będzie ona taka sama jak nazwa modelu, chyba że została wyraźnie zmieniona. Przykładowo może to wyglądać tak:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po zakończeniu nie zapomnij zapisać pliku .env**. Możesz teraz zamknąć plik i wrócić do instrukcji uruchamiania notebooka.

## Konfiguracja OpenAI: w profilu

Klucz API OpenAI znajdziesz na swoim [koncie OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jeśli go nie masz, możesz się zarejestrować i utworzyć klucz API. Gdy masz już klucz, możesz użyć go do uzupełnienia zmiennej `OPENAI_API_KEY` w pliku `.env` .

## Konfiguracja Hugging Face: w profilu

Token Hugging Face znajdziesz w swoim profilu w sekcji [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nie publikuj ani nie udostępniaj go publicznie. Zamiast tego utwórz nowy token do użytku w tym projekcie i skopiuj go do pliku `.env` jako wartość zmiennej `HUGGING_FACE_API_KEY` . _Uwaga:_ Technicznie nie jest to klucz API, ale służy do uwierzytelniania, więc dla zachowania spójności stosujemy tę samą konwencję nazewnictwa.

## Konfiguracja Microsoft Foundry Models: w portalu

> **Uwaga:** Microsoft Foundry Models oferuje katalog modeli od wielu dostawców. Korzystanie nie musi być bezpłatne: sprawdź rozliczenia subskrypcji, ceny modeli i limity. Istniejące przykłady kursu używają standardowego SDK OpenAI za pośrednictwem punktu końcowego `/openai/v1/` zasobu.

1. Przejdź do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i utwórz (lub otwórz) projekt Foundry.
1. Przejrzyj [katalog modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i wdróż model, na przykład `gpt-5-mini`.
1. Na stronie **Overview** projektu skopiuj **punkt końcowy** i **klucz API**.
1. Użyj wartości klucza dla `AZURE_INFERENCE_CREDENTIAL` a bazowego adresu URL zasobu dla `AZURE_INFERENCE_ENDPOINT` w pliku `.env` — tylko `https://<resource-name>.services.ai.azure.com`, bez sufiksu `/models` ani `/api/projects/...` . Przykłady dołączają `/openai/v1/` do niego i używają `openai` SDK, więc ten sam punkt końcowy działa dla modeli OpenAI (np. `gpt-5-mini`) i innych modeli z katalogu (np. `Llama-3.3-70B-Instruct`).

### Lekcja 17: konfiguracja agenta bez klucza

[Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) używa **punktu końcowego
projektu**, a nie bazowego adresu URL zasobu podanego powyżej. Wymaga Python 3.11+ (lub
SDK .NET 8), wdrożenia modelu i tożsamości Entra z rolą **Foundry User** przypisaną
(wcześniej **Azure AI User**) w
odpowiednim zakresie. Utworzenie zasobu/wdrożenia wymaga dodatkowych uprawnień.
Postępuj zgodnie z [przewodnikiem szybkiego startu dla zasobu Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Uruchom `az login`, wybierz subskrypcję, a następnie skopiuj z lekcji 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` w katalogu tej lekcji:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Zainstaluj wersje zależności przypięte dla tej lekcji zamiast dodawać Agent Framework do
środowiska całego kursu. Przykłady używają `AzureCliCredential` w Pythonie i
`DefaultAzureCredential` w .NET. W przypadku wdrożonych aplikacji skonfiguruj jawną tożsamość
zarządzaną. Klucz API modelu ani dane uwierzytelniające GitHub nie są potrzebne.

## Dostawcy offline / lokalni

Jeśli wolisz w ogóle nie korzystać z subskrypcji chmurowej, możesz uruchamiać zgodne otwarte modele bezpośrednio na własnym urządzeniu:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — środowisko uruchomieniowe Microsoft działające na urządzeniu. Automatycznie wybiera najlepszego dostawcę wykonania (NPU, GPU lub CPU) i udostępnia punkt końcowy zgodny z OpenAI, dzięki czemu możesz ponownie wykorzystać większość przykładowego kodu z tego kursu przy minimalnych zmianach. Zapoznaj się z [dokumentacją Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) aby rozpocząć, lub zainstaluj za pomocą `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — popularna alternatywa do lokalnego uruchamiania otwartych modeli, takich jak Llama, Phi, Mistral i Gemma.

Zobacz [Lekcję 19: Tworzenie z użyciem SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) aby zapoznać się z praktycznymi przykładami korzystania z obu opcji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->