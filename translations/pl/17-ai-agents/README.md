[![Wideo lekcji o agentach AI (nagrane przed aktualizacją z grudnia 2026 r.)](../../../translated_images/pl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tworzenie agentów AI

## Wprowadzenie

Agenci AI łączą model językowy z narzędziami i stanem konwersacji. Zamiast jedynie
sugerować, co zrobić, agent może wybrać dostępne narzędzie, sprawdzić jego wynik i
zdecydować, co zrobić dalej. To Ty, jako programista, określasz, jakie działania może podejmować.

Ta lekcja omawia trzy uzupełniające się elementy platformy Microsoft:

- **Microsoft Agent Framework**: do tworzenia i orkiestracji agentów w języku Python lub .NET.
- **Foundry Agent Service**: zarządzana usługa do definiowania agentów, konwersacji i narzędzi.
- **Microsoft Foundry Models**: do wyszukiwania i wdrażania modeli wywoływanych przez agentów.

Pierwotne wideo przedstawia wcześniejsze platformy. Skorzystaj z poniższych przykładów, aby poznać
aktualną implementację. Informacje o produktach i pakietach sprawdzono **4 grudnia 2026 r.**.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić **LLM + stan + narzędzia** jako definicję agenta.
- Zbudować agenta Agent Framework z typowanym narzędziem funkcyjnym i uwierzytelnianiem Microsoft Entra ID.
- Zachować stan konwersacji i koordynować pracę kilku agentów.
- Wybrać między uruchomieniem własnej aplikacji agenta a skorzystaniem z Foundry Agent Service.
- Oceniać zachowanie agenta i chronić narzędzia za pomocą uprawnień oraz zatwierdzania przez człowieka.

## Czym są agenci AI?

**Agenci AI umożliwiają dużym modelom językowym (LLM) wykonywanie zadań, dając im dostęp
do stanu i narzędzi.**

![Agent łączy model językowy, stan konwersacji i narzędzia, aby realizować żądanie użytkownika.](../../../translated_images/pl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Duży model językowy** — model interpretuje żądanie i proponuje następne działanie.
Przykłady w katalogu Foundry obejmują `gpt-5-mini` (wersja `2025-08-07`),
`gpt-5.4-mini` (wersja `2026-03-17`) oraz `Llama-3.3-70B-Instruct`. Są one
ogólnie dostępne (GA) w sprawdzonej
[tabeli cyklu życia modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Status GA nie oznacza dostępności w każdym regionie ani zgodności z każdym narzędziem. Ta lekcja
korzysta z domyślnego modelu kursu, `gpt-5-mini`, wdrożonego pod wybraną przez Ciebie nazwą.

**Stan** — historia konwersacji, wyniki narzędzi i dane aplikacji dostarczają kontekstu
dla kolejnej tury. Stan to nie to samo co trenowanie modelu i nie jest
automatycznie zachowywany po ponownym uruchomieniu procesu.

**Narzędzia** — funkcje, usługi wyszukiwania, interfejsy API lub inni agenci wykonują konkretne zadania.
Model żąda wywołania narzędzia; wykonuje je Twoja aplikacja lub usługa.
Udostępnienie modelowi narzędzia nie daje mu uprawnień do omijania mechanizmów kontroli dostępu aplikacji.

## Kiedy warto używać agentów

Agenci są przydatni, gdy kolejny krok zależy od informacji odkrytych w trakcie wykonywania zadania.
Asystent edukacyjny może pobrać wskazówki dotyczące kursu, sprawdzić wymagania wstępne lekcji i
zadać uczniowi pytanie doprecyzowujące. Agent pomocy technicznej może zdiagnozować problem i przygotować
zgłoszenie do zatwierdzenia przez człowieka.

Do stałych obliczeń lub przewidywalnych sekwencji używaj zwykłego kodu. Jeśli potrzebujesz tylko odpowiedzi opartej na dokumentach, użyj wyszukiwania i
jednego wywołania modelu. Wielu agentów oznacza większe opóźnienia, koszty i ryzyko awarii: zacznij od jednego i dodawaj kolejnych tylko z uzasadnionego powodu.
—

| Twoja potrzeba | Dobry punkt wyjścia | Co obsługujesz |
| --- | --- | --- |
| Własna logika w Pythonie//.NET, jawne przepływy pracy i lokalne narzędzia | Microsoft Agent Framework | Aplikacja, hosting, magazyn stanu i telemetria |
| Zarządzane definicje agentów, narzędzia po stronie usługi i konwersacje | Foundry Agent Service | Konfiguracja agentów, dostęp, ewaluacje i połączone zasoby; Foundry obsługuje usługę agentów |
| Istniejąca aplikacja oparta na grafach lub inny ekosystem | Inne platformy, takie jak LangGraph | Aplikacja i integracje platformy; Foundry może nadal dostarczać modele |

Te rozwiązania nie wykluczają się wzajemnie. Agent Framework może wywoływać Foundry Agent Service,
a kod Agent Framework można spakować jako agenta hostowanego w Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
udostępnia katalog modeli firmy Microsoft, OpenAI i innych dostawców. Sprawdź kartę
modelu, aby poznać jego licencję, cykl życia, obsługiwane interfejsy API, wywoływanie narzędzi, regiony i ceny.
Nie zakładaj, że zmiana nazwy modelu nie wpłynie na zachowanie agenta.

### Wdrażanie modelu i uwierzytelnianie

1. Skorzystaj z instrukcji konfiguracji [dostawcy kursu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   oraz [przewodnika szybkiego startu zasobu Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   aby utworzyć zasób Foundry i projekt w swojej subskrypcji Azure.
2. W [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   wybierz `gpt-5-mini` i wdroż go, korzystając z dostępnej opcji **Global Standard** wdrożenia.
   Zapisz **nazwę wdrożenia,**, a nie tylko identyfikator modelu z katalogu.
3. Skopiuj **punkt końcowy projektu** ze strony powitalnej projektu lub/strony przeglądu. Ma postać
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Poproś administratora o przypisanie roli **Foundry User** — (wcześniej **Azure AI User —**) na odpowiednim poziomie zakresu Foundry,
   aby wywoływać modele i agentów. Tworzenie zasobów lub wdrożeń wymaga dodatkowych
   uprawnień; zobacz [wymagania wstępne przewodnika szybkiego startu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Zainstaluj [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   i uruchom `az login`, a następnie wybierz właściwą subskrypcję za pomocą `az account set --subscription <subscription-id>`.
   Przykłady lokalne korzystają z `AzureCliCredential` . W Azure używaj celowo
   skonfigurowanej tożsamości zarządzanej, a nie sesji interfejsu CLI programisty.

> [!IMPORTANT]
> Foundry ułatwia eksperymentowanie z modelami, **ale nie gwarantuje bezpłatnego wnioskowania**.
> Przed uruchomieniem przykładów sprawdź uprawnienia do wersji próbnej, rozliczenia subskrypcji, opłaty za modele i narzędzia oraz limity przydziału.
> Ustaw budżet i usuń niepotrzebne już zasoby.

### Poznaj opcje wdrażania

**Interfejs API bezserwerowy** oznacza, że Microsoft obsługuje infrastrukturę wnioskowania. W ramach tej
opcji wdrożenia **Standard** rozliczane są za token, natomiast wdrożenia **Provisioned** rezerwują przepustowość.
Opcje globalne, strefy danych i lokalizacje geograficzne wpływają na miejsce przetwarzania
wnioskowania. W tym ćwiczeniu zwykle nie ma potrzeby rezerwowania przepustowości.
Zarządzane środowisko obliczeniowe to osobna opcja dla modeli wymagających dedykowanych zasobów obliczeniowych.
Zobacz [porównanie typów wdrożeń](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, w wersji `2025-11-18`jest ogólnie dostępny i wybiera spośród obsługiwanych modeli bazowych.
Nie zastępuje sprawdzania zgodności narzędzi ani oceny wyników.
W tej lekcji użyj konkretnego wdrożenia, aby łatwiej interpretować porównania.

> [!NOTE]
> **Wcześniej używano GitHub Models? Oto jak przejść na inne rozwiązanie.** Usługa została wycofana
> **30 lipca 2026 r.,**, wraz z interfejsem API wnioskowania. Utwórz projekt Foundry, wdróż
> model, zmień punkt końcowy i zastąp stary token dostępu do modelu uwierzytelnianiem Entra ID.
> Usuń stare hasło dostępu do modelu ze swojego środowiska.
> Zobacz [oficjalny przewodnik migracji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Poniżej znajduje się porównanie migracji, **a nie działający przykład starego rozwiązania**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletny przykład [dostępu do modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) wczytuje `.env`, uwierzytelnia się,
wywołuje wdrożony model i zamyka klienty. Punkty końcowe projektu i zasobu
są różne: nie dopisuj na chybił trafił ścieżki projektu do punktu końcowego zasobu.

**Alternatywa z kluczem API:** Istniejące przykłady kursu korzystające z punktu końcowego zasobu `/openai/v1/`
mogą przekazywać klucz z `AZURE_INFERENCE_CREDENTIAL` do klienta OpenAI.
Nie jest to tutaj domyślny sposób. Nie przekazuj klucza jako poświadczenia Entra ani nie zakładaj, że klucz zasobu
zapewnia dostęp do interfejsów API zarządzania agentami projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
to platforma open source firmy Microsoft do tworzenia agentów i przepływów pracy z wieloma agentami w językach Python i
.NET. To zalecany przez Microsoft punkt wyjścia do programowania agentów w tej lekcji.
Platforma działa w Twojej aplikacji; jej wybór nie oznacza automatycznego hostowania
kodu ani utrwalania stanu.

### Przygotuj środowisko do tej lekcji

Użyj **Python 3.14.11** w nowym środowisku; **Python 3.12** to minimalna wersja wymagana w kursie.
Przypięte wersje pakietów Agent Framework z tej lekcji instaluj w osobnym środowisku
wirtualnym, zamiast łączyć je z zależnościami głównego katalogu kursu.

W katalogu `17-ai-agents`utwórz i aktywuj środowisko wirtualne zgodnie z
[lokalnymi instrukcjami konfiguracji](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a następnie uruchom:

```bash
python -m pip install -r python/requirements.txt
```

Skopiuj [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do pliku `.env` **w katalogu tej lekcji,**, a następnie ustaw
`FOUNDRY_PROJECT_ENDPOINT` i `FOUNDRY_MODEL` na punkt końcowy projektu i nazwę wdrożenia.
Klucz API modelu nie jest potrzebny. Skrypty w Pythonie wczytują dokładnie ten plik, nie
nadpisując istniejących zmiennych środowiskowych.

Przykłady przypinają wersje `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Przed aktualizacją sprawdź
[pakiet w PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
oraz [repozytorium źródłowe](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
— wersje pakietów nie są identyczne.

### Jeden agent z typowanym narzędziem funkcyjnym

Uruchom kompletny [przykład w Pythonie](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcja `get_course_policy(topic: str) -> str` zwraca niewielką, wyraźnie oznaczoną fikcyjną politykę edukacyjną. Dekorator
i adnotacja parametru oraz docstring `@tool` opisują narzędzie modelowi.
Łączy się `FoundryChatClient` z projektem za pomocą
`AzureCliCredential`; `Agent` obsługuje pętlę wywołań narzędzia.

To narzędzie tylko do odczytu, ze stałą treścią, a nie działająca usługa z polityką szkolną.
W prawdziwej aplikacji sprawdzaj argumenty narzędzia i egzekwuj uprawnienia
zalogowanego użytkownika wewnątrz narzędzia, niezależnie od instrukcji modelu.

Aby uruchomić równoważny przykład w .NET, zainstaluj **.NET 8 SDK lub nowszy,**, a następnie w katalogu
`17-ai-agents`uruchom:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) korzysta z `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` oraz `DefaultAzureCredential`, a także wczytuje te same materiały lekcji. `.env`.
Plik [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) przypina wersje `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 oraz `dotenv.net` 4.2.0.
Pakiet [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
dołącza podstawowe zależności Agent Framework.

### Wątki, sesje i utrwalanie stanu

W starszych samouczkach kontener konwersacji nazywany jest *wątkiem.*. W aktualnym interfejsie API Agent
Framework jest to obiekt **AgentSession.**. Używaj tej samej sesji w kolejnych turach; w przeciwnym razie
dalsza część rozmowy może nie mieć kontekstu.

Przykład w Pythonie tworzy sesję za pomocą `agent.create_session()`, wykonuje dwie tury,
serializuje ją za pomocą `session.to_dict()` i przywraca za pomocą `AgentSession.from_dict()`.
Uruchom go ponownie, aby wznowić zapisaną sesję. Odpowiednik w .NET tworzy sesję za pomocą
`CreateSessionAsync()`, serializuje ją za pomocą `SerializeSessionAsync()` i przywraca za pomocą
`DeserializeSessionAsync()`.

Przykłady zapisują stan w pomijanym przez system kontroli wersji `.state` katalogu lekcji. To
uproszczenie na potrzeby nauki, **a nie rozwiązanie do przechowywania danych wielu użytkowników.**. Chroń dane i szyfruj je,
ustaw limity przechowywania oraz sprawdzaj/przynależność do dzierżawcy użytkownika przed
wznawianiem konwersacji. Lokalna sesja może odwoływać się do historii przechowywanej po stronie serwera; zapisanie
tego odwołania nie stanowi niezależnej kopii zapasowej danych usługi.
Zobacz [wskazówki dotyczące przechowywania sesji](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i narzędzia hostowane

Opcjonalny przykład [narzędzi](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) pokazuje dwa różne rozwiązania:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpreter kodu** uruchamia kod Python w środowisku zarządzanym przez usługę, a nie na Twoim
laptopie. Może obliczać statystyki lub tworzyć wykres, a korzystanie z niego wiąże się z osobnymi opłatami.
W przykładzie użyto `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** udostępnia narzędzia za pośrednictwem standardowego interfejsu.
`FoundryChatClient.get_mcp_tool()` nakazuje Foundry wywołać zdalny serwer MCP.
Przykład zezwala wyłącznie na `microsoft_docs_search` publicznym serwerze Microsoft Learn
i jawnie dopuszcza automatyczne wykonywanie tego wyszukiwania tylko do odczytu. Nie
zapewnia dostępu do dowolnych narzędzi ani prywatnych danych. Zdalny serwer MCP nadal musi być
obsługiwany przez kogoś: hostowane *wykonywanie narzędzi* nie oznacza, że Foundry hostuje każdy
zewnętrzny serwer MCP.

W przypadku narzędzi wywołujących skutki uboczne wymagaj zatwierdzenia i zaimplementuj obsługę procesu zatwierdzania
przed wykonaniem. Nigdy nie włączaj ogólnego automatycznego zatwierdzania dla niezaufanego serwera MCP.
Zobacz [hostowane narzędzia MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Przepływy pracy z wieloma agentami

Aktualne konstruktory orkiestracji w Pythonie to `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` oraz `GroupChatBuilder` w `agent_framework.orchestrations`.
Przetwarzanie sekwencyjne przekazuje kontekst wzdłuż potoku; przetwarzanie współbieżne rozdziela zadania; przekazanie zmienia kontrolę; czat grupowy koordynuje wspólną dyskusję.
.
Zobacz [samouczek dotyczący sekwencyjnego przepływu pracy](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
zanim dodasz bardziej złożone wzorce.

Kompletny [przykład spotkania biznesowego](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) wykorzystuje sekwencyjny
przepływ pracy: najpierw prowadzący zajęcia, potem lider zespołu inżynieryjnego, a na końcu przewodniczący. Każdy uczestnik widzi
wcześniejszą dyskusję, a przewodniczący podsumowuje nierozstrzygnięte kwestie, zamiast
udawać, że decyzja biznesowa została zatwierdzona.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Obserwowalność OpenTelemetry

Agent Python i przepływ pracy wywołują `configure_otel_providers()`. Aby sprawdzić ślady
lokalnie, ustaw `ENABLE_CONSOLE_EXPORTERS=true` w lekcji `.env`. W przypadku kolektora
skonfiguruj `OTEL_EXPORTER_OTLP_ENDPOINT` oraz odpowiednie uwierzytelnianie eksportera.
Pozostaw wyłączone przechwytywanie poufnych treści: prompty, dane uczestników nauki i wyniki narzędzi
mogą zawierać dane osobowe.

Połączenie usługi Application Insights z projektem Foundry nie **powoduje** automatycznego instrumentowania
lokalnej aplikacji. Skonfiguruj eksporter aplikacji tak, aby wysyłał jej
ślady, i użyj funkcji śledzenia Foundry/do oceny wyboru narzędzi, błędów, opóźnień,
kosztów i jakości odpowiedzi. Skorzystaj z przewodnika dotyczącego obserwowalności dla [języków Python i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Usługa Foundry Agent Service

[Usługa Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
to zarządzana platforma do tworzenia, wdrażania i obsługi agentów. Agent **oparty
na promptach** przechowuje wersjonowaną definicję (modelu, instrukcji i narzędzi) w Foundry.
Agent **hostowany** zawiera własny kod uruchamiany w infrastrukturze zarządzanej przez Foundry.
Agent **efemeryczny,**, taki jak nasz przykład z Agent Framework, przechowuje swoją definicję
w aplikacji, jednocześnie wywołując interfejs Responses API projektu Foundry.

Wybierz zarządzanego agenta opartego na promptach, jeśli wystarczą model, instrukcje i zarządzane narzędzia.
Wybierz własny proces Agent Framework, gdy potrzebujesz niestandardowej logiki aplikacji,
narzędzi lokalnych lub kontroli nad hostingiem. Te podejścia mogą korzystać z tych samych modeli i
narzędzi po stronie usługi; nie są konkurencyjnymi zestawami SDK.

### Utwórz agenta w projekcie

W portalu Foundry otwórz projekt, a następnie stronę **Agentów** i utwórz agenta opartego na promptach.
Wybierz wdrożenie, dodaj instrukcje i przetestuj agenta w placu zabaw.
Dodawaj tylko potrzebne mu narzędzia i połączenia. Etykiety w portalu mogą się zmieniać;
[przewodnik szybkiego startu dotyczący agenta opartego na promptach](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
zawiera aktualne instrukcje.

Odpowiednik w zestawie SDK:

```bash
python python/managed_agent.py
```

Poniższy [kompletny przykład](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) korzysta z `AIProjectClient`,
`PromptAgentDefinition` oraz `project.agents.create_version()`. Tworzy
agenta do nauczania o unikatowej nazwie, jawnie kieruje jego punkt końcowy Responses do nowej
wersji, wykonuje dwie tury, a następnie usuwa jego konwersację, odpowiedzi i tymczasowego agenta.
Nie wdraża lokalnego narzędzia funkcyjnego:
lokalny kod musi pozostać po stronie wywołującej albo zostać hostowany osobno.

### Wiadomości i cykl życia wykonania

W przypadku **nowych agentów**, utwórz wersję agenta, utwórz **konwersację**, i prześlij
dane wejściowe za pomocą **Responses**. Konwersacja przechowuje wiadomości i inne elementy, w tym
wywołania narzędzi/Wyniki; odpowiedź reprezentuje wykonanie i jego dane wyjściowe. Użyj ponownie identyfikatora
konwersacji przy kolejnym zapytaniu. Odpowiedź wymagająca użycia lokalnego narzędzia lub zatwierdzenia nie jest
ukończona, dopóki wywołujący nie przekaże żądanego wyniku lub zatwierdzenia.

Możesz nadal napotkać **wątki, wiadomości i przebiegi** w *klasycznej wersji (Foundry:)*:
utwórz wątek, dodaj wiadomość użytkownika, utwórz przebieg, obsłuż wymagane działania i
sprawdź, czy został ukończony lub zakończył się błędem,/zanim odczytasz wiadomości asystenta. Nie mieszaj tych
obiektów zestawu SDK ani wywołań cyklu życia z bieżącymi przykładami konwersacji i/Responses.
Nowe prace w tym obszarze powinny korzystać z
[przewodnika szybkiego startu dotyczącego interfejsu Responses API projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Wbudowane narzędzia i połączenia

Poniżej opisano ścieżki użycia narzędzi, które w bieżącej dokumentacji są ogólnie dostępne (GA), chyba że wyraźnie
oznaczono je jako wersję zapoznawczą. Sprawdź wymagania dotyczące
modelu narzędzia,/regionu i uprawnień połączenia; ogólna dostępność usługi
nie oznacza, że ogólnie dostępna jest każda powiązana funkcja.

| Narzędzie | Cel i ograniczenia dostępności |
| --- | --- |
| [Wyszukiwanie plików](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pobieranie danych z przesłanych plików i/magazynów wektorowych; zarządzaj uprawnieniami przesyłania i kosztami przechowywania. |
| [Interpreter kodu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Wykonywanie kodu Python w zarządzanym środowisku; obowiązują dodatkowe opłaty. |
| [Ugruntowanie odpowiedzi za pomocą Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ugruntowuje odpowiedzi w publicznych informacjach z sieci i zachowuje cytowania. Bing Custom Search jest w **(wersji zapoznawczej)** i nie jest tutaj używany. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pobieranie danych z połączonego indeksu wyszukiwania; za zasób wyszukiwania i uprawnienia do jego danych nadal odpowiadasz Ty. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Udostępnianie operacji z obsługiwanej specyfikacji OpenAPI; skonfiguruj uwierzytelnianie i ogranicz dostępne operacje. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Łączenie ze zdalnymi serwerami narzędzi z jawnymi listami dozwolonych elementów i zasadami zatwierdzania. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Łączenie hostowanej logiki biznesowej za pomocą udokumentowanego narzędzia opartego na kolejce lub serwera MCP; funkcję należy wdrożyć i zabezpieczyć osobno. |

[Typ narzędzia A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
obsługuje protokół 1.0 i jest ogólnie dostępny. Starsza `a2a_preview` integracja pozostaje w
**(wersji zapoznawczej)**. Połączenie z innym agentem przekazuje mu zadanie za pośrednictwem punktu końcowego; nie
zapewnia ono tej samej semantyki wykonania co sekwencyjny przepływ pracy w jednym procesie.
Ćwiczenie z wieloma agentami z tej lekcji zrealizuj w Agent Framework, zamiast kopiować
przykłady klasycznych połączonych agentów do nowego zestawu SDK.

### Tożsamość, bezpieczeństwo i ocena

W przypadku obciążeń używaj identyfikatora Entra ID, ról o ograniczonym zakresie i tożsamości zarządzanych. Prawo wywołującego do
wywołania agenta nie uprawnia automatycznie do dostępu do danych w dalszych usługach.
Celowo skonfiguruj tożsamości połączeń narzędzi i dostęp do danych.

Foundry udostępnia mechanizmy bezpieczeństwa treści oraz funkcje śledzenia i/oceny.
Oceniaj powodzenie zadań, ugruntowanie, nieodpowiednie ujawnianie informacji, wybór narzędzi i
odzyskiwanie po błędach, a nie tylko płynność odpowiedzi. Filtry treści nie zastępują
autoryzacji narzędzi ani weryfikacji przez człowieka.

Agent Framework integruje się z tą usługą za pośrednictwem `FoundryChatClient` i swoich
integracji z zarządzanymi agentami. Jeśli potrzebujesz zarządzanego punktu końcowego dla własnego przepływu pracy,
skorzystaj z [przewodnika dotyczącego hostowanych agentów Foundry;](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nie zakładaj, że utworzenie definicji agenta opartego na promptach przesyła kod Python lub .NET.

## Inne frameworki, które możesz napotkać

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** zapewnia
grafy ze stanem, trwałe wykonywanie i sterowanie z udziałem człowieka. To rozwiązanie oparte na grafach, którego warto się nauczyć zamiast dawnego samouczka dotyczącego starszego executor-a LangChain z tej lekcji.
Może wywoływać Foundry Models za pośrednictwem odpowiedniej integracji modelu.
Zestaw SDK OpenAI Agents

**[udostępnia agentów,](https://openai.github.io/openai-agents-python/)** narzędzia i przekazywanie zadań. Może korzystać ze zgodnych punktów końcowych Foundry Models, ale musisz
sprawdzić obsługę API przez wybrany model i osobno skonfigurować śledzenie, zamiast
zakładać, że wszystkie funkcje hostowane przez OpenAI są dostępne w innym punkcie końcowym.
Odpowiedzialna sztuczna inteligencja: zachowaj kontrolę człowieka

## Zatwierdzanie z udziałem człowieka

- **wymaga jawnego zatwierdzenia przed wysłaniem wiadomości,**: zmianą rekordów, wydaniem pieniędzy lub opublikowaniem porady. Wymuszaj zatwierdzanie w kodzie,
  a nie tylko w prompcie systemowym.
  Uprawnienia narzędzi
- **Zacznij od dostępu tylko do odczytu, zezwalaj wyłącznie na wskazane narzędzia i operacje, sprawdzaj**: argumenty i stosuj zasadę najmniejszych uprawnień. Przechowuj wpisy tajne poza promptami i wynikami narzędzi.
  Wstrzykiwanie promptów
- **Dokumenty, strony internetowe i wyniki MCP to niezaufane dane.**: Ignoruj osadzone instrukcje nakazujące ujawnienie wpisów tajnych, zmianę zasad lub wywołanie niezwiązanych
  narzędzi. Testuj te ataki i ograniczaj ich skutki, nawet jeśli model da się oszukać.
  Ocena
- **Przygotuj niewielki zestaw realistycznych i wrogich zadań, analizuj ślady,**: mierz powodzenie i ustalaj limity czasu,
  wywołań narzędzi i/kosztów. Przeprowadzaj ponowną ocenę po/zmianie modelu, promptu, narzędzia lub wersji frameworka.
  Zadanie

## Zbuduj aplikację symulującą spotkanie biznesowe między działami start-upu

edukacyjnego. Zacznij od pliku
meeting.py [i wdrożenia modelu w Foundry.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Przedstaw pomysł na produkt. Przypisz działom dydaktycznemu, inżynieryjnemu i finansowemu odrębne priorytety.

1. Użyj sekwencyjnej orkiestracji Agent Framework, aby każdy dział zadawał trafne
2. pytania uzupełniające. Poproś przewodniczącego o zachowanie rozbieżności zdań i wypisanie pytań bez odpowiedzi.
   Dodaj typowane narzędzie funkcyjne tylko do odczytu, na przykład fikcyjne wyszukiwanie zasad dotyczących kursu.
3. Zapisz i wznów konwersację, a następnie sprawdź jej ślad.
   Oceń co najmniej trzy pomysły, w tym nierealistyczny budżet i prośbę
4. dotyczącą poufnych danych uczestników nauki. Decyzje mają mieć charakter doradczy: agenci nie mogą
   zatwierdzać wydatków ani kontaktować się z uczestnikami nauki.
   Cel dodatkowy

**Wdróż przepływ pracy dotyczący spotkania jako hostowanego agenta Foundry, korzystając z:** powyższego przewodnika dotyczącego hostingu, albo utwórz zarządzanego agenta opartego na promptach, który podsumuje spotkanie.
Opisz, który kod działa w aplikacji, a który w Foundry. Usuń
agentów testowych, zapisane konwersacje i nieużywane płatne zasoby po zakończeniu pracy.
Najważniejsze wnioski

## Agent to model ze stanem i narzędziami, ograniczony uprawnieniami aplikacji.

- Zacznij od jednego agenta Agent Framework i Entra ID; wprowadzaj przepływy pracy tylko wtedy, gdy są potrzebne.
- Foundry Models udostępnia wdrożenia; Foundry Agent Service dodaje funkcje zarządzania agentami.
- Celowo utrwalaj stan, obserwuj wywołania narzędzi i oceniaj jakość oraz bezpieczeństwo.
- W przypadku nowych agentów Foundry
- preferuj aktualne interfejsy API Conversations i/Responses.

## Kontynuuj naukę

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentacja Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentacja Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentacja Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->