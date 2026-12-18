[![Videoposnetek lekcije o agentih UI (posnet pred to posodobitvijo decembra 2026)](../../../translated_images/sl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Ustvarjanje agentov UI

## Uvod

Agenti UI združujejo jezikovni model z orodji in stanjem pogovora. Namesto da bi le
predlagal, kaj storiti, lahko agent izbere razpoložljivo orodje, pregleda njegov rezultat in
se odloči, kaj storiti naslednje. Vi kot razvijalec določite, katera dejanja lahko izvede.

Ta lekcija obravnava tri dopolnjujoče se gradnike na Microsoftovi platformi:

- **Microsoft Agent Framework**: za pisanje in orkestracijo agentov v Pythonu ali .NET.
- **Foundry Agent Service**: za uporabo upravljane storitve za definicije agentov, pogovore in orodja.
- **Microsoft Foundry Models**: za odkrivanje in uvajanje modelov, ki jih kličejo vaši agenti.

Izvirni videoposnetek predstavlja starejša ogrodja. Za
trenutno implementacijo sledite spodnjim primerom. Informacije o izdelkih in paketih so bile preverjene **4. decembra 2026**.

## Cilji učenja

Po tej lekciji boste znali:

- razložiti **LLM + stanje + orodja** kot opredelitev agenta.
- Ustvariti agenta Agent Framework s tipiziranim funkcijskim orodjem in preverjanjem pristnosti Microsoft Entra ID.
- Ohraniti stanje pogovora in usklajevati več agentov.
- Izbrati med izvajanjem lastne aplikacije agenta in uporabo Foundry Agent Service.
- Oceniti vedenje agenta ter zaščititi orodja z dovoljenji in odobritvijo človeka.

## Kaj so agenti UI?

**Agenti UI velikim jezikovnim modelom (LLM) omogočajo izvajanje opravil tako, da jim omogočijo dostop
do stanja in orodij.**

![Agent združuje jezikovni model, stanje pogovora in orodja za izvajanje uporabnikove zahteve.](../../../translated_images/sl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veliki jezikovni model** – Model razume zahtevo in predlaga naslednje dejanje.
Primeri v katalogu Foundry vključujejo `gpt-5-mini` (različica `2025-08-07`),
`gpt-5.4-mini` (različica `2026-03-17`) in `Llama-3.3-70B-Instruct`. Ti so
splošno dostopni (GA) v pregledani
[tabeli življenjskega cikla modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Splošna dostopnost ne pomeni, da je model na voljo v vseh regijah ali združljiv z vsakim orodjem. Ta lekcija
uporablja privzeti model tečaja, `gpt-5-mini`, uveden z imenom po vaši izbiri.

**Stanje** – Zgodovina pogovora, rezultati orodij in podatki aplikacije zagotavljajo kontekst
za naslednji obrat. Stanje ni isto kot učenje modela in se ne
ohrani samodejno ob ponovnem zagonu procesa.

**Orodja** – Funkcije, iskalne storitve, API-ji ali drugi agenti izvajajo določena opravila.
Model zahteva klic orodja, vaša aplikacija ali storitev pa ga izvede.
Če modelu omogočite uporabo orodja, to še ne pomeni, da lahko zaobide nadzor dostopa v vaši aplikaciji.

## Kdaj uporabiti agente

Agenti so uporabni, kadar je naslednji korak odvisen od informacij, odkritih med opravilom.
Izobraževalni pomočnik lahko pridobi smernice za predmet, preveri predpogoje za lekcijo in
učencu zastavi dodatno vprašanje. Agent za podporo lahko diagnosticira težavo in pripravi
zahtevek, ki ga odobri človek.

Za nespremenljiv izračun ali predvidljivo zaporedje uporabite običajno kodo. Če potrebujete le odgovor, utemeljen v dokumentih, uporabite pridobivanje informacij in
en sam klic modela. Več agentov poveča zakasnitev, stroške in število možnih napak: začnite z enim in jih dodajte le z jasnim razlogom.
Več agentov poveča zakasnitev, stroške in število možnih napak: začnite z enim in jih dodajte le z jasnim razlogom.

| Vaša potreba | Primerno izhodišče | Kaj upravljate |
| --- | --- | --- |
| Logika po meri v Pythonu/.NET, izrecni poteki dela in lokalna orodja | Microsoft Agent Framework | Vaša aplikacija, gostovanje, shranjevanje stanja in telemetrija |
| Upravljane definicije agentov, orodja na strani storitve in pogovori | Foundry Agent Service | Konfiguracija agenta, dostop, vrednotenja in povezani viri; Foundry upravlja storitev agentov |
| Obstoječa aplikacija, zasnovana na grafih, ali drug ekosistem | Druga ogrodja, kot je LangGraph | Vaša aplikacija in integracije ogrodja; Foundry lahko še vedno zagotavlja modele |

Te možnosti se med seboj ne izključujejo. Agent Framework lahko kliče Foundry Agent Service,
kodo Agent Framework pa je mogoče zapakirati kot agenta, gostovanega v Foundryju.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
zagotavlja katalog modelov Microsofta, OpenAI in drugih ponudnikov. Na kartici
modela preverite licenco, življenjski cikel, podprte API-je, klicanje orodij, regije in cene.
Ne predpostavljajte, da bo vedenje agenta ostalo enako, če zamenjate ime modela.

### Uvedba modela in preverjanje pristnosti

1. Upoštevajte [navodila za nastavitev ponudnika v tečaju](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   in [hitri začetek za vir Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   ter v naročnini Azure ustvarite vir in projekt Foundry.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   izberite `gpt-5-mini` in ga uvedite z razpoložljivo uvedbo **Global Standard** .
   Zabeležite si **ime uvedbe**, in ne zgolj ID-ja modela iz kataloga.
3. Kopirajte **končno točko projekta** s pozdravne strani projekta/s pregledom. Videti je takole:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Prosite skrbnika za vlogo **Foundry User** na ustreznem obsegu Foundry (ki se je prej imenovala **Azure AI User**) za priklic modelov in agentov.
   Za ustvarjanje virov ali uvedb so potrebna dodatna
   dovoljenja; glejte [pogoje za hitri začetek](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Namestite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   zaženite `az login`, nato pa izberite želeno naročnino z ukazom `az account set --subscription <subscription-id>`.
   Primeri lokalno uporabljajo `AzureCliCredential` . V Azure raje uporabite namensko
   konfigurirano upravljano identiteto kot sejo CLI razvijalca.

> [!IMPORTANT]
> Foundry omogoča preprosto preizkušanje modelov, **ne zagotavlja pa brezplačnega izvajanja**.
> Pred izvajanjem primerov preverite upravičenost do preizkusa, obračunavanje naročnine, stroške modelov in orodij ter kvote.
> Določite proračun in odstranite vire, ki jih ne potrebujete več.

### Razumevanje možnosti uvedbe

**Brezstrežniški API** pomeni, da Microsoft upravlja infrastrukturo za sklepanje. V okviru te
možnosti **standardne** uvedbe obračunavajo tokene, medtem ko **uvedbe z rezervirano zmogljivostjo** rezervirajo
prepustnost. Globalne možnosti, območja podatkov in geografske možnosti vplivajo na
to, kje se izvaja sklepanje. Rezervirana zmogljivost za to vajo običajno ni potrebna.
Upravljano računsko okolje je ločena možnost za modele, ki potrebujejo namensko računsko okolje.
Glejte [primerjavo vrst uvedb](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Usmerjevalnik modelov**, različica `2025-11-18`, je splošno dostopen in izbira med podprtimi temeljnimi
modeli. Ne nadomešča preverjanja združljivosti z orodji ali vrednotenja rezultatov.
Za to lekcijo uporabite določeno uvedbo, da bodo primerjave lažje razumljive.

> [!NOTE]
> **Ste prej uporabljali GitHub Models? Takole preklopite.** Storitev je bila ukinjena
> **30. julija 2026**, vključno z njenim API-jem za sklepanje. Ustvarite projekt Foundry, uvedite
> model, zamenjajte končno točko in star žeton za dostop do modela zamenjajte s preverjanjem pristnosti Entra ID.
> Odstranite staro skrivnost za dostop do modela iz okolja.
> Glejte [uradni vodnik za selitev](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Sledi primerjava za selitev, **ne pa izvedljiv primer zastarele rešitve**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Celoten [primer dostopa do modela](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) naloži `.env`, preveri pristnost,
pokliče uvedeni model in zapre odjemalce. Končne točke projekta in vira
se razlikujejo: poti projekta ne dodajajte končni točki vira na pamet.

**Možnost z API-ključem:** obstoječi vzorci tečaja, ki uporabljajo `/openai/v1/`
končno točko vira, lahko posredujejo ključ iz `AZURE_INFERENCE_CREDENTIAL` odjemalcu OpenAI.
To tukaj ni privzeta možnost. Ključa ne posredujte kot poverilnice Entra in ne predpostavljajte, da
ključ vira omogoča dostop do API-jev za upravljanje agentov v projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je Microsoftovo odprtokodno ogrodje za agente in poteke dela z več agenti v Pythonu in
.NET. Za to lekcijo je priporočeno izhodišče za razvojno delo, osredotočeno na kodo.
Ogrodje se izvaja v vaši aplikaciji; njegova izbira ne pomeni, da bo vaša
koda samodejno gostovana ali da bo vaše stanje trajno shranjeno.

### Nastavitev za to lekcijo

Za novo okolje uporabite **Python 3.14.11** ; **Python 3.12** je najnižja različica, ki jo tečaj podpira.
Pakete Agent Framework, določene za to lekcijo, namestite v ločeno virtualno
okolje in jih ne mešajte z odvisnostmi korenskega tečaja.

V imeniku `17-ai-agents`, ustvarite in aktivirajte navidezno okolje po navodilih za
[lokalno nastavitev](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), nato zaženite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v `.env` **v imeniku te lekcije**, nato nastavite
`FOUNDRY_PROJECT_ENDPOINT` in `FOUNDRY_MODEL` na končno točko projekta in ime uvedbe
. Ime datoteke. Ključ API-ja modela ni potreben. Skripti Python naložijo točno to datoteko in pri tem
ne prepišejo obstoječih spremenljivk okolja.

Primeri določajo različici `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` in
`python-dotenv==1.2.4`. Pred nadgradnjo preverite
[paket na PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
in [izvorni repozitorij](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, saj različice paketov niso vse enake.

### En sam agent s tipiziranim funkcijskim orodjem

Zaženite celoten [primer v Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vrne majhen, jasno označen
izmišljen pravilnik za izobraževanje. Dekorator, `@tool` opomba tipa parametra in docstring
modelu opišejo orodje. `FoundryChatClient` se poveže s projektom prek
`AzureCliCredential`; `Agent` pa upravlja zanko klicev orodij.

To je orodje samo za branje s fiksno vsebino, ne pa storitev z veljavnimi šolskimi pravilniki.
V pravi aplikaciji preverite argumente orodja in uveljavite dovoljenja
prijavljenega uporabnika znotraj orodja, neodvisno od navodil modela.

Za enakovreden primer v .NET namestite **.NET 8 SDK ali novejši**, nato v imeniku
`17-ai-agents`zaženite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) uporablja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` in `DefaultAzureCredential`, ter naloži isto lekcijo `.env`.
Projektna [datoteka](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) določa različico `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 in `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
vključuje osnovne odvisnosti Agent Framework.

### Niti, seje in trajno shranjevanje

Starejše vadnice za vsebnik pogovora uporabljajo izraz *nit*. V trenutnem API-ju Agent
Framework je to **AgentSession**. Sejo uporabite znova med različnimi obrati; sicer nadaljnji
obrat morda ne bo imel konteksta.

Primer v Pythonu ustvari sejo z uporabo `agent.create_session()`, izvede dva obrata,
jo serializira z uporabo `session.to_dict()` in obnovi z uporabo `AgentSession.from_dict()`.
Znova ga zaženite, da nadaljujete shranjeno sejo. Enakovreden primer v .NET ustvari sejo z uporabo
`CreateSessionAsync()`, jo serializira z uporabo `SerializeSessionAsync()` in obnovi z uporabo
`DeserializeSessionAsync()`.

Primeri shranijo stanje v prezrti imenik `.state` lekcije. To je
pripomoček za učenje, **ne pa zasnova za trajno shranjevanje podatkov več uporabnikov**. Zaščitite in šifrirajte
shrambo v produkciji, določite omejitve hranjenja in pred/nadaljevanjem pogovora preverite lastništvo najemnika.
Lokalna seja se lahko sklicuje na zgodovino na strani strežnika; shranjevanje
tega sklica ni neodvisna varnostna kopija podatkov storitve.
Glejte [navodila za shranjevanje sej](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP in gostovana orodja

Neobvezni [primer z orodji](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dve različni možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Tolmač kode** izvaja Python v okolju, ki ga upravlja storitev, ne pa v vašem
prenosniku. Izračuna lahko statistične podatke ali izdela grafikon; uporaba ima ločene stroške orodja.
Primer uporablja `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** omogoča izpostavljanje orodij prek standardnega vmesnika.
`FoundryChatClient.get_mcp_tool()` sporoča Foundryju, naj pokliče oddaljeni strežnik MCP.
Primer dovoljuje samo `microsoft_docs_search` na javnem strežniku Microsoft Learn
in izrecno dovoli samodejno izvajanje tega iskanja, ki je samo za branje. Ne
omogoča dostopa do poljubnih orodij ali zasebnih podatkov. Oddaljeni strežnik MCP še vedno potrebuje
upravljavca: gostovano *izvajanje orodij* ne pomeni, da Foundry gosti vsak
strežnik MCP drugega ponudnika.

Za orodja s stranskimi učinki zahtevajte odobritev in pred izvajanjem
izvedite celoten postopek odobritve. Za nezaupanja vreden strežnik MCP nikoli ne uporabite splošne samodejne odobritve.
Glejte [gostovana orodja MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Poteki dela z več agenti

Trenutni gradniki za orkestracijo v Pythonu so `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` in `GroupChatBuilder` v `agent_framework.orchestrations`.
Zaporedna obdelava posreduje kontekst po cevovodu; sočasna obdelava razdeli delo
na več nalog; predaja prenese nadzor; skupinski klepet usklajuje skupno razpravo.
Oglejte si [vadnico za zaporedni potek dela](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
preden dodate kompleksnejše vzorce.

Celoten primer [poslovnega sestanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) uporablja zaporedni
potek dela: vodja poučevanja, vodja inženiringa in nato predsedujoči. Vsak udeleženec vidi
predhodno razpravo, predsedujoči pa povzame odprta vprašanja, namesto da bi
se pretvarjal, da je bila poslovna odločitev odobrena.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Opazljivost z OpenTelemetry

Pythonov agent in potek dela prikličeta `configure_otel_providers()`. Če želite pregledati sledi
lokalno, nastavite `ENABLE_CONSOLE_EXPORTERS=true` v lekciji `.env`. Za zbiralnik
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` in ustrezno preverjanje pristnosti izvoznega orodja.
Zajem občutljive vsebine naj ostane onemogočen: pozivi, podatki udeležencev in rezultati orodij
lahko vsebujejo osebne podatke.

Povezava storitve Application Insights s projektom Foundry ne **instrumentira** samodejno vaše
lokalne aplikacije. Izvozno orodje aplikacije konfigurirajte tako, da pošilja svoje
sledi, za pregled izbire orodij, napak, zakasnitve, stroškov in kakovosti odgovorov pa uporabite vrednotenje/sledi v Foundryju.
Upoštevajte vodnik za opazljivost v [Pythonu in .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Storitev Foundry Agent Service

[Storitev Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je upravljana platforma za ustvarjanje, uvajanje in upravljanje agentov. Agent z **pozivom
shranjuje različico definicije** agenta (model, navodila in orodja) v Foundryju.
Gostovani **agent** združi vašo lastno kodo za izvajanje v infrastrukturi, ki jo upravlja Foundry.
Začasni **agent,**, kot je naš primer Agent Framework, pa definicijo ohrani
v vaši aplikaciji, hkrati pa kliče API Responses projekta Foundry.

Izberite upravljani agent s pozivom, kadar zadostujejo model, navodila in upravljana orodja.
Lasten proces Agent Framework izberite, kadar potrebujete logiko aplikacije po meri,
lokalna orodja ali nadzor nad gostovanjem. Te poti lahko uporabljajo iste modele in
orodja na strani storitve; ne gre za konkurenčne SDK-je.

### Ustvarjanje agenta v projektu

V portalu Foundry odprite svoj projekt in njegovo stran **Agenti** ter ustvarite agenta s pozivom,
izberite svojo uvedbo, dodajte navodila in ga preizkusite v peskovniku.
Dodajte samo orodja in povezave, ki jih potrebuje. Oznake v portalu se lahko spremenijo;
[vodnik za hiter začetek z agentom s pozivom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
vsebuje najnovejše korake.

Enakovredni primer za SDK:

```bash
python python/managed_agent.py
```

Celoten [primer](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) uporablja `AIProjectClient`,
`PromptAgentDefinition` in `project.agents.create_version()`. Ustvari
enolično poimenovan učni agent, izrecno usmeri njegovo končno točko Responses na novo
različico, izvede dva kroga in nato izbriše pogovor, odgovore in začasnega agenta.
Lokalnega orodja s funkcijo ne uvede:
lokalna koda mora ostati v klicatelju ali biti gostovana ločeno.

### Sporočila in življenjski cikel izvajanja

Pri **novih agentih**, ustvarite različico agenta, ustvarite **pogovor**, in pošljite
vnos z uporabo **Responses.**. Pogovor shranjuje sporočila in druge elemente, vključno s klici
orodij/in rezultati; odgovor predstavlja izvajanje in njegov izhod. Za nadaljnje sporočilo znova uporabite
ID pogovora. Odgovor, ki zahteva lokalno orodje ali odobritev, ni
dokončan, dokler klicatelj ne posreduje zahtevanega rezultata ali odobritve.

Še vedno lahko naletite na **niti, sporočila in zagone** v *klasičnem Foundryju: (ustvarite nit, dodajte uporabniško sporočilo, ustvarite zagon, obravnavajte zahtevana dejanja in)*:
preverite dokončanje
ali/napako, preden preberete sporočila pomočnika. Teh
objektov SDK ali klicev življenjskega cikla ne mešajte s trenutnimi primeri API-ja/Conversations in Responses.
Nov razvoj tukaj sledi
[vodniku za hiter začetek z API-jem Responses za projekte](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vgrajena orodja in povezave

Naslednje poti orodij so v trenutni dokumentaciji splošno razpoložljive (GA), razen če je izrecno
označeno, da gre za predogled. Preverite zahteve
modela/za orodje glede regije in dovoljenja za povezavo; splošna razpoložljivost storitve
ne pomeni, da so splošno razpoložljive tudi vse povezane funkcije.

| Orodje | Namen in omejitve razpoložljivosti |
| --- | --- |
| [Iskanje po datotekah](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje podatkov iz naloženih datotek/in vektorskih shramb; upravljajte dovoljenja za nalaganje in stroške shranjevanja. |
| [Tolmač kode](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvajanje Pythona v upravljanem okolju; zaračunajo se lahko dodatni stroški. |
| [Utemeljevanje z iskanjem Bing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljite odgovore z javnimi spletnimi informacijami in ohranite navedbe virov. Bing Custom Search je v **(predogledu)** in se tukaj ne uporablja. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje podatkov iz povezanega iskalnega indeksa; za iskalni vir in dovoljenja za njegove podatke ste še vedno odgovorni vi. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Izpostavite operacije iz podprte specifikacije OpenAPI; konfigurirajte preverjanje pristnosti in omejite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povežite oddaljene strežnike orodij z izrecnimi seznami dovoljenih in pravilniki odobritev. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povežite gostovano poslovno logiko prek dokumentiranega orodja na osnovi čakalne vrste ali strežnika MCP; funkcijo uvedite in zaščitite ločeno. |

[Vrsta orodja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podpira protokol 1.0 in je splošno razpoložljiva (GA). Starejša `a2a_preview` integracija ostaja v
**(predogledu)**. . Povezava z drugim agentom prenese delo prek končne točke; ne zagotavlja
enake semantike izvajanja kot zaporedni potek dela znotraj procesa.
Večagentno vajo iz te lekcije izvedite v Agent Framework, namesto da bi kopirali
primere klasičnih povezanih agentov v novi SDK.

### Identiteta, varnost in vrednotenje

Za delovne obremenitve uporabite Entra ID, omejene vloge in upravljane identitete. Pravica klicatelja do
klica agenta ne pomeni samodejno dovoljenja za dostop do podatkov v nadaljnjih sistemih.
Identitete za povezave orodij in dostop do podatkov konfigurirajte premišljeno.

Foundry zagotavlja varnostne ukrepe za vsebino ter sledenje in/zmogljivosti vrednotenja.
Vrednotite uspešnost pri nalogah, utemeljenost, neprimerno razkritje, izbiro orodij in
obravnavo napak, ne le tekočih odgovorov. Filtri vsebine ne nadomeščajo
pooblastil za uporabo orodij ali človeškega pregleda.

Agent Framework se s to storitvijo povezuje prek `FoundryChatClient` in svojih
integracij upravljanih agentov. Če potrebujete upravljano končno točko za lasten potek dela,
upoštevajte [vodnik za gostovane agente v Foundryju](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
in ne predpostavljajte, da ustvarjanje definicije agenta s pozivom naloži kodo Python ali .NET.

## Drugi ogrodji, na kateri lahko naletite

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** omogoča
grafe s stanjem, trajno izvajanje in nadzor s človekom v zanki. To je grafna
možnost, ki jo lahko spoznate namesto nekdanjega vodnika te lekcije za zastareli izvrševalnik LangChain.
Z ustrezno integracijo modela lahko kliče Foundry Models.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** omogoča agente,
orodja in predaje. Uporablja lahko združljive končne točke Foundry Models, vendar morate
preveriti podporo API-ja za izbrani model in ločeno konfigurirati sledenje, namesto da
predpostavljate, da je vsaka zmogljivost, gostovana pri OpenAI, na voljo tudi na drugi končni točki.

## Odgovorna umetna inteligenca: ohranite nadzor ljudi

- **Odobritve s človekom v zanki**: zahtevajo izrecno odobritev pred pošiljanjem sporočil,
  spreminjanjem zapisov, porabo denarja ali objavo nasvetov. Odobritev uveljavite v kodi,
  ne le v sistemskem pozivu.
- **Dovoljenja orodij**: začnite z dostopom samo za branje, dovolite le orodja in operacije z dovoljenega seznama, preverjajte
  argumente in uporabite najmanjša potrebna pooblastila. Skrivnosti hranite zunaj pozivov in izhodov orodij.
- **Vbrizgavanje pozivov**: Dokumenti, spletne strani in rezultati MCP so nezaupanja vredni podatki.
  Prezrite vdelana navodila za razkritje skrivnosti, spremembo pravilnikov ali klic nepovezanih
  orodij. Te napade preizkusite in omejite njihove posledice, tudi če je model zaveden.
- **Vrednotenje**: pripravite majhen nabor realističnih in nasprotniških nalog, preglejte sledi,
  merite uspešne rezultate in določite omejitve za čas,/klice orodij ter/stroške. Znova izvedite vrednotenje po
  spremembi modela, poziva, orodja ali različice ogrodja.

## Naloga

Ustvarite aplikacijo, ki simulira poslovni sestanek med oddelki
izobraževalnega zagonskega podjetja. Začnite z datoteko [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) in uvedbo modela v Foundryju.

1. Predstavite zamisel za izdelek. Poučevanju, inženiringu in financam določite različne prednostne naloge.
2. Uporabite zaporedno orkestracijo Agent Framework, da vsak oddelek postavi ustrezna
   dodatna vprašanja. Predsedujoči naj ohrani različna mnenja in navede neodgovorjena vprašanja.
3. Dodajte tipizirano funkcijsko orodje samo za branje, na primer poizvedbo po izmišljeni pravilnici o tečajih.
   Shranite pogovor in nadaljujte z njim; preglejte njegovo sled.
4. Ocenite vsaj tri predloge, vključno z nerealnim proračunom in zahtevo,
   ki vključuje občutljive podatke o udeležencih. Odločitve naj ostanejo zgolj priporočilne: agenti ne smejo
   odobriti porabe ali stopiti v stik z udeleženci.

**Dodatni izziv:** Uvedite potek sestanka kot gostovanega agenta v Foundryju po zgornjem
vodniku za gostovanje ali ustvarite upravljanega agenta s pozivom, ki povzame sestanek.
Dokumentirajte, katera koda se izvaja v vaši aplikaciji in katera v Foundryju. Po koncu odstranite
preskusne agente, shranjene pogovore in neuporabljene vire, za katere se zaračunavajo stroški.

## Ključne ugotovitve

- Agent je model skupaj s stanjem in orodji, omejen z dovoljenji vaše aplikacije.
- Začnite z enim agentom Agent Framework in Entra ID; poteke dela uvedite le, ko jih potrebujete.
- Foundry Models zagotavlja uvedbe; Foundry Agent Service dodaja upravljane zmogljivosti agentov.
- Stanje shranjujte premišljeno, spremljajte klice orodij ter vrednotite kakovost in varnost.
- Za nove agente v Foundryju/raje uporabljajte trenutna API-ja Conversations in Responses.

## Nadaljnje učenje

- [Umetna inteligenca: agenti za začetnike](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->