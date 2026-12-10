[![Videoposnetek lekcije o agentih umetne inteligence (posnet pred to posodobitvijo iz decembra 2026)](../../../translated_images/sl/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Izdelava agentov umetne inteligence

## Uvod

Agenti umetne inteligence združujejo jezikovni model z orodji in stanjem pogovora. Agent ne le
predlaga, kaj storiti, temveč lahko izbere razpoložljivo orodje, pregleda njegov rezultat in
se odloči, kaj bo storil naslednje. Vi kot razvijalec odločate, katera dejanja sme izvajati.

Ta lekcija obravnava tri dopolnjujoče se gradnike na Microsoftovi platformi:

- **Microsoft Agent Framework**: pisanje in orkestracija agentov v Pythonu ali .NET.
- **Foundry Agent Service**: uporaba upravljane storitve za definicije agentov, pogovore in orodja.
- **Microsoft Foundry Models**: odkrivanje in uvajanje modelov, ki jih kličejo vaši agenti.

Izvirni videoposnetek predstavlja starejša ogrodja. Za
trenutno implementacijo sledite spodnjim primerom. Podatki o izdelkih in paketih so bili preverjeni **4. decembra 2026**.

## Učni cilji

Po tej lekciji boste znali:

- Razložiti definicijo agenta kot **LLM + stanje + orodja** .
- Izdelati agenta z ogrodjem Agent Framework, tipiziranim funkcijskim orodjem in preverjanjem pristnosti Microsoft Entra ID.
- Ohraniti stanje pogovora in usklajevati več agentov.
- Izbrati med izvajanjem lastne aplikacije z agentom in uporabo storitve Foundry Agent Service.
- Oceniti vedenje agenta ter zaščititi orodja z dovoljenji in človeško odobritvijo.

## Kaj so agenti umetne inteligence?

**Agenti umetne inteligence velikim jezikovnim modelom (LLM) omogočajo izvajanje nalog tako, da jim omogočijo dostop
do stanja in orodij.**

![Agent združuje jezikovni model, stanje pogovora in orodja, da se odzove na uporabnikovo zahtevo.](../../../translated_images/sl/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veliki jezikovni model** – Model razume zahtevo in predlaga naslednje dejanje.
Primeri v katalogu Foundry vključujejo `gpt-5-mini` (različica `2025-08-07`),
`gpt-5.4-mini` (različica `2026-03-17`) in `Llama-3.3-70B-Instruct`. Ti so
splošno razpoložljivi (GA) v preverjeni
[tabeli življenjskega cikla modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ne pomeni, da so na voljo v vseh regijah ali združljivi z vsakim orodjem. Ta lekcija
uporablja privzeti model tečaja, `gpt-5-mini`, uveden pod imenom, ki ga izberete sami.

**Stanje** – Zgodovina pogovora, rezultati orodij in podatki aplikacije zagotavljajo kontekst
za naslednji korak. Stanje ni isto kot učenje modela in se
ob ponovnem zagonu procesa ne ohrani samodejno.

**Orodja** – Funkcije, iskalne storitve, API-ji ali drugi agenti izvajajo določene naloge.
Model zahteva klic orodja; vaša aplikacija ali storitev ga izvede.
Če modelu omogočite uporabo orodja, mu s tem ne dovolite, da zaobide nadzor dostopa vaše aplikacije.

## Kdaj uporabiti agente

Agenti so uporabni, kadar je naslednji korak odvisen od informacij, odkritih med izvajanjem naloge.
Izobraževalni pomočnik bi lahko pridobil smernice tečaja, preveril predpogoje lekcije in
učencu zastavil pojasnjevalno vprašanje. Podporni agent bi lahko diagnosticiral težavo in pripravil
zahtevek, ki ga odobri človek.

Za fiksen izračun ali predvidljivo zaporedje uporabite običajno kodo. Pridobivanje podatkov in
en sam klic modela uporabite, kadar potrebujete le odgovor, utemeljen na dokumentih. Več agentov
poveča zakasnitev, stroške in možnosti napak: začnite z enim in dodajte druge le, če za to obstaja jasen razlog.

| Vaša potreba | Primerno izhodišče | Kaj upravljate |
| --- | --- | --- |
| Lastna logika v Pythonu/.NET, eksplicitni poteki dela in lokalna orodja | Microsoft Agent Framework | Vašo aplikacijo, gostovanje, shrambo stanja in telemetrijo |
| Upravljane definicije agentov, orodja na strani storitve in pogovori | Foundry Agent Service | Konfiguracijo agentov, dostop, vrednotenja in povezane vire; Foundry upravlja storitev agentov |
| Obstoječa aplikacija na osnovi grafov ali drug ekosistem | Druga ogrodja, kot je LangGraph | Vašo aplikacijo in integracije ogrodja; Foundry lahko še vedno zagotavlja modele |

Te možnosti se med seboj ne izključujejo. Agent Framework lahko kliče Foundry Agent Service,
kodo Agent Framework pa je mogoče zapakirati kot agenta, ki gostuje v Foundryju.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ponuja katalog modelov Microsofta, OpenAI in drugih ponudnikov. Na kartici modela preverite
njegovo licenco, življenjski cikel, podprte API-je, klicanje orodij, regije in cene.
Ne predpostavljajte, da sprememba imena modela ohrani vedenje agenta.

### Uvedba modela in preverjanje pristnosti

1. Sledite [navodilom za nastavitev ponudnika tečaja](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   in [hitremu vodniku za vir Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   ter ustvarite vir in projekt Foundry v svoji naročnini Azure.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   izberite `gpt-5-mini` in ga uvedite z razpoložljivo uvedbo **Global Standard** .
   Zabeležite **ime uvedbe**, ne le ID-ja modela v katalogu.
3. Kopirajte **končno točko projekta** s pozdravne/pregledne strani projekta. Videti je tako:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Skrbnika prosite za vlogo **Foundry User** na ustreznem obsegu Foundry (prej **Azure AI User**) za klicanje modelov in agentov.
   Za ustvarjanje virov ali uvedb potrebujete dodatna
   dovoljenja; glejte [predpogoje hitrega vodnika](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Namestite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   zaženite `az login`in izberite želeno naročnino z `az account set --subscription <subscription-id>`.
   Primeri lokalno uporabljajo `AzureCliCredential` . V Azure raje uporabite namensko
   konfigurirano upravljano identiteto kot pa razvijalčevo sejo CLI.

> [!IMPORTANT]
> Foundry omogoča preprosto raziskovanje modelov, **ne zagotavlja pa brezplačnega sklepanja**.
> Pred zagonom primerov preverite upravičenost do preskusne različice, obračunavanje naročnine, stroške modelov in orodij ter kvote.
> Nastavite proračun in odstranite vire, ki jih ne potrebujete več.

### Razumevanje možnosti uvedbe

**Serverless API** pomeni, da Microsoft upravlja infrastrukturo za sklepanje. Pri tej
možnosti se uvedbe **Standard** obračunavajo po žetonih, uvedbe **Provisioned** pa
rezervirajo zmogljivost prepustnosti. Možnosti Global, Data Zone in možnosti glede na geografsko območje vplivajo na
to, kje se izvaja sklepanje. Zakupljena zmogljivost za to vajo običajno ni potrebna.
Upravljano računalništvo je ločena možnost za modele, ki potrebujejo namensko računalniško zmogljivost.
Glejte [primerjavo vrst uvedb](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, različica `2025-11-18`, je splošno razpoložljiv in izbira med podprtimi osnovnimi
modeli. Ne nadomešča preverjanja združljivosti orodij ali vrednotenja rezultatov.
Za to lekcijo uporabite določeno uvedbo, da bodo primerjave lažje razumljive.

> [!NOTE]
> **Ste prej uporabljali GitHub Models? Tako lahko preklopite.** Storitev je bila ukinjena
> **30. julija 2026**, vključno z njenim API-jem za sklepanje. Ustvarite projekt Foundry, uvedite
> model, zamenjajte končno točko in stari žeton za dostop do modela nadomestite s preverjanjem pristnosti
> Entra ID. Iz okolja odstranite staro skrivnost za dostop do modela.
> Glejte [uradni vodnik za selitev](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Naslednje je primerjava za selitev, **ne pa izvedljiv primer stare rešitve**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Celoten [primer dostopa do modela](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) naloži `.env`, preveri pristnost,
pokliče uvedeni model in zapre odjemalce. Končne točke projekta in
vira se razlikujejo: ne dodajajte poti projekta končni točki vira na pamet.

**Alternativa s ključem API:** obstoječi primeri tečaja, ki uporabljajo končno točko vira `/openai/v1/`
, lahko odjemalcu OpenAI posredujejo ključ iz `AZURE_INFERENCE_CREDENTIAL` .
To tukaj ni privzeta možnost. Ključa ne posredujte kot poverilnice Entra in ne predpostavljajte, da
ključ vira omogoča dostop do API-jev projekta za upravljanje agentov.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je Microsoftovo odprtokodno ogrodje za agente in večagentne poteke dela v Pythonu in
.NET. Je priporočeno Microsoftovo izhodišče za to lekcijo, ki temelji na pisanju kode.
Ogrodje se izvaja v vaši aplikaciji; njegova izbira ne zagotavlja samodejnega gostovanja vaše
kode ali trajnega shranjevanja stanja.

### Priprava na lekcijo

Uporabite **Python 3.11+**. Čeprav nekateri kompleti SDK za Foundry podpirajo Python 3.10, trenutni
paketi Agent Framework zahtevajo različico 3.11 ali novejšo. Te odvisnosti, ki veljajo za to lekcijo,
ne spreminjajo zahtev glede Pythona za preostanek tečaja.

Iz `17-ai-agents`ustvarite in aktivirajte virtualno okolje po
[navodilih za lokalno nastavitev](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), nato zaženite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v `.env` **v imeniku te lekcije**, nato nastavite
`FOUNDRY_PROJECT_ENDPOINT` in `FOUNDRY_MODEL` na končno točko projekta in ime
uvedbe. Ključ API za model ni potreben. Skripti Python naložijo natanko to datoteko, ne da bi
prepisali obstoječe okoljske spremenljivke.

Primeri zaklenejo različice paketov `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` in
`python-dotenv==1.2.4`. Pred nadgradnjo preverite
[paket PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
in [izvorni repozitorij](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: različice paketov niso vse enake.

### En agent s tipiziranim funkcijskim orodjem

Zaženite celoten [primer v Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vrne kratko in jasno označeno
izmišljeno izobraževalno politiko. Dekorator `@tool` , anotacija parametra in dokumentacijski niz
modelu opisujejo orodje. `FoundryChatClient` se poveže z vašim projektom z uporabo
`AzureCliCredential`; `Agent` pa upravlja zanko klicev orodij.

To je orodje samo za branje s fiksno vsebino, ne pa dejanska storitev šolske politike.
V dejanski aplikaciji preverjajte argumente orodja in uveljavljajte dovoljenja
prijavljenega uporabnika znotraj orodja, neodvisno od navodil modela.

Za enakovreden primer v .NET namestite **.NET 8 SDK ali novejši**, nato pa iz
`17-ai-agents`zaženite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) uporablja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` in `DefaultAzureCredential`ter naloži isto datoteko lekcije `.env`.
Datoteka [projekta](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) zaklene različice `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 in `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
vključi osnovne odvisnosti Agent Framework.

### Niti, seje in trajno shranjevanje

Starejši vodiči vsebnik pogovora imenujejo *nit*. V trenutnem API-ju
Agent Framework je to **AgentSession**. Sejo uporabljajte skozi več korakov pogovora, sicer
nadaljnje sporočilo morda ne bo imelo konteksta.

Primer v Pythonu ustvari sejo z `agent.create_session()`, izvede dva koraka,
jo serializira z `session.to_dict()` in obnovi z `AgentSession.from_dict()`.
Za nadaljevanje shranjene seje ga zaženite znova. Enakovredni primer v .NET ustvari sejo z
`CreateSessionAsync()`, jo serializira z `SerializeSessionAsync()` in obnovi z
`DeserializeSessionAsync()`.

Primeri shranjujejo stanje v prezrti imenik lekcije `.state` . To je
pripomoček za poučevanje, **ne pa zasnova trajnega shranjevanja za več uporabnikov**. Zaščitite in šifrirajte
produkcijsko shrambo, nastavite omejitve hrambe in pred nadaljevanjem pogovora preverite lastništvo uporabnika/najemnika.
Lokalna seja se lahko sklicuje na zgodovino na strani strežnika; shranjevanje
tega sklica ni neodvisna varnostna kopija podatkov storitve.
Glejte [smernice za shranjevanje sej](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP in gostovana orodja

Primer [izbirnih orodij](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dve različni možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** izvaja Python v okolju, ki ga upravlja storitev, ne pa na vašem
prenosniku. Lahko izračuna statistiko ali izdela graf, uporaba orodja pa se zaračunava ločeno.
Primer uporablja `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** omogoča dostop do orodij prek standardnega vmesnika.
`FoundryChatClient.get_mcp_tool()` naroči Foundryju, naj pokliče oddaljeni strežnik MCP.
Primer dovoljuje samo `microsoft_docs_search` na javnem strežniku Microsoft Learn
in izrecno dovoljuje samodejno izvajanje tega iskanja, ki je namenjeno samo branju. Ne
dovoljuje dostopa do poljubnih orodij ali zasebnih podatkov. Oddaljeni strežnik MCP še vedno potrebuje
nekoga, ki ga upravlja: gostovano *izvajanje orodij* ne pomeni, da Foundry gosti vsak
strežnik MCP tretjih oseb.

Za orodja s stranskimi učinki zahtevajte odobritev in pred izvajanjem implementirajte
celoten postopek odobritve. Za nezaupanja vreden strežnik MCP nikoli ne uporabite splošne samodejne odobritve.
Glejte [gostovana orodja MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Večagentni poteki dela

Trenutni gradniki orkestracije v Pythonu so `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` in `GroupChatBuilder` v `agent_framework.orchestrations`.
Zaporedna obdelava prenaša kontekst po cevovodu; sočasna obdelava razdeli
delo; predaja prenese nadzor; skupinski klepet usklajuje skupno razpravo.
Oglejte si [vodnik za zaporedni potek dela](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
preden dodate kompleksnejše vzorce.

Celoten [primer poslovnega sestanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) uporablja zaporedni
potek dela: vodja poučevanja, vodja razvoja in nato predsedujoči. Vsak udeleženec vidi
predhodno razpravo, predsedujoči pa povzame nerešena vprašanja, namesto da bi
ustvarjal vtis, da je bila poslovna odločitev odobrena.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Opazljivost z OpenTelemetry

Agent Python in potek dela kličeta `configure_otel_providers()`. Za lokalni pregled sledi
nastavite `ENABLE_CONSOLE_EXPORTERS=true` v učni enoti `.env`. Za zbiralnik
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` in ustrezno avtentikacijo izvoznika.
Zajem občutljive vsebine naj ostane onemogočen: pozivi, podatki o učečih se in rezultati orodij
lahko vsebujejo osebne podatke.

Povezava storitve Application Insights s projektom Foundry **ne** instrumentira vaše
lokalne aplikacije samodejno. Konfigurirajte izvoznik aplikacije za pošiljanje
sledi ter uporabite sledenje/vrednotenje v Foundry za pregled izbire orodij, napak, zakasnitve,
stroškov in kakovosti odgovorov. Upoštevajte [vodnik za opazljivost v Python in .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je upravljana platforma za gradnjo, uvajanje in upravljanje agentov. **Agent na podlagi
poziva** shrani različico definicije (model, navodila in orodja) v Foundry.
Na **gostovani agent** zapakira vašo kodo za izvajanje v infrastrukturi, ki jo upravlja Foundry.
Za **kratkotrajnega agenta**, kot v našem primeru z Agent Framework, definicija ostane
v vaši aplikaciji, medtem ko agent kliče API Responses projekta Foundry.

Upravljanega agenta na podlagi poziva izberite, kadar model, navodila in upravljana orodja
zadostujejo. Lasten proces Agent Framework izberite, kadar potrebujete aplikacijsko
logiko po meri, lokalna orodja ali nadzor nad gostovanjem. Ti poti lahko uporabljata iste modele in
orodja na strani storitve; ne gre za konkurenčna SDK-ja.

### Ustvarite agenta v projektu

V portalu Foundry odprite projekt in njegovo stran **Agents** ustvarite agenta na podlagi
poziva, izberite uvedbo, dodajte navodila in ga preizkusite v okolju za preizkušanje.
Dodajte samo orodja in povezave, ki jih potrebuje. Poimenovanja v portalu se lahko spremenijo;
[hitri uvod v agente na podlagi poziva](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
vsebuje aktualne korake.

Enakovreden postopek z SDK:

```bash
python python/managed_agent.py
```

V [celotnem primeru](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) sta uporabljena `AIProjectClient`,
`PromptAgentDefinition` in `project.agents.create_version()`. Primer ustvari
učnega agenta z edinstvenim imenom, njegovo končno točko Responses izrecno usmeri na novo
različico, izvede dva koraka pogovora ter nato izbriše pogovor, odgovore in začasnega agenta.
Lokalnega funkcijskega orodja ne uvede:
lokalna koda mora ostati v klicatelju ali biti gostovana ločeno.

### Sporočila in življenjski cikel izvajanja

Za **nove agente**, ustvarite različico agenta in **pogovor**, nato pa pošljite
vhod prek **Responses**. Pogovor shranjuje sporočila in druge elemente, vključno s
klici orodij/rezultati; odgovor predstavlja izvajanje in njegov izhod. Za nadaljevanje ponovno uporabite
ID pogovora. Odgovor, ki zahteva lokalno orodje ali odobritev, ni
dokončan, dokler klicatelj ne zagotovi zahtevanega rezultata ali odobritve.

Še vedno lahko naletite na **niti, sporočila in izvajanja** v *Foundry (klasični različici)*:
ustvarite nit, dodajte uporabniško sporočilo, ustvarite izvajanje, obravnavajte zahtevana dejanja in
pred branjem sporočil pomočnika preverite zaključek/neuspeh. Teh
objektov SDK ali klicev življenjskega cikla ne mešajte s trenutnimi primeri za pogovore/Responses.
Novi razvoj tukaj sledi
[hitremu uvodu v projektni API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vgrajena orodja in povezave

Naslednje možnosti orodij so v trenutni dokumentaciji splošno dostopne, razen kjer so izrecno
označene kot predogledne. Preverite zahteve vsakega
orodja glede modela/regije ter dovoljenja za povezave; splošna dostopnost storitve
ne pomeni, da so splošno dostopne vse povezane funkcije.

| Orodje | Namen in omejitve razpoložljivosti |
| --- | --- |
| [Iskanje po datotekah](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje iz naloženih datotek/vektorskih shramb; upravljajte dovoljenja za nalaganje in stroške shranjevanja. |
| [Tolmač kode](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvajanje kode Python v upravljanem okolju; veljajo dodatni stroški. |
| [Utemeljevanje z Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljevanje odgovorov na javnih spletnih informacijah in ohranjanje navedkov. Bing Custom Search je **(predogledna funkcija)** in se tukaj ne uporablja. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pridobivanje iz povezanega iskalnega indeksa; za iskalni vir in dovoljenja za njegove podatke ste še vedno odgovorni sami. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Izpostavljanje operacij iz podprte specifikacije OpenAPI; konfigurirajte avtentikacijo in omejite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povezovanje oddaljenih strežnikov orodij z izrecnimi seznami dovoljenih elementov in pravilniki odobravanja. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povezovanje gostovane poslovne logike prek dokumentiranega orodja na podlagi čakalne vrste ali strežnika MCP; funkcijo uvedite in zaščitite ločeno. |

[Vrsta orodja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podpira protokol 1.0 in je splošno dostopna. Starejša integracija `a2a_preview` ostaja
**(predogledna)**. Povezava drugega agenta prenese delo prek končne točke;
ne zagotavlja enake semantike izvajanja kot zaporedni potek dela znotraj procesa.
Večagentsko vajo v tej učni enoti ohranite v Agent Framework, namesto da
primere klasičnih povezanih agentov kopirate v novi SDK.

### Identiteta, varnost in vrednotenje

Za delovne obremenitve uporabite Entra ID, vloge z omejenim obsegom in upravljane identitete. Pravica klicatelja do
priklica agenta samodejno ne dovoljuje dostopa do podatkov, ki jih ta uporablja.
Identitete povezav orodij in dostop do podatkov konfigurirajte premišljeno.

Foundry zagotavlja varnostne kontrole vsebine ter možnosti sledenja/vrednotenja.
Vrednotite uspešnost nalog, utemeljenost, neprimerno razkritje, izbiro orodij in
okrevanje po napakah, ne le tekočnosti odgovorov. Filtri vsebine ne nadomeščajo
avtorizacije orodij ali človeškega pregleda.

Agent Framework se s to storitvijo integrira prek `FoundryChatClient` in svojih
integracij upravljanih agentov. Če za svoj potek dela potrebujete upravljano končno točko,
upoštevajte [vodnik za gostovanega agenta Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ne predpostavljajte, da ustvarjanje definicije agenta na podlagi poziva naloži kodo Python ali .NET.

## Druga ogrodja, na katera lahko naletite

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** zagotavlja
grafe s stanjem, trajno izvajanje in nadzor s človekom v zanki. Je možnost, ki temelji na grafih
in se je lahko naučite namesto nekdanjega vodnika za zastareli izvajalnik LangChain v tej učni enoti.
Prek ustrezne integracije modela lahko kliče Foundry Models.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** zagotavlja agente,
orodja in predaje. Uporablja lahko združljive končne točke Foundry Models, vendar morate
preveriti podporo za API izbranega modela in sledenje konfigurirati ločeno, namesto da
predpostavljate, da so vse funkcije, ki jih gosti OpenAI, na voljo tudi na drugi končni točki.

## Odgovorna umetna inteligenca: ljudje naj ohranijo nadzor

- **Odobritve s človekom v zanki**: zahtevajte izrecno odobritev pred pošiljanjem sporočil,
  spreminjanjem zapisov, porabo denarja ali objavo nasvetov. Odobritev uveljavite v kodi,
  ne le v sistemskem pozivu.
- **Dovoljenja orodij**: začnite z dostopom samo za branje, določite sezname dovoljenih orodij in operacij, preverjajte
  argumente in uporabite načelo najmanjših privilegijev. Skrivnosti naj ne bodo v pozivih ali izhodih orodij.
- **Vbrizgavanje pozivov**: dokumenti, spletne strani in rezultati MCP so nezaupanja vredni podatki.
  Prezrite vdelana navodila za razkrivanje skrivnosti, spreminjanje pravilnikov ali klicanje nepovezanih
  orodij. Preizkusite te napade in omejite njihov vpliv tudi, če je model zaveden.
- **Vrednotenje**: pripravite majhen nabor realističnih in adversarialnih nalog, preglejte sledi,
  merite uspešne izide ter določite omejitve časa/klicev orodij/stroškov. Ponovno vrednotite po
  spremembi modela, poziva, orodja ali različice ogrodja.

## Naloga

Zgradite aplikacijo, ki simulira poslovni sestanek med oddelki
izobraževalnega zagonskega podjetja. Začnite z [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) in svojo uvedbo modela Foundry.

1. Predstavite zamisel za izdelek. Poučevanju, razvoju in financam določite različne prednostne naloge.
2. Uporabite zaporedno orkestracijo Agent Framework, tako da vsak oddelek zastavi koristna
   nadaljnja vprašanja. Predsedujoči naj ohrani nestrinjanja in navede neodgovorjena vprašanja.
3. Dodajte tipizirano funkcijsko orodje samo za branje, na primer za iskanje po izmišljenih pravilih tečaja.
   Shranite in nadaljujte pogovor ter preglejte njegovo sled.
4. Ovrednotite vsaj tri predstavitve, vključno z nerealističnim proračunom in zahtevo,
   ki vključuje občutljive podatke o učečih se. Odločitve naj bodo svetovalne: agenti ne morejo
   odobriti porabe ali stopiti v stik z učečimi se.

**Dodaten cilj:** uvedite potek sestanka kot gostovanega agenta Foundry z uporabo
zgornjega vodnika za gostovanje ali ustvarite upravljanega agenta na podlagi poziva, ki povzema sestanek.
Dokumentirajte, katera koda se izvaja v vaši aplikaciji in katera v Foundry. Ko končate, odstranite
testne agente, shranjene pogovore in neuporabljene plačljive vire.

## Ključne ugotovitve

- Agent je model s stanjem in orodji, omejen z dovoljenji vaše aplikacije.
- Začnite z enim agentom Agent Framework in Entra ID; poteke dela uvedite le, ko so potrebni.
- Foundry Models zagotavlja uvedbe; Foundry Agent Service dodaja zmogljivosti upravljanih agentov.
- Stanje shranjujte premišljeno, spremljajte klice orodij ter vrednotite kakovost in varnost.
- Za nove agente Foundry dajte prednost trenutnim API-jem za pogovore/Responses.

## Nadaljujte z učenjem

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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