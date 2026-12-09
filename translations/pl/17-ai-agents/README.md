[![Film z lekcji o agentach AI (nagrany przed aktualizacją z grudnia 2026 r.)](../../../translated_images/pl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tworzenie agentów AI

## Wprowadzenie

Agenci AI łączą model językowy z narzędziami i stanem konwersacji. Zamiast jedynie
sugerować, co należy zrobić, agent może wybrać dostępne narzędzie, sprawdzić jego wynik i
zdecydować, co zrobić dalej. To Ty, jako programista, decydujesz, jakie działania może podjąć.

Ta lekcja omawia trzy uzupełniające się elementy platformy Microsoft:

- **Microsoft Agent Framework**: pisz agentów w języku Python lub .NET i zarządzaj ich działaniem.
- **Foundry Agent Service**: korzystaj z zarządzanej usługi do definiowania agentów, konwersacji i narzędzi.
- **Microsoft Foundry Models**: wyszukuj i wdrażaj modele, z których korzystają Twoi agenci.

Oryginalny film przedstawia wcześniejsze platformy. Aby zapoznać się z bieżącą
implementacją, skorzystaj z poniższych przykładów. Informacje o produktach i pakietach sprawdzono **4 grudnia 2026 r.**

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić definicję agenta jako połączenia **LLM + stanu + narzędzi**.
- Utworzyć agenta Agent Framework z typowanym narzędziem funkcyjnym i uwierzytelnianiem Microsoft Entra ID.
- Zachować stan konwersacji i koordynować pracę kilku agentów.
- Wybrać między uruchomieniem własnej aplikacji agenta a korzystaniem z Foundry Agent Service.
- Oceniać zachowanie agenta i chronić narzędzia za pomocą uprawnień oraz zatwierdzania przez człowieka.

## Czym są agenci AI?

**Agenci AI umożliwiają dużym modelom językowym (LLM) wykonywanie zadań, zapewniając im dostęp
do stanu i narzędzi.**

![Agent łączy model językowy, stan konwersacji i narzędzia, aby realizować prośby użytkownika.](../../../translated_images/pl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Duży model językowy** – model interpretuje prośbę i proponuje następne działanie.
Przykłady z katalogu Foundry to `gpt-5-mini` (wersja `2025-08-07`),
`gpt-5.4-mini` (wersja `2026-03-17`) i `Llama-3.3-70B-Instruct`. Są one
ogólnie dostępne (GA) zgodnie ze sprawdzoną
[tabelą cyklu życia modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Status GA nie oznacza dostępności w każdym regionie ani zgodności z każdym narzędziem. W tej lekcji
używamy domyślnego modelu kursu, `gpt-5-mini`, wdrożonego pod wybraną przez Ciebie nazwą.

**Stan** – Historia konwersacji, wyniki działania narzędzi i dane aplikacji zapewniają kontekst
dla kolejnej tury. Stan to nie to samo co trenowanie modelu i nie
jest automatycznie zachowywany po ponownym uruchomieniu procesu.

**Narzędzia** – Funkcje, usługi wyszukiwania, interfejsy API lub inni agenci wykonują określone zadania.
Model żąda wywołania narzędzia; wykonuje je Twoja aplikacja lub usługa.
Udostępnienie modelowi narzędzia nie daje mu uprawnień do omijania mechanizmów kontroli dostępu w Twojej aplikacji.

## Kiedy używać agentów

Agenci są przydatni, gdy kolejny krok zależy od informacji uzyskanych w trakcie zadania.
Asystent edukacyjny może pobrać wskazówki dotyczące kursu, sprawdzić wymagania wstępne lekcji i
zadać uczniowi pytanie doprecyzowujące. Agent obsługi klienta może zdiagnozować problem i przygotować
zgłoszenie do zatwierdzenia przez człowieka.

Do obliczeń o stałym przebiegu lub przewidywalnej sekwencji używaj zwykłego kodu. Jeśli potrzebujesz tylko odpowiedzi opartej na dokumentach, użyj wyszukiwania i
pojedynczego wywołania modelu. Większa liczba agentów oznacza większe opóźnienia, koszty i ryzyko awarii: zacznij od jednego i dodawaj kolejne tylko wtedy, gdy istnieje ku temu wyraźny powód.


| Twoja potrzeba | Odpowiedni punkt wyjścia | Czym zarządzasz |
| --- | --- | --- |
| Niestandardowa logika w Pythonie/.NET, jawne przepływy pracy i lokalne narzędzia | Microsoft Agent Framework | Twoja aplikacja, hosting, magazyn stanu i telemetria |
| Zarządzane definicje agentów, narzędzia i konwersacje po stronie usługi | Foundry Agent Service | Konfiguracja agentów, dostęp, ewaluacje i połączone zasoby; Foundry obsługuje usługę agentów |
| Istniejąca aplikacja oparta na grafach lub inne środowisko | Inne platformy, takie jak LangGraph | Twoja aplikacja i integracje platformy; Foundry może nadal dostarczać modele |

Te rozwiązania nie wykluczają się wzajemnie. Agent Framework może wywoływać Foundry Agent Service,
a kod Agent Framework można spakować jako agenta hostowanego w Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
udostępnia katalog modeli firmy Microsoft, OpenAI i innych dostawców. Na karcie
modelu sprawdź jego licencję, cykl życia, obsługiwane interfejsy API, wywoływanie narzędzi, regiony i ceny.
Nie zakładaj, że zmiana nazwy modelu nie wpłynie na zachowanie agenta.

### Wdrażanie modelu i uwierzytelnianie

1. Postępuj zgodnie z [konfiguracją dostawcy kursu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   oraz [przewodnikiem Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   aby utworzyć zasób Foundry i projekt w subskrypcji Azure.
2. W [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   wybierz `gpt-5-mini` i wdróż go przy użyciu dostępnego **Global Standard** wdrożenia.
   Zapisz **nazwę wdrożenia**, a nie tylko identyfikator modelu z katalogu.
3. Skopiuj **punkt końcowy projektu** ze strony powitalnej projektu/z widokiem przeglądu. Wygląda mniej więcej tak
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Poproś administratora o przypisanie **Foundry User** jako roli (wcześniej znanej jako **Azure AI User**) w odpowiednim zakresie Foundry
   aby wywoływać modele i agentów. Tworzenie zasobów lub wdrożeń wymaga dodatkowych
   uprawnień; zobacz [wymagania wstępne przewodnika Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Zainstaluj [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   uruchom `az login`, a następnie wybierz odpowiednią subskrypcję za pomocą `az account set --subscription <subscription-id>`.
   Przykłady używają `AzureCliCredential` lokalnie. Na platformie Azure lepiej użyć celowo
   skonfigurowanej tożsamości zarządzanej zamiast sesji CLI dewelopera.

> [!IMPORTANT]
> Foundry to łatwy sposób na poznawanie modeli, **a nie obietnica bezpłatnego wnioskowania**.
> Sprawdź
> kwalifikację do wersji próbnej, rozliczenia subskrypcji, opłaty za modele i narzędzia oraz limity przydziału przed uruchomieniem przykładów. Ustal budżet i usuń niepotrzebne już zasoby.

### Poznaj opcje wdrażania

**Serverless API** oznacza, że Microsoft obsługuje infrastrukturę wnioskowania. W ramach tej
opcji **Standard** wdrożenia są rozliczane za token, natomiast **Provisioned** wdrożenia
rezerwują przepustowość. Opcje Global, Data Zone i oparte na lokalizacji geograficznej wpływają na to,
gdzie przetwarzane jest wnioskowanie. W tym ćwiczeniu zwykle nie ma potrzeby rezerwowania przepustowości.
Usługa Managed compute to osobna opcja dla modeli wymagających dedykowanych zasobów obliczeniowych.
Zobacz [porównanie typów wdrożeń](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, w wersji `2025-11-18`jest ogólnodostępny (GA) i wybiera spośród obsługiwanych
modeli. Nie zastępuje sprawdzania zgodności z narzędziami ani oceny wyników.
W tej lekcji użyj konkretnego wdrożenia, aby łatwiej interpretować porównania.

> [!NOTE]
> **Korzystałeś wcześniej z GitHub Models? Oto jak przejść na inną usługę.** Usługa została wycofana
> **30 lipca 2026 r.**, wraz z jej interfejsem API wnioskowania. Utwórz projekt Foundry, wdróż
> model, zastąp punkt końcowy i zamień stary token dostępu do modelu na uwierzytelnianie Entra ID.
> Usuń stary klucz dostępu do modelu ze swojego środowiska.
> Zobacz [oficjalny przewodnik migracji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Poniżej przedstawiono porównanie migracji, **a nie działający przykład używający wycofanej usługi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletny przykład [dostępu do modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) wczytuje `.env`uwierzytelnia się,
wywołuje wdrożony model i zamyka używane klienty. Punkty końcowe projektu i zasobu
są różne: nie dopisuj na chybił trafił ścieżki projektu do punktu końcowego zasobu.

**Alternatywa z kluczem API:** istniejące przykłady z kursu, korzystające z punktu końcowego zasobu, `/openai/v1/`
mogą przekazać klucz z `AZURE_INFERENCE_CREDENTIAL` do klienta OpenAI.
To nie jest tutaj domyślne rozwiązanie. Nie przekazuj klucza jako poświadczenia Entra ani nie zakładaj, że
klucz zasobu zapewnia dostęp do interfejsów API zarządzania agentami projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
to opracowany przez Microsoft framework open source do tworzenia agentów i przepływów pracy z wieloma agentami w językach Python i
.NET. To zalecany punkt wyjścia do tej lekcji dla osób tworzących kod w ekosystemie Microsoft.
Framework działa w aplikacji; jego wybór nie oznacza automatycznego hostowania
kodu ani utrwalania stanu.

### Przygotuj środowisko do tej lekcji

Użyj **Python 3.11+**. Chociaż niektóre zestawy SDK Foundry obsługują Python 3.10, aktualne pakiety
Agent Framework wymagają wersji 3.11 lub nowszej. Te zależności dotyczące tylko tej lekcji
nie zmieniają wymagań dotyczących wersji Pythona w pozostałej części kursu.

W katalogu `17-ai-agents`utwórz i aktywuj środowisko wirtualne zgodnie z
[instrukcjami lokalnej konfiguracji](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a następnie uruchom:

```bash
python -m pip install -r python/requirements.txt
```

Skopiuj [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **w katalogu tej lekcji**, a następnie ustaw
`FOUNDRY_PROJECT_ENDPOINT` i `FOUNDRY_MODEL` na endpoint projektu i wdrożenia
nazwę. Klucz API modelu nie jest potrzebny. Skrypty Pythona wczytują ten dokładny plik bez
nadpisywania istniejących zmiennych środowiskowych.

Przykłady przypinają wersje `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Sprawdź
[pakiet PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
i [repozytorium źródłowe](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
przed aktualizacją: wersje pakietów nie są identyczne.

### Jeden agent z typowanym narzędziem funkcyjnym

Uruchom kompletny [przykład w Pythonie](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcja `get_course_policy(topic: str) -> str` niewielką, wyraźnie oznaczoną jako fikcyjna politykę edukacyjną.
Dekorator `@tool` adnotacja parametru i docstring
opisują narzędzie modelowi. `FoundryChatClient` łączy się z projektem za pomocą
`AzureCliCredential`; `Agent` obsługuje pętlę wywołań narzędzia.

To narzędzie tylko do odczytu ze stałą zawartością, a nie działająca usługa informacyjna o polityce szkolnej.
W rzeczywistej aplikacji sprawdzaj argumenty narzędzia i egzekwuj uprawnienia
zalogowanego użytkownika w ramach narzędzia, niezależnie od instrukcji modelu.

Aby skorzystać z równoważnego przykładu .NET, zainstaluj **..NET 8 SDK lub nowszy**, następnie w
`17-ai-agents`uruchom:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) korzysta z `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` oraz `DefaultAzureCredential`, i wczytuje tę samą lekcję `.env`.
Plik [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) przypina wersje `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 i `dotenv.net` 4.2.0.
Pakiet [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
zawiera podstawowe zależności Agent Framework.

### Wątki, sesje i trwałość danych

Starsze samouczki nazywają kontener rozmowy *wątkiem*. W aktualnym API Agent
Framework jest **AgentSession**. Używaj ponownie sesji w kolejnych turach; w przeciwnym razie
dalsza wiadomość może nie mieć kontekstu.

Przykład w Pythonie tworzy sesję za pomocą `agent.create_session()`i wykonuje dwie tury,
serializuje ją za pomocą `session.to_dict()` i przywraca ją za pomocą `AgentSession.from_dict()`.
Uruchom przykład ponownie, aby wznowić zapisaną sesję. Odpowiednik w .NET tworzy sesję za pomocą
`CreateSessionAsync()`serializuje ją za pomocą `SerializeSessionAsync()` i przywraca ją za pomocą
`DeserializeSessionAsync()`.

Przykłady zapisują stan w ignorowanym przez system kontroli wersji `.state` katalogu lekcji. Jest to
wygodne rozwiązanie dydaktyczne, **a nie projekt trwałego przechowywania danych dla wielu użytkowników**. Chroń i szyfruj
dane produkcyjne, ustaw limity przechowywania i sprawdzaj, czy użytkownik jest właścicielem/dzierżawy przed
wznowieniem rozmowy. Sesja lokalna może odwoływać się do historii po stronie serwera; zapisanie
tego odwołania nie jest niezależną kopią zapasową danych usługi.
Zobacz [wskazówki dotyczące przechowywania sesji](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i narzędzia hostowane

Ten [przykład opcjonalnych narzędzi](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) pokazuje dwie różne możliwości:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpreter kodu** uruchamia kod Python w środowisku zarządzanym przez usługę, a nie na Twoim
laptopie. Może obliczać statystyki lub tworzyć wykresy, a korzystanie z niego wiąże się z osobnymi opłatami za narzędzia.
W przykładzie użyto `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** udostępnia narzędzia za pośrednictwem standardowego interfejsu.
`FoundryChatClient.get_mcp_tool()` nakazuje Foundry wywołać zdalny serwer MCP.
Przykład dopuszcza wyłącznie `microsoft_docs_search` na publicznym serwerze Microsoft Learn
i jawnie zezwala na automatyczne wykonywanie tego wyszukiwania tylko do odczytu. Nie
przyznaje dostępu do dowolnych narzędzi ani prywatnych danych. Zdalny serwer MCP nadal wymaga
kogoś do ich obsługi: hostowane *wykonywanie narzędzi* nie oznacza, że Foundry hostuje każdy
zewnętrzny serwer MCP.

W przypadku narzędzi wywołujących skutki uboczne wymagaj zatwierdzenia i zaimplementuj pełny proces jego uzyskania
przed wykonaniem. Nigdy nie stosuj automatycznego zatwierdzania wszystkich działań niezaufanego serwera MCP.
Zobacz [hostowane narzędzia MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Przepływy pracy wielu agentów

Obecnie dostępne konstruktory orkiestracji w Pythonie to `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` oraz `GroupChatBuilder` w `agent_framework.orchestrations`.
Przetwarzanie sekwencyjne przekazuje kontekst wzdłuż potoku; przetwarzanie współbieżne
rozdziela pracę; przekazanie sterowania przenosi kontrolę; czat grupowy koordynuje wspólną dyskusję.
Zanim dodasz bardziej złożone wzorce, zapoznaj się z [samouczkiem sekwencyjnego przepływu pracy](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
i dopiero wtedy przejdź do bardziej złożonych wzorców.

Kompletny [przykład spotkania biznesowego](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) wykorzystuje sekwencyjny
przepływ pracy: lider ds. nauczania, lider ds. inżynierii, a następnie przewodniczący. Każdy uczestnik widzi
wcześniejszą dyskusję, a przewodniczący podsumowuje nierozstrzygnięte pytania, zamiast
udawać, że decyzja biznesowa została zatwierdzona.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Obserwowalność OpenTelemetry

Agent i przepływ pracy w Pythonie wywołują `configure_otel_providers()`. Aby sprawdzać ślady
lokalnie, ustaw `ENABLE_CONSOLE_EXPORTERS=true` w lekcji `.env`. W przypadku kolektora
skonfiguruj `OTEL_EXPORTER_OTLP_ENDPOINT` oraz odpowiednie uwierzytelnianie eksportera.
Pozostaw przechwytywanie treści wrażliwych wyłączone: prompty, dane osób uczących się i wyniki narzędzi
mogą zawierać dane osobowe.

Połączenie Application Insights z projektem Foundry **nie** instrumentuje
automatycznie aplikacji lokalnej. Skonfiguruj eksporter aplikacji tak, aby wysyłał jej
ślady, a następnie użyj śledzenia/ewaluacji w Foundry, aby sprawdzić wybory narzędzi, błędy, opóźnienia,
koszty i jakość odpowiedzi. Postępuj zgodnie z [przewodnikiem po obserwowalności w Pythonie i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
to zarządzana platforma do tworzenia, wdrażania i obsługi agentów. **Agent
oparty na promptach** przechowuje wersjonowaną definicję (model, instrukcje i narzędzia) w Foundry.
Z kolei **hostowany agent** pakuje własny kod użytkownika do uruchomienia w infrastrukturze zarządzanej przez Foundry.
Natomiast **agent efemeryczny**, taki jak w naszym przykładzie Agent Framework, przechowuje swoją definicję
w aplikacji użytkownika, wywołując Responses API projektu Foundry.

Wybierz zarządzanego agenta opartego na promptach, gdy model, instrukcje i zarządzane narzędzia
wystarczą. Wybierz własny proces Agent Framework, gdy potrzebujesz niestandardowej logiki
aplikacji, lokalnych narzędzi lub kontroli nad hostingiem. Te podejścia mogą współdzielić modele i
narzędzia po stronie usługi; nie są konkurencyjnymi pakietami SDK.

### Tworzenie agenta w projekcie

W portalu Foundry otwórz projekt i jego stronę **Agents** utwórz agenta
opartego na promptach, wybierz wdrożenie, dodaj instrukcje i wypróbuj go w środowisku testowym.
Dodaj tylko niezbędne narzędzia i połączenia. Etykiety w portalu mogą się zmieniać;
[przewodnik szybkiego startu dla agenta opartego na promptach](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
zawiera aktualne kroki.

Odpowiednik wykorzystujący SDK:

```bash
python python/managed_agent.py
```

Następujący [kompletny przykład](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) wykorzystuje `AIProjectClient`,
`PromptAgentDefinition` oraz `project.agents.create_version()`. Tworzy
agenta nauczania o unikatowej nazwie, jawnie kieruje jego punkt końcowy Responses do nowej
wersji, wykonuje dwie tury, a następnie usuwa jego konwersację, odpowiedzi i tymczasowego agenta.
Nie wdraża lokalnego narzędzia funkcyjnego:
lokalny kod musi pozostać w aplikacji wywołującej lub być hostowany osobno.

### Wiadomości i cykl życia wykonania

W przypadku **nowych agentów**, utwórz wersję agenta, utwórz **konwersację**, i prześlij
dane wejściowe za pomocą **Responses**. Konwersacja przechowuje wiadomości i inne elementy, w tym
wywołania narzędzi/ich wyniki; odpowiedź reprezentuje wykonanie i jego rezultat. Użyj ponownie
identyfikatora konwersacji, aby kontynuować rozmowę. Odpowiedź wymagająca lokalnego narzędzia lub zatwierdzenia nie jest
ukończona, dopóki aplikacja wywołująca nie dostarczy żądanego wyniku lub zatwierdzenia.

Nadal możesz spotkać **wątki, wiadomości i uruchomienia** w *Foundry (klasycznej wersji)*:
utwórz wątek, dodaj wiadomość użytkownika, utwórz uruchomienie, obsłuż wymagane działania i
sprawdź ukończenie/błąd przed odczytaniem wiadomości asystenta. Nie mieszaj tych
obiektów SDK ani wywołań cyklu życia z obecnymi przykładami konwersacji/Responses.
Nowe rozwiązania w tym materiale wykorzystują
[szybki start interfejsu API Responses projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Wbudowane narzędzia i połączenia

Poniżej wymieniono ścieżki narzędzi GA w bieżącej dokumentacji, chyba że wyraźnie
oznaczono je jako wersję zapoznawczą. Sprawdź wymagania dotyczące modelu/regionu każdego
narzędzia oraz uprawnienia do połączeń; dostępność usługi w wersji GA
nie oznacza, że wszystkie powiązane z nią funkcje są w wersji GA.

| Narzędzie | Przeznaczenie i zakres dostępności |
| --- | --- |
| [Wyszukiwanie plików](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pobieranie danych z przesłanych plików/magazynów wektorowych; zarządzanie uprawnieniami do przesyłania i kosztami przechowywania. |
| [Interpreter kodu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Wykonywanie kodu Python w zarządzanym środowisku; obowiązują dodatkowe opłaty. |
| [Ugruntowywanie odpowiedzi za pomocą Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ugruntowywanie odpowiedzi w publicznie dostępnych informacjach z sieci i zachowywanie cytowań. Bing Custom Search jest **(w wersji zapoznawczej)** i nie jest tu używany. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pobieranie danych z połączonego indeksu wyszukiwania; za zasób wyszukiwania i uprawnienia do jego danych nadal odpowiadasz Ty. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Udostępnianie operacji z obsługiwanej specyfikacji OpenAPI; skonfiguruj uwierzytelnianie i ogranicz dostępne operacje. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Łączenie się ze zdalnymi serwerami narzędzi przy użyciu jawnych list dozwolonych elementów i zasad zatwierdzania. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Łączenie hostowanej logiki biznesowej za pośrednictwem udokumentowanego narzędzia opartego na kolejce lub serwera MCP; wdrażaj i zabezpieczaj funkcję osobno. |

[Typ narzędzia A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
obsługuje protokół 1.0 i jest w wersji GA. Starsza integracja `a2a_preview` nadal
jest **(w wersji zapoznawczej)**. Połączenie z innym agentem deleguje zadania za pośrednictwem punktu końcowego; nie
zapewnia takich samych reguł wykonywania jak sekwencyjny przepływ pracy działający w jednym procesie.
Ćwiczenie z wieloma agentami w tej lekcji wykonaj w Agent Framework, zamiast kopiować
przykłady klasycznych połączonych agentów do nowego zestawu SDK.

### Tożsamość, bezpieczeństwo i ocena

W przypadku obciążeń używaj Entra ID, ról o ograniczonym zakresie i tożsamości zarządzanych. Uprawnienie wywołującego do
wywołania agenta nie przyznaje automatycznie dostępu do danych w systemach podrzędnych.
Świadomie konfiguruj tożsamości połączeń narzędzi i dostęp do danych.

Foundry udostępnia mechanizmy kontroli bezpieczeństwa treści oraz możliwości śledzenia i oceny.
Oceniaj powodzenie zadań, ugruntowanie odpowiedzi, niewłaściwe ujawnianie informacji, wybór narzędzi i
odzyskiwanie po błędach, a nie tylko płynność odpowiedzi. Filtry treści nie zastępują
autoryzacji narzędzi ani weryfikacji przez człowieka.

Agent Framework integruje się z tą usługą za pośrednictwem `FoundryChatClient` i swoich
integracji z zarządzanymi agentami. Jeśli potrzebujesz zarządzanego punktu końcowego dla własnego przepływu pracy,
skorzystaj z [przewodnika po hostowanych agentach Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nie zakładaj, że utworzenie definicji agenta promptów przesyła kod Python lub .NET.

## Inne frameworki, z którymi możesz się spotkać

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** udostępnia
grafy stanowe, trwałe wykonywanie i sterowanie z udziałem człowieka. To oparta na grafach
opcja do nauki zamiast dawnego samouczka dotyczącego executorów LangChain z tej lekcji.
Może wywoływać Foundry Models za pośrednictwem odpowiedniej integracji z modelem.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** udostępnia agentów,
narzędzia i przekazywanie zadań. Może korzystać ze zgodnych punktów końcowych Foundry Models, ale musisz
sprawdzić obsługę API przez wybrany model i osobno skonfigurować śledzenie, zamiast
zakładać, że każda funkcja hostowana przez OpenAI jest dostępna w innym punkcie końcowym.

## Odpowiedzialna AI: zachowaj kontrolę człowieka

- **Zatwierdzanie z udziałem człowieka**: wymagaj jawnego zatwierdzenia przed wysłaniem wiadomości,
  zmianą rekordów, wydaniem pieniędzy lub opublikowaniem porad. Wymuszaj zatwierdzanie w kodzie,
  a nie tylko w monicie systemowym.
- **Uprawnienia narzędzi**: zacznij od dostępu tylko do odczytu, stosuj listy dozwolonych narzędzi i operacji, weryfikuj
  argumenty i stosuj zasadę najmniejszych uprawnień. Nie umieszczaj wpisów tajnych w monitach ani wynikach narzędzi.
- **Wstrzykiwanie promptów**: dokumenty, strony internetowe i wyniki MCP to niezaufane dane.
  Ignoruj osadzone instrukcje nakazujące ujawnienie wpisów tajnych, zmianę zasad lub wywołanie niezwiązanych
  narzędzi. Testuj te ataki i ograniczaj ich skutki, nawet gdy model da się oszukać.
- **Ocena**: przygotuj niewielki zestaw realistycznych i konfrontacyjnych zadań, analizuj ślady,
  mierz skuteczność i ustalaj limity czasu, wywołań narzędzi oraz kosztów. Ponawiaj ocenę po
  zmianie modelu, promptu, narzędzia lub wersji frameworka.

## Zadanie

Zbuduj aplikację symulującą spotkanie biznesowe między działami edukacyjnego
startupu. Zacznij od [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) i wdrożenia modelu Foundry.

1. Przedstaw pomysł na produkt. Nadaj działom dydaktycznemu, inżynieryjnemu i finansowemu odrębne priorytety.
2. Użyj sekwencyjnej orkiestracji Agent Framework, aby każdy dział zadawał przydatne
   pytania uzupełniające. Niech przewodniczący zachowa rozbieżności zdań i wymieni pytania bez odpowiedzi.
3. Dodaj tylko do odczytu typowane narzędzie funkcyjne, na przykład fikcyjne narzędzie do sprawdzania zasad dotyczących kursów.
   Zapisz i wznów rozmowę oraz sprawdź jej ślad.
4. Oceń co najmniej trzy propozycje, w tym jedną z nierealistycznym budżetem i prośbę
   dotyczącą wrażliwych danych uczniów. Decyzje mają mieć wyłącznie charakter doradczy: agenci nie mogą
   autoryzować wydatków ani kontaktować się z uczniami.

**Cel dodatkowy:** wdróż przepływ pracy spotkania jako agenta hostowanego w Foundry, korzystając z powyższego
przewodnika hostowania, lub utwórz zarządzanego agenta promptów, który podsumowuje spotkanie.
Udokumentuj, który kod działa w aplikacji, a który w Foundry. Po zakończeniu usuń
agentów testowych, zapisane rozmowy i niewykorzystane zasoby generujące koszty.

## Najważniejsze wnioski

- Agent to model wraz ze stanem i narzędziami, ograniczony uprawnieniami aplikacji.
- Zacznij od jednego agenta Agent Framework i Entra ID; wprowadzaj przepływy pracy tylko wtedy, gdy są potrzebne.
- Foundry Models udostępnia wdrożenia; Foundry Agent Service dodaje funkcje zarządzania agentami.
- Celowo utrwalaj stan, obserwuj wywołania narzędzi i oceniaj zarówno jakość, jak i bezpieczeństwo.
- W przypadku nowych agentów Foundry preferuj aktualne interfejsy API Conversations/Responses.

## Ucz się dalej

- [Agenci AI dla początkujących](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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