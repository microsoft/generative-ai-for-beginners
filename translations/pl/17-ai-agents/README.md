[![Wideo z lekcji o agentach AI (nagrane przed tą aktualizacją z grudnia 2026 r.)](../../../translated_images/pl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tworzenie agentów AI

## Wprowadzenie

Agenci AI łączą model językowy z narzędziami i stanem konwersacji. Zamiast jedynie
sugerować, co zrobić, agent może wybrać dostępne narzędzie, sprawdzić jego wynik i
zdecydować, co zrobić dalej. To Ty, jako deweloper, decydujesz, jakie działania może podejmować.

Ta lekcja omawia trzy uzupełniające się elementy platformy Microsoft:

- **Microsoft Agent Framework**: do tworzenia i orkiestracji agentów w języku Python lub .NET.
- **Foundry Agent Service**: do korzystania z zarządzanej usługi obsługującej definicje agentów, konwersacje i narzędzia.
- **Microsoft Foundry Models**: do wyszukiwania i wdrażania modeli wywoływanych przez agentów.

Oryginalne wideo przedstawia wcześniejsze platformy. Skorzystaj z poniższych przykładów, aby poznać
bieżącą implementację. Informacje o produktach i pakietach sprawdzono **4 grudnia 2026 r.**.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić **LLM + stan + narzędzia** jako definicję agenta.
- Zbudować agenta Agent Framework z typowanym narzędziem funkcyjnym i uwierzytelnianiem Microsoft Entra ID.
- Zachować stan konwersacji i koordynować pracę kilku agentów.
- Wybrać między uruchomieniem własnej aplikacji agenta a użyciem Foundry Agent Service.
- Oceniać zachowanie agenta i chronić narzędzia za pomocą uprawnień oraz zatwierdzania przez człowieka.

## Czym są agenci AI?

**Agenci AI umożliwiają dużym modelom językowym (LLM-om) wykonywanie zadań, zapewniając im dostęp
do stanu i narzędzi.**

![Agent łączy model językowy, stan konwersacji i narzędzia, aby realizować prośbę użytkownika.](../../../translated_images/pl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Duży model językowy** — Model interpretuje prośbę i proponuje następne działanie.
Domyślny model w materiałach kursu to `gpt-6-luna` (wersja Azure `2026-09-22`), wdrożona pod
wybraną przez Ciebie nazwą. Jej opublikowana data wycofania to **11 marca 2028 r.**. Oznaczenie GA nie
potwierdza dostępności w każdym regionie, zgodności z narzędziami ani sześciomiesięcznej gwarancji.
Zapoznaj się z [przeglądem cyklu życia dostawcy](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
a następnie sprawdź narzędzia agentów i stan konwersacji z tej lekcji we własnym wdrożeniu.
Do rozumowania z użyciem narzędzi używaj Responses; wywołania funkcji w Chat Completions wymagają
`reasoning_effort="none"` w przypadku tego modelu.

**Stan** — Historia konwersacji, wyniki narzędzi i dane aplikacji zapewniają kontekst
dla kolejnej tury. Stan to nie to samo co trenowanie modelu i nie jest
automatycznie zachowywany po ponownym uruchomieniu procesu.

**Narzędzia** — Funkcje, usługi wyszukiwania, interfejsy API lub inni agenci wykonują określone zadania.
Model żąda wywołania narzędzia; wykonuje je aplikacja lub usługa.
Udostępnienie modelowi narzędzia nie daje mu uprawnień do omijania mechanizmów kontroli dostępu aplikacji.

## Kiedy używać agentów

Agenci przydają się, gdy kolejny krok zależy od informacji odkrytych w trakcie zadania.
Asystent edukacyjny może pobrać wskazówki dotyczące kursu, sprawdzić wymagania wstępne lekcji i
zadać uczącej się osobie pytanie doprecyzowujące. Agent pomocy technicznej może zdiagnozować problem i przygotować
zgłoszenie do zatwierdzenia przez człowieka.

Do obliczeń o ustalonym przebiegu lub przewidywalnych sekwencji używaj zwykłego kodu. Gdy potrzebujesz odpowiedzi opartej na dokumentach, użyj wyszukiwania i
pojedynczego wywołania modelu. Wielu agentów zwiększa opóźnienia, koszty i ryzyko błędów: zacznij od jednego i dodawaj kolejnych tylko z uzasadnionego powodu.
—

| Twoja potrzeba | Odpowiedni punkt wyjścia | Czym zarządzasz |
| --- | --- | --- |
| Własna logika w Pythonie/lub .NET, jawne przepływy pracy i narzędzia lokalne | Microsoft Agent Framework | Aplikacją, hostingiem, magazynem stanu i telemetrią |
| Zarządzane definicje agentów, narzędzia po stronie usługi i konwersacje | Foundry Agent Service | Konfiguracją agenta, dostępem, ewaluacjami i połączonymi zasobami; Foundry obsługuje usługę agentów |
| Istniejąca aplikacja oparta na grafach lub inny ekosystem | Inne platformy, takie jak LangGraph | Aplikacją i integracjami platformy; Foundry może nadal udostępniać modele |

Te rozwiązania nie wykluczają się wzajemnie. Agent Framework może wywoływać Foundry Agent Service,
a kod Agent Framework można spakować jako agenta hostowanego w Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
udostępnia katalog modeli Microsoft, OpenAI i innych dostawców. Sprawdź kartę
modelu, aby poznać jego licencję, cykl życia, obsługiwane interfejsy API, wywoływanie narzędzi, regiony i ceny.
Nie zakładaj, że zmiana nazwy modelu zachowa dotychczasowe zachowanie agenta.

### Wdróż model i uwierzytelnij się

1. Skorzystaj z instrukcji [konfiguracji dostawcy opisanej w kursie](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   oraz [przewodnika szybkiego startu zasobu Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   aby utworzyć zasób i projekt Foundry w subskrypcji Azure.
2. W [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   wybierz `gpt-6-luna` wersję `2026-09-22` i wdróż ją, używając dostępnego wdrożenia **Global Standard** .
   Zapisz **nazwę wdrożenia,**, a nie tylko identyfikator modelu z katalogu.
3. Skopiuj **punkt końcowy projektu** ze strony powitalnej/przeglądu projektu. Ma on postać
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Poproś administratora o przypisanie roli **Foundry User** — wcześniej (znanej jako **Azure AI User**) — w odpowiednim zakresie Foundry,
   aby móc wywoływać modele i agentów. Tworzenie zasobów lub wdrożeń wymaga dodatkowych
   uprawnień; zobacz [wymagania wstępne przewodnika szybkiego startu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Zainstaluj [interfejs wiersza poleceń Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   i uruchom `az login`, a następnie wybierz docelową subskrypcję za pomocą `az account set --subscription <subscription-id>`.
   Przykłady korzystają lokalnie z `AzureCliCredential` . Na platformie Azure preferuj celowo
   skonfigurowaną tożsamość zarządzaną zamiast sesji CLI dewelopera.

> [!IMPORTANT]
> Foundry ułatwia poznawanie modeli, ale **nie gwarantuje bezpłatnego wnioskowania.**.
> Przed uruchomieniem przykładów sprawdź uprawnienia do wersji próbnej, rozliczenia subskrypcji, opłaty za modele i narzędzia oraz limity przydziałów.
> Ustal budżet i usuń zasoby, których już nie potrzebujesz.

### Poznaj dostępne opcje wdrażania

**Interfejs API bezserwerowy** oznacza, że Microsoft obsługuje infrastrukturę wnioskowania. W ramach tej
opcji wdrożenia **Standard** rozlicza się za tokeny, natomiast wdrożenia **Provisioned** rezerwują przepustowość.
Opcje Global, Data Zone i oparte na lokalizacji geograficznej wpływają na miejsce
przetwarzania wnioskowania. W tym ćwiczeniu wydajność aprowizowana zwykle nie jest potrzebna.
Przetwarzanie zarządzane to osobna opcja dla modeli wymagających dedykowanych zasobów obliczeniowych.
Zobacz [porównanie typów wdrożeń](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Router modeli w wersji**, wersji `2025-11-18`, ma status GA i wybiera spośród obsługiwanych modeli bazowych.
Nie zastępuje to sprawdzania zgodności z narzędziami ani oceny wyników.
Na potrzeby tej lekcji użyj konkretnego wdrożenia, aby ułatwić interpretację porównań.

> [!NOTE]
> **Korzystałeś wcześniej z GitHub Models? Oto jak przejść na inne rozwiązanie.** Usługa została wycofana
> **30 lipca 2026 r.,**, wraz z interfejsem API wnioskowania. Utwórz projekt Foundry, wdróż
> model, zastąp punkt końcowy i zamień stary token dostępu do modelu na uwierzytelnianie Entra ID.
> Usuń zewnętrzny sekret zapewniający dostęp do starego modelu.
> Zobacz [oficjalny przewodnik migracji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Poniżej przedstawiono porównanie migracji, **a nie wykonywalny przykład starego rozwiązania**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletny przykład [dostępu do modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) wczytuje `.env`, uwierzytelnia się,
wywołuje wdrożony model i zamyka klientów. Punkty końcowe projektu i zasobu
są różne: nie dopisuj na chybił trafił ścieżki projektu do punktu końcowego zasobu.

**Alternatywa: klucz interfejsu API:** Istniejące przykłady kursu, korzystające z `/openai/v1/`
punktu końcowego zasobu, mogą przekazywać klientowi OpenAI klucz pobrany z `AZURE_INFERENCE_CREDENTIAL` .
Nie jest to tutaj domyślne rozwiązanie. Nie przekazuj klucza jako poświadczenia Entra ani nie zakładaj, że
klucz zasobu daje dostęp do interfejsów API zarządzania agentami projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
to platforma open source firmy Microsoft do tworzenia agentów i przepływów pracy z wieloma agentami w językach Python i
.NET. Jest to zalecany w tej lekcji punkt wyjścia do tworzenia kodu z użyciem narzędzi Microsoft.
Platforma działa w aplikacji; sam jej wybór nie oznacza automatycznego hostowania
kodu ani utrwalania stanu.

### Skonfiguruj środowisko na potrzeby tej lekcji

Użyj **Python 3.14.11** w nowym środowisku; **Python 3.12** to minimalna wersja wymagana w kursie.
Przypięte wersje pakietów Agent Framework używane w tej lekcji instaluj w osobnym środowisku
wirtualnym, zamiast mieszać je z zależnościami głównego katalogu kursu.

W katalogu `17-ai-agents`utwórz i aktywuj środowisko wirtualne zgodnie z instrukcjami
[konfiguracji lokalnej](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a następnie uruchom:

```bash
python -m pip install -r python/requirements.txt
```

Skopiuj [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **w katalogu tej lekcji,**, a następnie ustaw
`FOUNDRY_PROJECT_ENDPOINT` oraz `FOUNDRY_MODEL` na punkt końcowy projektu i nazwę wdrożenia.
Klucz API modelu nie jest potrzebny. Skrypty w Pythonie wczytują dokładnie ten plik, nie
zastępując istniejących zmiennych środowiskowych.

Przykłady przypinają wersje `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Przed aktualizacją sprawdź
[pakiet PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
i [repozytorium źródłowe](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
— wersje tych pakietów nie są identyczne.

### Jeden agent z typowanym narzędziem funkcyjnym

Uruchom kompletny [przykład w Pythonie](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcja `get_course_policy(topic: str) -> str` zwraca krótką, wyraźnie oznaczoną
fikcyjną politykę edukacyjną. Dekorator, `@tool` adnotacja parametru i docstring
opisują narzędzie modelowi. `FoundryChatClient` łączy się z projektem
`AzureCliCredential`; `Agent` i obsługuje pętlę wywołań narzędzi.

To narzędzie tylko do odczytu, zwracające stałą treść; nie jest to działająca usługa informująca o polityce szkoły.
W prawdziwej aplikacji sprawdzaj argumenty narzędzi i egzekwuj w nich uprawnienia
zalogowanego użytkownika niezależnie od instrukcji modelu.

Aby uruchomić równoważny przykład w .NET, zainstaluj **.pakiet .NET SDK 8 lub nowszy,**, a następnie w katalogu
`17-ai-agents`uruchom:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) korzysta z `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` i `DefaultAzureCredential`, a także wczytuje tę samą lekcję `.env`.
Plik [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) przypina wersje `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 i `dotenv.net` 4.2.0.
Pakiet [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
dołącza podstawowe zależności Agent Framework.

### Wątki, sesje i trwałość danych

Starsze samouczki nazywają kontener konwersacji *wątkiem.*. W aktualnym interfejsie API Agent
Framework jest to obiekt **AgentSession.**. Korzystaj z tej samej sesji w kolejnych turach; w przeciwnym razie
wiadomość uzupełniająca może nie mieć kontekstu.

Przykład w Pythonie tworzy sesję za pomocą `agent.create_session()`, wykonuje dwie tury,
serializuje ją za pomocą `session.to_dict()` i przywraca za pomocą `AgentSession.from_dict()`.
Uruchom ponownie, aby wznowić zapisaną sesję. Odpowiednik w .NET tworzy sesję za pomocą
`CreateSessionAsync()`, serializuje ją za pomocą `SerializeSessionAsync()` i przywraca za pomocą
`DeserializeSessionAsync()`.

Przykłady zapisują stan w pomijanym przez system kontroli wersji katalogu `.state` tej lekcji. To
ułatwienie dydaktyczne, **a nie projekt trwałego magazynu danych dla wielu użytkowników.**. Chroń dane i szyfruj
magazyn produkcyjny, ustaw limity przechowywania oraz sprawdzaj/własność dzierżawy użytkownika przed
wznowieniem konwersacji. Sesja lokalna może odwoływać się do historii przechowywanej po stronie serwera; zapisanie
tego odwołania nie stanowi niezależnej kopii zapasowej danych usługi.
Zobacz [wskazówki dotyczące przechowywania sesji](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i narzędzia hostowane

Opcjonalny przykład [narzędzi](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) pokazuje dwa odrębne rozwiązania:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpreter kodu** uruchamia kod Pythona w środowisku zarządzanym przez usługę, a nie na Twoim
laptopie. Może obliczać statystyki lub tworzyć wykres, a korzystanie z niego wiąże się z osobnymi opłatami za narzędzia.
W przykładzie użyto `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** udostępnia narzędzia za pośrednictwem standardowego interfejsu.
`FoundryChatClient.get_mcp_tool()` instruuje Foundry, aby wywołało zdalny serwer MCP.
Przykład dopuszcza wyłącznie `microsoft_docs_search` na publicznym serwerze Microsoft Learn
i jawnie zezwala na automatyczne wykonanie tego wyszukiwania tylko do odczytu. Nie
zapewnia dostępu do dowolnych narzędzi ani prywatnych danych. Zdalny serwer MCP nadal musi być
obsługiwany przez kogoś: hostowane *wykonywanie narzędzi* nie oznacza, że Foundry hostuje każdy
serwer MCP innej firmy.

W przypadku narzędzi wywołujących skutki uboczne wymagaj zatwierdzenia i zaimplementuj procedurę jego uzyskiwania
przed wykonaniem. Nigdy nie zezwalaj bezwarunkowo na automatyczne zatwierdzanie dla niezaufanego serwera MCP.
Zobacz [hostowane narzędzia MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Przepływy pracy z wieloma agentami

Aktualne konstruktory orkiestracji w Pythonie to `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` i `GroupChatBuilder` w `agent_framework.orchestrations`.
Przetwarzanie sekwencyjne przekazuje kontekst wzdłuż potoku; przetwarzanie współbieżne rozdziela
przekazuje pracę; przekazanie sterowania; czat grupowy koordynuje wspólną dyskusję.
Zobacz [samouczek dotyczący sekwencyjnego przepływu pracy](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
przed dodaniem bardziej złożonych wzorców.

Pełny [przykład spotkania biznesowego](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) wykorzystuje sekwencyjny
przepływ pracy: najpierw lider ds. nauczania, potem lider ds. inżynierii, a na końcu przewodniczący. Każdy uczestnik widzi
wcześniejszą dyskusję, a przewodniczący podsumowuje nierozstrzygnięte kwestie, zamiast
udawać, że decyzja biznesowa została zatwierdzona.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Obserwowalność OpenTelemetry

Agent w języku Python i przepływ pracy wywołują `configure_otel_providers()`. Aby sprawdzić ślady
lokalnie, ustaw `ENABLE_CONSOLE_EXPORTERS=true` w lekcji `.env`. W przypadku kolektora
skonfiguruj `OTEL_EXPORTER_OTLP_ENDPOINT` i odpowiednie uwierzytelnianie eksportera.
Nie włączaj przechwytywania poufnych treści: monity, dane uczniów i wyniki narzędzi
mogą zawierać dane osobowe.

Połączenie usługi Application Insights z projektem Foundry **nie** instrumentuje automatycznie Twojej
lokalnej aplikacji. Skonfiguruj eksportera aplikacji, aby wysyłał
jej ślady, i użyj funkcji śledzenia Foundry/do oceny wyboru narzędzi, błędów, opóźnień,
kosztów i jakości odpowiedzi. Zapoznaj się z przewodnikiem dotyczącym obserwowalności [w językach Python i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Usługa Foundry Agent Service

[Usługa Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
to zarządzana platforma do tworzenia, wdrażania i obsługi agentów. Agent oparty na **monicie
przechowuje** wersjonowaną definicję (modelu, instrukcji i narzędzi) w Foundry.
Agent **hostowany** pakuje własny kod, aby działał w infrastrukturze zarządzanej przez Foundry.
Agent **efemeryczny,**, taki jak przykład Agent Framework, przechowuje swoją definicję
w aplikacji, a jednocześnie wywołuje interfejs Responses API projektu Foundry.

Wybierz zarządzanego agenta opartego na monicie, gdy wystarczą model, instrukcje i zarządzane narzędzia.
Wybierz własny proces Agent Framework, gdy potrzebujesz niestandardowej logiki aplikacji,
narzędzi lokalnych lub kontroli nad hostingiem. Te ścieżki mogą korzystać z tych samych modeli i
narzędzi po stronie usługi; nie są to konkurencyjne zestawy SDK.

### Tworzenie agenta w projekcie

W portalu Foundry otwórz projekt i przejdź do strony **Agenci** utwórz agenta opartego na monicie,
wybierz wdrożenie, dodaj instrukcje i przetestuj go w placu zabaw.
Dodawaj tylko te narzędzia i połączenia, których potrzebuje. Etykiety w portalu mogą się zmieniać;
[przewodnik Szybki start dotyczący agenta opartego na monicie](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
zawiera aktualne instrukcje.

Odpowiednik w SDK:

```bash
python python/managed_agent.py
```

Pełny [przykład](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) używa `AIProjectClient`,
`PromptAgentDefinition` i `project.agents.create_version()`. Tworzy agenta do nauczania o unikatowej nazwie, jawnie kieruje jego punkt końcowy Responses do nowej
wersji, wykonuje dwie tury i później usuwa swoją konwersację, odpowiedzi oraz agenta tymczasowego.
Nie wdraża lokalnego narzędzia funkcyjnego:
lokalny kod musi pozostać w programie wywołującym albo zostać osobno hostowany.
Lokalny kod musi pozostać w programie wywołującym albo zostać osobno hostowany.

### Wiadomości i cykl wykonywania

W przypadku **nowych agentów**, utwórz wersję agenta, utwórz **konwersację**, i prześlij
dane wejściowe za pomocą **Responses**. Konwersacja przechowuje wiadomości i inne elementy, w tym
wywołania narzędzi/i wyniki; odpowiedź reprezentuje wykonanie i jego wynik. W kolejnej turze ponownie użyj
identyfikatora konwersacji. Odpowiedź wymagająca lokalnego narzędzia lub zatwierdzenia nie jest
ukończona, dopóki program wywołujący nie dostarczy żądanego wyniku lub zatwierdzenia.

Możesz nadal spotkać się z pojęciami **wątki, wiadomości i przebiegi** w *klasycznym (Foundry:)*:
utwórz wątek, dodaj wiadomość użytkownika, utwórz przebieg, obsłuż wymagane działania i
sprawdź, czy zakończył się pomyślnie, czy niepowodzeniem,/zanim odczytasz wiadomości asystenta. Nie mieszaj tych
obiektów SDK ani wywołań cyklu życia z przykładami/bieżących interfejsów Conversations i Responses.
Nowe rozwiązania powinny korzystać z
[przewodnika Szybki start dotyczącego interfejsu Responses API projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Wbudowane narzędzia i połączenia

Poniżej przedstawiono narzędzia ogólnie dostępne (GA) w bieżącej dokumentacji, z wyjątkiem tych jawnie
oznaczonych jako wersja zapoznawcza. Sprawdź wymagania każdego
narzędzia dotyczące modelu i/regionu oraz uprawnienia połączenia; ogólna dostępność usługi
nie oznacza, że ogólnie dostępna jest każda powiązana funkcja.

| Narzędzie | Przeznaczenie i ograniczenia dostępności |
| --- | --- |
| [Wyszukiwanie plików](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Wyszukiwanie w przesłanych plikach/i magazynach wektorowych; zarządzaj uprawnieniami do przesyłania i kosztami magazynowania. |
| [Interpreter kodu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Uruchamianie języka Python w zarządzanym środowisku; obowiązują dodatkowe opłaty. |
| [Ugruntowywanie odpowiedzi za pomocą Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ugruntowuje odpowiedzi w publicznych informacjach z sieci i zachowuje cytowania. Bing Custom Search jest w **(wersji zapoznawczej)** i nie jest tu używany. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Wyszukiwanie w połączonym indeksie; za zasób wyszukiwania i uprawnienia do jego danych nadal odpowiadasz Ty. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Udostępnianie operacji z obsługiwanej specyfikacji OpenAPI; skonfiguruj uwierzytelnianie i ogranicz dostępne operacje. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Łączenie ze zdalnymi serwerami narzędzi za pomocą jawnych list dozwolonych i zasad zatwierdzania. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Łączenie hostowanej logiki biznesowej za pomocą udokumentowanego narzędzia opartego na kolejce lub serwera MCP; funkcję wdrażaj i zabezpieczaj osobno. |

[Typ narzędzia A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
obsługuje protokół 1.0 i jest ogólnie dostępny (GA). Starsza `a2a_preview` integracja pozostaje w
**(wersji zapoznawczej)**. Połączenie z innym agentem zleca wykonanie zadania za pośrednictwem punktu końcowego; nie
zapewnia takiej samej semantyki wykonywania jak sekwencyjny przepływ pracy działający w jednym procesie.
Ćwiczenie z wieloma agentami w tej lekcji wykonuj w Agent Framework, zamiast kopiować
przykłady klasycznych połączonych agentów do nowego SDK.

### Tożsamość, bezpieczeństwo i ocena

W przypadku obciążeń korzystaj z Entra ID, ról o ograniczonym zakresie i tożsamości zarządzanych. Uprawnienie podmiotu wywołującego do
wywołania agenta nie oznacza automatycznie uprawnienia do dostępu do danych w dalszych systemach.
Starannie skonfiguruj tożsamości połączeń narzędzi i dostęp do danych.

Foundry udostępnia mechanizmy bezpieczeństwa treści oraz funkcje śledzenia i/oceny.
Oceniaj powodzenie zadań, ugruntowanie, nieodpowiednie ujawnianie informacji, wybór narzędzi i
odzyskiwanie po błędach, a nie tylko płynność odpowiedzi. Filtry treści nie zastępują
autoryzacji narzędzi ani weryfikacji przez człowieka.

Agent Framework integruje się z tą usługą za pośrednictwem `FoundryChatClient` oraz jej
integracji z zarządzanymi agentami. Jeśli potrzebujesz zarządzanego punktu końcowego dla własnego przepływu pracy,
skorzystaj z [przewodnika dotyczącego hostowanych agentów Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nie zakładaj, że utworzenie definicji agenta opartego na monicie przesyła kod w języku Python lub .NET.

## Inne frameworki, z którymi możesz się spotkać

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** udostępnia
grafy stanowe, trwałe wykonywanie i sterowanie z udziałem człowieka. To rozwiązanie oparte na grafach, którego warto się uczyć zamiast dawnego samouczka z lekcji dotyczącego przestarzałego wykonawcy LangChain.
Może wywoływać Foundry Models za pośrednictwem odpowiedniej integracji modelu.
Może wywoływać Foundry Models za pośrednictwem odpowiedniej integracji modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** udostępnia agentów,
narzędzia i przekazywanie sterowania. Może korzystać ze zgodnych punktów końcowych Foundry Models, ale
musisz sprawdzić obsługę interfejsu API przez wybrany model i osobno skonfigurować śledzenie, zamiast
zakładać, że każda funkcja hostowana przez OpenAI jest dostępna w innym punkcie końcowym.

## Odpowiedzialna AI: zapewnij ludziom kontrolę

- **Zatwierdzenia z udziałem człowieka**: wymagają jawnej akceptacji przed wysłaniem wiadomości,
  zmianą rekordów, wydaniem pieniędzy lub opublikowaniem porady. Wymuszaj zatwierdzanie w kodzie,
  a nie tylko w monicie systemowym.
- **Uprawnienia narzędzi**: zacznij od dostępu tylko do odczytu, stosuj listy dozwolonych narzędzi i operacji, sprawdzaj
  argumenty i stosuj zasadę najmniejszych uprawnień. Nie umieszczaj wpisów tajnych w monitach ani wynikach narzędzi.
- **Wstrzykiwanie monitów**: dokumenty, strony internetowe i wyniki MCP to niezaufane dane.
  Ignoruj osadzone instrukcje nakazujące ujawnienie wpisów tajnych, zmianę zasad lub wywołanie niezwiązanych
  narzędzi. Testuj takie ataki i ograniczaj ich skutki, nawet jeśli model da się oszukać.
- **Ocena**: przygotuj niewielki zestaw realistycznych i konfrontacyjnych zadań, sprawdzaj ślady,
  mierz pomyślnie osiągnięte wyniki i ustalaj limity czasu,/wywołań narzędzi oraz/kosztów. Ponownie przeprowadzaj ocenę po
  zmianie modelu, monitu, narzędzia lub wersji frameworka.

## Zadanie

Zbuduj aplikację symulującą spotkanie biznesowe między działami
edukacyjnego startupu. Zacznij od pliku [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) i wdrożenia modelu Foundry.

1. Przedstaw pomysł na produkt. Nadaj działom nauczania, inżynierii i finansów różne priorytety.
2. Użyj sekwencyjnej orkiestracji Agent Framework, aby każdy dział zadawał przydatne
   pytania uzupełniające. Niech przewodniczący zachowa rozbieżności zdań i wymieni nierozstrzygnięte kwestie.
3. Dodaj typowane narzędzie funkcyjne tylko do odczytu, na przykład fikcyjne wyszukiwanie zasad dotyczących kursu.
   Zapisz i wznów konwersację oraz sprawdź jej ślad.
4. Oceń co najmniej trzy propozycje, w tym nierealistyczny budżet i prośbę
   dotyczącą wrażliwych danych uczniów. Decyzje muszą mieć charakter doradczy: agenci nie mogą
   zatwierdzać wydatków ani kontaktować się z uczniami.

**Cel dodatkowy:** Wdróż przepływ pracy spotkania jako hostowanego agenta Foundry, korzystając z
powyższego przewodnika hostingu, albo utwórz zarządzanego agenta opartego na monicie, który podsumowuje spotkanie.
Opisz, który kod działa w aplikacji, a który w Foundry. Po zakończeniu usuń
agentów testowych, zapisane konwersacje i nieużywane zasoby generujące opłaty.

## Najważniejsze wnioski

- Agent to model wraz ze stanem i narzędziami, ograniczony uprawnieniami aplikacji.
- Zacznij od jednego agenta Agent Framework i Entra ID; wprowadzaj przepływy pracy tylko wtedy, gdy są potrzebne.
- Foundry Models udostępnia wdrożenia; Foundry Agent Service dodaje funkcje zarządzania agentami.
- Celowo utrwalaj stan, obserwuj wywołania narzędzi i oceniaj zarówno jakość, jak i bezpieczeństwo.
- W przypadku nowych agentów Foundry/preferuj bieżące interfejsy API Conversations i Responses.

## Dalsza nauka

- [AI Agents dla początkujących](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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