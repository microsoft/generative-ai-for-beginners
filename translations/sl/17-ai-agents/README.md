[![Videoposnetek lekcije o agentih UI (posnet pred to posodobitvijo decembra 2026)](../../../translated_images/sl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Ustvarjanje agentov UI

## Uvod

Agenti UI združujejo jezikovni model z orodji in stanjem pogovora. Namesto da le
predlagajo, kaj storiti, lahko izberejo razpoložljivo orodje, pregledajo njegov rezultat in
se odločijo, kaj storiti naslednje. Vi kot razvijalec določite, katera dejanja lahko izvedejo.

Ta lekcija obravnava tri dopolnjujoče se gradnike na Microsoftovi platformi:

- **Microsoft Agent Framework**: za pisanje in orkestriranje agentov v Pythonu ali .NET.
- **Foundry Agent Service**: za uporabo upravljane storitve za definicije agentov, pogovore in orodja.
- **Microsoft Foundry Models**: za iskanje in uvajanje modelov, ki jih kličejo vaši agenti.

Izvirni videoposnetek predstavlja starejša ogrodja. Za
trenutno implementacijo sledite spodnjim primerom. Podatki o izdelkih in paketih so bili preverjeni **4. decembra 2026**.

## Cilji učenja

Po tej lekciji boste znali:

- Pojasniti **LLM + stanje + orodja** kot definicijo agenta.
- Ustvariti agenta Agent Framework s tipiziranim funkcijskim orodjem in preverjanjem pristnosti Microsoft Entra ID.
- Ohranjati stanje pogovora in usklajevati več agentov.
- Izbrati med izvajanjem lastne aplikacije agenta in uporabo storitve Foundry Agent Service.
- Oceniti vedenje agenta ter zaščititi orodja z dovoljenji in človeško odobritvijo.

## Kaj so agenti UI?

**Agenti UI omogočajo velikim jezikovnim modelom (LLM-ji) izvajanje nalog, tako da jim omogočijo dostop
do stanja in orodij.**

![Agent združuje jezikovni model, stanje pogovora in orodja za izvajanje dejanj na uporabnikovo zahtevo.](../../../translated_images/sl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Velik jezikovni model** – Model razume zahtevo in predlaga naslednje dejanje.
Privzeto besedilo tečaja je `gpt-6-luna` (različica Azure `2026-09-22`), uvedena pod
imenom po vaši izbiri. Njena objavljena upokojitev je **11. marec 2028**. Oznaka GA ne
zagotavlja dostopa v vseh regijah, združljivosti z orodji ali šestmesečnega jamstva.
Upoštevajte [pregled življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
in nato v svoji uvedbi preverite orodja agenta in stanje pogovora iz te lekcije.
Za sklepanje z orodji uporabite Responses; klici funkcij Chat Completions zahtevajo
`reasoning_effort="none"` za ta model.

**Stanje** – Zgodovina pogovora, rezultati orodij in podatki aplikacije zagotavljajo kontekst
za naslednji korak. Stanje ni isto kot učenje modela in se ne
ohrani samodejno po ponovnem zagonu procesa.

**Orodja** – Funkcije, iskalne storitve, API-ji ali drugi agenti izvajajo določene naloge.
Model zahteva klic orodja; vaša aplikacija ali storitev ga izvede.
Če modelu omogočite uporabo orodja, to še ne pomeni, da lahko zaobide nadzor dostopa vaše aplikacije.

## Kdaj uporabiti agente

Agenti so uporabni, kadar je naslednji korak odvisen od informacij, odkritih med izvajanjem naloge.
Pomočnik za izobraževanje lahko pridobi navodila za tečaj, preveri predpogoje lekcije in
učencu zastavi pojasnjevalno vprašanje. Agent za podporo lahko diagnosticira težavo in pripravi
zahtevek, ki ga odobri oseba.

Za vnaprej določene izračune ali predvidljivo zaporedje uporabite običajno kodo. Če potrebujete le odgovor, utemeljen na dokumentih, uporabite pridobivanje podatkov in
en sam klic modela. Več agentov poveča zakasnitev, stroške in možnosti za napake: začnite z enim in dodajte druge le z jasnim razlogom.
več agentov doda zakasnitev, stroške in možnosti za napake: začnite z enim in dodajte druge le z jasnim razlogom.

| Vaša potreba | Primerna začetna možnost | Kaj upravljate |
| --- | --- | --- |
| Logika v Pythonu po meri//.NET, izrecni poteki dela in lokalna orodja | Microsoft Agent Framework | Vašo aplikacijo, gostovanje, shranjevanje stanja in telemetrijo |
| Upravljane definicije agentov, orodja na strani storitve in pogovore | Foundry Agent Service | Konfiguracijo agentov, dostop, vrednotenja in povezane vire; Foundry upravlja storitev agentov |
| Obstoječa aplikacija, ki temelji na grafih, ali drug ekosistem | Druga ogrodja, kot je LangGraph | Vašo aplikacijo in integracije ogrodja; Foundry lahko še vedno zagotavlja modele |

Te možnosti se medsebojno ne izključujejo. Agent Framework lahko kliče Foundry Agent Service,
kodo Agent Framework pa je mogoče zapakirati kot agenta, ki gostuje v Foundryju.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ponuja katalog modelov Microsofta, OpenAI in drugih ponudnikov. Na kartici
modela preverite licenco, življenjski cikel, podprte API-je, klicanje orodij, regije in cene.
Ne predpostavljajte, da bo zamenjava imena modela ohranila enako vedenje agenta.

### Uvedba modela in preverjanje pristnosti

1. Upoštevajte [navodila za nastavitev ponudnika v tečaju](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   in [hitri začetek za vir Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   za ustvarjanje vira in projekta Foundry v svoji naročnini Azure.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   izberite `gpt-6-luna` različico `2026-09-22` in jo uvedite z razpoložljivo uvedbo **Global Standard** .
   Zabeležite si **ime uvedbe**, in ne le ID-ja modela iz kataloga.
3. Kopirajte **končno točko projekta** s pozdravne strani projekta/Pregled. Videti je tako:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Skrbnika prosite za vlogo **Foundry User** na ustreznem obsegu Foundry (ki se je prej imenovala **Azure AI User**) za klicanje modelov in agentov. Za ustvarjanje virov ali uvedb so potrebna dodatna
   dovoljenja; glejte
   predpogoje hitrega začetka [za več informacij.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Namestite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   zaženite `az login`in z ukazom izberite želeno naročnino `az account set --subscription <subscription-id>`.
   Primeri uporabljajo `AzureCliCredential` lokalno. V Azure raje uporabite namensko
   konfigurirano upravljano identiteto namesto seje CLI razvijalca.

> [!IMPORTANT]
> Foundry omogoča preprosto raziskovanje modelov, **ne zagotavlja pa brezplačnega sklepanja**.
> Pred zagonom primerov preverite upravičenost do preizkusne različice, obračunavanje naročnine, stroške modelov in orodij ter kvote.
> Določite proračun in odstranite vire, ki jih ne potrebujete več.

### Razumevanje možnosti uvedbe

**API brez strežnika** pomeni, da Microsoft upravlja infrastrukturo za sklepanje. V okviru te
možnosti **Standard** uvedbe zaračunavajo porabo na žeton, medtem ko **Provisioned** uvedbe
z rezervirano zmogljivostjo zagotavljajo prepustnost. Možnosti Global, Data Zone in glede na geografsko območje vplivajo na
to, kje se izvaja sklepanje. Za to vajo zmogljivost Provisioned običajno ni potrebna.
Upravljano računalništvo je ločena možnost za modele, ki potrebujejo namensko računsko zmogljivost.
Glejte [primerjavo vrst uvedb](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, z različico `2025-11-18`je splošno razpoložljiv (GA) in izbira med podprtimi osnovnimi
modeli. Ne nadomešča preverjanja združljivosti orodij ali vrednotenja rezultatov.
Za to lekcijo uporabite določeno uvedbo, da boste lažje razlagali primerjave.

> [!NOTE]
> **Ste prej uporabljali GitHub Models? Takole preklopite.** Storitev je bila ukinjena
> **30. julija 2026**, vključno z njenim API-jem za sklepanje. Ustvarite projekt Foundry, uvedite
> model, zamenjajte končno točko in star žeton za dostop do modela nadomestite s preverjanjem pristnosti Entra ID.
> Odstranite staro skrivnost za dostop do modela iz okolja.
> Glejte [uradni vodnik za migracijo](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Naslednje je primerjava za migracijo, **ne izvedljiv primer stare rešitve**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Celoten [primer dostopa do modela](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) naloži `.env`, izvede preverjanje pristnosti,
pokliče uvedeni model in zapre odjemalce. Končne točke projekta in vira
se razlikujejo: poti projekta ne dodajajte končni točki vira na pamet.

**Druga možnost: ključ API-ja:** obstoječi vzorci iz tečaja, ki uporabljajo končno točko vira `/openai/v1/`
lahko posredujejo ključ iz `AZURE_INFERENCE_CREDENTIAL` odjemalcu OpenAI.
To tukaj ni privzeta možnost. Ključa ne posredujte kot poverilnice Entra in ne predpostavljajte, da
ključ vira omogoča dostop do API-jev za upravljanje agentov projekta.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je Microsoftovo odprtokodno ogrodje za agente in poteke dela z več agenti v Pythonu in
.NET. Za to lekcijo je priporočeno Microsoftovo začetno ogrodje za razvoj na podlagi kode.
Ogrodje se izvaja v vaši aplikaciji; njegova izbira ne pomeni samodejnega gostovanja vaše
kode ali trajne hrambe vašega stanja.

### Nastavitev za to lekcijo

Za novo okolje uporabite **Python 3.14.11** ; **Python 3.12** je najnižja različica, ki jo podpira tečaj.
Pripete pakete Agent Framework iz te lekcije namestite v ločeno navidezno
okolje in jih ne mešajte z odvisnostmi v korenu tečaja.

V mapi `17-ai-agents`ustvarite in aktivirajte navidezno okolje po navodilih za
[lokalno nastavitev](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)in nato zaženite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v `.env` **v tej mapi lekcije**, ter nato nastavite
`FOUNDRY_PROJECT_ENDPOINT` in `FOUNDRY_MODEL` na končno točko projekta in ime uvedbe
modela. Ključ API-ja za model ni potreben. Skripti Python naložita točno to datoteko, ne da bi
prepisali obstoječe spremenljivke okolja.

Primeri uporabljajo pripeti različici `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` in
`python-dotenv==1.2.4`. Pred nadgradnjo preverite
[paket PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
in [izvorni repozitorij](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, saj različice paketov niso vse enake.

### En agent s tipiziranim funkcijskim orodjem

Zaženite celoten [primer za Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vrne kratka in jasno označena
izmišljena izobraževalna pravila. Dekorator, `@tool` anotacija parametra in docstring
modelu opišejo orodje. `FoundryChatClient` se poveže z vašim projektom prek
`AzureCliCredential`; `Agent` in upravlja zanko klicev orodij.

To je orodje samo za branje s fiksno vsebino, ne pa sprotna storitev za šolska pravila.
V resnični aplikaciji preverite argumente orodja in znotraj orodja uveljavite
dovoljenja prijavljenega uporabnika, neodvisno od navodil modela.

Za ustrezen primer .NET namestite **.NET SDK 8 ali novejši**, in nato v mapi
`17-ai-agents`zaženite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) uporablja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` in `DefaultAzureCredential`, ter naloži isto lekcijo `.env`.
Datoteka [projekta](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) pripne različico `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 in `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
vključuje odvisnosti osnovnega ogrodja Agent Framework.

### Niti, seje in trajna hramba

Starejše vadnice vsebnik pogovora imenujejo *nit*. V trenutnem API-ju ogrodja Agent
Framework je to **AgentSession**. Sejo uporabite znova za več korakov; sicer
nadaljevanje morda ne bo imelo konteksta.

Primer za Python ustvari sejo z uporabo `agent.create_session()`, izvede dva koraka,
jo serializira z uporabo `session.to_dict()` in obnovi z uporabo `AgentSession.from_dict()`.
Zaženite ga znova, da nadaljujete shranjeno sejo. Ustrezni primer za .NET ustvari sejo z uporabo
`CreateSessionAsync()`, jo serializira z uporabo `SerializeSessionAsync()` in obnovi z uporabo
`DeserializeSessionAsync()`.

Primeri shranijo stanje v prezrto mapo `.state` lekcije. To je
priročno za poučevanje, **ne pa zasnova za trajno hrambo podatkov več uporabnikov**. Zaščitite in šifrirajte
shrambo za produkcijo, določite omejitve hrambe in preverite lastništvo uporabnika in/najemnika, preden
nadaljujete pogovor. Lokalna seja se lahko sklicuje na zgodovino na strani strežnika; shranjevanje
tega sklica ni neodvisna varnostna kopija podatkov storitve.
Glejte [navodila za shranjevanje sej](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP in gostovana orodja

Izbirni [primer orodij](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dve različni možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Tolmač kode** izvaja Python v okolju, ki ga upravlja storitev, ne pa na vašem
prenosniku. Izračuna lahko statistiko ali ustvari grafikon, stroški orodja pa se obračunajo ločeno.
Primer uporablja `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** omogoča uporabo orodij prek standardnega vmesnika.
`FoundryChatClient.get_mcp_tool()` naroči Foundryju, naj pokliče oddaljeni strežnik MCP.
Primer dovoljuje samo `microsoft_docs_search` na javnem strežniku Microsoft Learn
in izrecno dovoljuje samodejno izvajanje tega iskanja, ki je samo za branje. Ne
omogoča dostopa do poljubnih orodij ali zasebnih podatkov. Oddaljeni strežnik MCP mora še vedno
nekdo upravljati: gostujoče *izvajanje orodij* ne pomeni, da Foundry gosti vsak
strežnik MCP drugega ponudnika.

Za orodja s stranskimi učinki zahtevajte odobritev in pred izvajanjem izvedite celoten postopek odobritve.
Nikoli ne uporabljajte splošne samodejne odobritve za nezaupanja vreden strežnik MCP.
Glejte [gostovana orodja MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Poteki dela z več agenti

Trenutni gradniki za orkestriranje v Pythonu so `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` in `GroupChatBuilder` v `agent_framework.orchestrations`.
Zaporedna obdelava prenaša kontekst po cevovodu; sočasna obdelava razpošlje
izvedbo; predaja prenese nadzor; skupinski klepet usklajuje skupno razpravo.
Oglejte si [vadnico o zaporednem poteku dela](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
preden dodate bolj zapletene vzorce.

Celoten [primer poslovnega sestanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) uporablja zaporedni
potek dela: vodja poučevanja, vodja inženiringa in nato predsedujoči. Vsak udeleženec vidi
prejšnjo razpravo, predsedujoči pa povzame nerešena vprašanja, namesto da bi
se pretvarjal, da je bila poslovna odločitev odobrena.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Opazljivost OpenTelemetry

Pythonov agent in potek dela pokličeta `configure_otel_providers()`. Če želite pregledati sledi
lokalno, nastavite `ENABLE_CONSOLE_EXPORTERS=true` v lekciji `.env`. Za zbiralnik
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` in ustrezno preverjanje pristnosti izvoznikov.
Zajem občutljive vsebine pustite onemogočen: pozivi, podatki udeležencev in rezultati orodij
lahko vsebujejo osebne podatke.

Povezava storitve Application Insights s projektom Foundry **ne** instrumentira vaše
lokalne aplikacije samodejno. Konfigurirajte izvoznik aplikacije, da pošilja njene
sledi, in uporabite vrednotenje sledenja v Foundry/za pregled izbire orodij, napak, zakasnitve,
stroškov in kakovosti odgovorov. Upoštevajte vodnik za opazljivost za [Python in .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Storitev Foundry Agent Service

[Storitev Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je upravljana platforma za gradnjo, uvajanje in upravljanje agentov. Agent s **pozivom
shranjuje** različico definicije, (modelom, navodili in orodji) v Foundryju.
Gostovani **agent** zapakira vašo lastno kodo za izvajanje v infrastrukturi, ki jo upravlja Foundry.
Prehodni **agent**, kot v našem primeru Agent Framework, ohrani definicijo
v vaši aplikaciji, medtem ko kliče API Responses projekta Foundry.

Upravljanega agenta s pozivom izberite, kadar zadostujejo model, navodila in upravljana orodja.
Izberite svoj proces Agent Framework, kadar potrebujete logiko po meri v aplikaciji, lokalna orodja ali nadzor nad gostovanjem.
Ti načini lahko uporabljajo iste modele in orodja na strani storitve; ne gre za konkurenčne SDK-je.
gre za konkurenčne SDK-je.

### Ustvarite agenta v projektu

Na portalu Foundry odprite svoj projekt in njegovo stran **Agenti** ter ustvarite agenta s pozivom,
izberite svojo uvedbo, dodajte navodila in ga preizkusite v igrišču.
Dodajte samo orodja in povezave, ki jih potrebuje. Oznake portala se lahko spremenijo;
[hitri začetek za agenta s pozivom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
vsebuje najnovejša navodila.

Enakovreden primer za SDK:

```bash
python python/managed_agent.py
```

Ta [celoten primer](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) uporablja `AIProjectClient`,
`PromptAgentDefinition` in `project.agents.create_version()`. Ustvari
edinstveno poimenovanega agenta za poučevanje, izrecno usmeri njegovo končno točko Responses na novo
različico, izvede dva koraka ter nato izbriše pogovor, odgovore in začasnega agenta
ter ne uvede vaše lokalne funkcije orodja:
lokalna koda mora ostati v kličoči aplikaciji ali biti gostovana ločeno.

### Sporočila in življenjski cikel izvajanja

Za **nove agente**, ustvarite različico agenta, pogovor **in**, pošljite
vhod z uporabo API-ja **Responses**. Pogovor shranjuje sporočila in druge elemente, vključno z rezultati
klicev orodij/; odgovor predstavlja izvedbo in njen rezultat. Za nadaljevanje znova uporabite
ID pogovora. Odgovor, ki zahteva lokalno orodje ali odobritev, ni
dokončan, dokler kličoča aplikacija ne posreduje zahtevanega rezultata ali odobritve.

Morda boste še vedno naleteli na **niti, sporočila in izvajanja** v *klasičnem (Foundryju:)*:
ustvarite nit, dodajte uporabniško sporočilo, ustvarite izvajanje, obravnavajte zahtevana dejanja in
preverite, ali se je izvajanje zaključilo/ali končalo z napako, preden preberete sporočila pomočnika. Teh predmetov SDK-ja
ali klicev življenjskega cikla ne mešajte s trenutnimi primeri API-jev/Conversations in Responses.
Nov razvoj tukaj temelji na
[hitrem začetku za API Responses projekta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vgrajena orodja in povezave

Naslednje poti orodij so v trenutni dokumentaciji splošno dostopne, razen kjer je izrecno
označeno kot predogled. Preverite zahteve glede modela za posamezno
orodje,/regije in dovoljenj za povezavo; splošna dostopnost storitve
ne pomeni, da so splošno dostopne tudi vse povezane funkcije.

| Orodje | Namen in omejitve razpoložljivosti |
| --- | --- |
| [Iskanje po datotekah](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje podatkov iz naloženih datotek/in vektorskih shramb; upravljajte dovoljenja za nalaganje in stroške shranjevanja. |
| [Tolmač kode](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvajanje Pythona v upravljanem okolju; zaračunajo se dodatni stroški. |
| [Utemeljevanje z iskanjem Bing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljite odgovore z javnimi spletnimi informacijami in ohranite navedke virov. Bing Custom Search je v **(predogledu)** in ga tukaj ne uporabljamo. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje podatkov iz povezanega iskalnega indeksa; za iskalni vir in dovoljenja za njegove podatke ste še vedno odgovorni vi. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Razkrijte operacije iz podprte specifikacije OpenAPI; konfigurirajte preverjanje pristnosti in omejite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povežite oddaljene strežnike orodij z izrecnimi seznami dovoljenih orodij in pravilniki odobritve. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povežite svojo gostovano poslovno logiko prek dokumentiranega orodja, ki temelji na čakalni vrsti, ali strežnika MCP; funkcijo uvedite in zavarujte ločeno. |

[Vrsta orodja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podpira protokol 1.0 in je splošno dostopna. Starejša `a2a_preview` integracija je še vedno v
**(predogledu)**. S povezovanjem drugega agenta se delo prenese prek končne točke; to
ne zagotavlja enake semantike izvajanja kot zaporedni potek dela znotraj procesa.
Vajo z več agenti v tej lekciji izvedite z Agent Framework, namesto da kopirate
primere klasičnih povezanih agentov v novi SDK.

### Identiteta, varnost in vrednotenje

Za delovne obremenitve uporabite Entra ID, vloge z omejenim obsegom in upravljane identitete. Pravica kličoče aplikacije do
klica agenta ne dovoljuje samodejno dostopa do podatkov v nadaljnjih sistemih.
Identitete povezav orodij in dostop do podatkov konfigurirajte premišljeno.

Foundry zagotavlja varnostne mehanizme za vsebino ter sledenje in/zmožnosti vrednotenja.
Vrednotite uspešnost pri opravilih, utemeljenost, neprimerno razkrivanje, izbiro orodij in
obnovitev po napakah, ne le tekočih odgovorov. Filtri vsebine ne nadomeščajo
pooblastil za orodja ali človeškega pregleda.

Agent Framework se s to storitvijo povezuje prek `FoundryChatClient` in svojih
integracij z upravljanimi agenti. Če za svoj potek dela potrebujete upravljano končno točko,
upoštevajte [vodnik za gostovane agente Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
in ne predpostavljajte, da ustvarjanje definicije agenta s pozivom naloži kodo Python ali .NET.

## Drugi ogrodji, na katera lahko naletite

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** omogoča
grafe s stanjem, trajno izvajanje in nadzor človeka v zanki. To je možnost, ki temelji na grafih,
ki jo lahko spoznate namesto nekdanje vadnice te lekcije o zastarelem izvajalniku LangChain.
Z ustrezno integracijo modela lahko kliče Foundry Models.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** omogoča agente,
orodja in predaje. Uporablja lahko združljive končne točke Foundry Models, vendar morate
preveriti podporo izbranega modela za API in ločeno konfigurirati sledenje; ne
predpostavljajte, da so vse zmogljivosti gostovanja OpenAI na voljo tudi na drugi končni točki.

## Odgovorna UI: ohranite nadzor ljudi

- **Odobritve človeka v zanki**: zahtevajo izrecno odobritev pred pošiljanjem sporočil,
  spreminjanjem zapisov, porabo denarja ali objavo nasvetov. Odobritev uveljavite v kodi,
  ne le v sistemskem pozivu.
- **Dovoljenja orodij**: začnite z dostopom samo za branje, določite seznam dovoljenih orodij in operacij ter preverjajte
  argumente in uveljavljajte načelo najmanjših pravic. Skrivnosti hranite zunaj pozivov in izhodov orodij.
- **Vbrizgavanje pozivov**: dokumenti, spletne strani in rezultati MCP so nezaupanja vredni podatki.
  Prezrite vdelana navodila za razkritje skrivnosti, spreminjanje pravilnikov ali klicanje nepovezanih
  orodij. Preizkusite te napade in omejite njihove posledice, tudi če je model zaveden.
- **Vrednotenje**: ustvarite majhen nabor realističnih in nasprotniških opravil, preglejte sledi,
  merite uspešno izvedene naloge in določite omejitve časa, števila/klicev orodij in/stroškov. Po vsaki spremembi
  različice modela, poziva, orodja ali ogrodja znova izvedite vrednotenje.

## Naloga

Ustvarite aplikacijo, ki simulira poslovni sestanek med oddelki
izobraževalnega zagonskega podjetja. Začnite z datoteko [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) in uvedbo modela Foundry.

1. Predstavite zamisel za izdelek. Poučevanju, inženiringu in financam določite različne prednostne naloge.
2. Uporabite zaporedno orkestracijo Agent Framework, da vsak oddelek zastavi koristna
   dodatna vprašanja. Predsedujoči naj ohrani nesoglasja in našteje neodgovorjena vprašanja.
3. Dodajte tipizirano funkcijsko orodje samo za branje, na primer za iskanje izmišljene politike tečaja.
   Shranite pogovor in nadaljujte z njim ter preglejte njegovo sled.
4. Ocenite vsaj tri zamisli, vključno z nerealnim proračunom in zahtevo,
   ki vključuje občutljive podatke udeležencev. Odločitve naj ostanejo svetovalne: agenti ne smejo
   odobravati porabe denarja ali kontaktirati udeležencev.

**Dodatni izziv:** Uvedite potek dela sestanka kot gostovanega agenta Foundry po zgornjem
vodniku za gostovanje ali ustvarite upravljanega agenta s pozivom, ki povzame sestanek.
Dokumentirajte, katera koda se izvaja v vaši aplikaciji in katera v Foundryju. Ko končate, odstranite
preskusne agente, shranjene pogovore in neuporabljene vire, za katere se zaračunava uporaba.

## Ključne ugotovitve

- Agent je model s stanjem in orodji, omejenimi z dovoljenji vaše aplikacije.
- Začnite z enim agentom Agent Framework in Entra ID; poteke dela dodajte šele, ko jih potrebujete.
- Foundry Models zagotavlja uvedbe; Foundry Agent Service dodaja upravljane zmogljivosti agentov.
- Stanje shranjujte premišljeno, spremljajte klice orodij ter vrednotite kakovost in varnost.
- Za nove agente Foundry raje uporabite API-ja/Conversations in Responses.

## Nadaljnje učenje

- [Umetna inteligenca za začetnike](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->