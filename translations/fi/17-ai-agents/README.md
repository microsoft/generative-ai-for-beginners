[![Tekoälyagentteja käsittelevän oppitunnin video (tallennettu ennen tätä joulukuun 2026 päivitystä)](../../../translated_images/fi/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tekoälyagenttien rakentaminen

## Johdanto

Tekoälyagentit yhdistävät kielimallin, työkaluja ja keskustelun tilan. Sen sijaan, että agentti vain
ehdottaisi, mitä tehdä, se voi valita käytettävissä olevan työkalun, tarkastella sen tulosta ja
päättää, mitä tehdä seuraavaksi. Sinä kehittäjänä päätät, mitä toimia se saa tehdä.

Tämä oppitunti käsittelee kolmea toisiaan täydentävää Microsoftin alustan rakennusosaa:

- **Microsoft Agent Framework**: kirjoita ja orkestroi agentteja Pythonilla tai .NETillä.
- **Foundry Agent Service**: käytä hallittua palvelua agenttimäärittelyihin, keskusteluihin ja työkaluihin.
- **Microsoft Foundry Models**: etsi ja ota käyttöön mallit, joita agenttisi kutsuvat.

Alkuperäinen video esittelee aiempia sovelluskehyksiä. Käytä alla olevia esimerkkejä
nykyisen toteutuksen pohjana. Tuote- ja pakettitiedot on tarkistettu **4. joulukuuta 2026**.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää agentin määritelmän **LLM + tila + työkalut** pohjalta.
- Rakentaa Agent Framework -agentin, jolla on tyypitetty funktiotyökalu ja Microsoft Entra ID -todennus.
- Säilyttää keskustelun tilan ja koordinoida useita agentteja.
- Valita oman agenttisovelluksen suorittamisen ja Foundry Agent Servicen käytön välillä.
- Arvioida agentin toimintaa ja suojata työkalut käyttöoikeuksilla ja ihmisen hyväksynnällä.

## Mitä tekoälyagentit ovat?

**Tekoälyagentit antavat suurille kielimalleille (LLM) mahdollisuuden suorittaa tehtäviä tarjoamalla niille pääsyn
tilaan ja työkaluihin.**

![Agentti yhdistää kielimallin, keskustelun tilan ja työkalut vastatakseen käyttäjän pyyntöön.](../../../translated_images/fi/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suuri kielimalli** - Malli tulkitsee pyynnön ja ehdottaa seuraavaa toimenpidettä.
Foundry-luettelon esimerkkeihin kuuluvat `gpt-5-mini` (versio `2025-08-07`),
`gpt-5.4-mini` (versio `2026-03-17`) ja `Llama-3.3-70B-Instruct`. Ne ovat
yleisesti saatavilla (GA) tarkistetun
[mallien elinkaaritaulukon mukaan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ei tarkoita, että malli olisi saatavilla kaikilla alueilla tai yhteensopiva kaikkien työkalujen kanssa. Tällä oppitunnilla
käytetään kurssin oletusmallia `gpt-5-mini`, joka otetaan käyttöön valitsemallasi nimellä.

**Tila** - Keskusteluhistoria, työkalujen tulokset ja sovelluksen tiedot antavat kontekstin
seuraavalle vuorolle. Tila ei ole sama asia kuin mallin koulutus, eikä se
säily automaattisesti prosessin uudelleenkäynnistyksen jälkeen.

**Työkalut** - Funktiot, hakupalvelut, API-rajapinnat tai muut agentit suorittavat tiettyjä tehtäviä.
Malli pyytää työkalukutsua; sovelluksesi tai palvelu suorittaa sen.
Työkalun antaminen mallille ei anna sille lupaa ohittaa sovelluksesi käyttöoikeusvalvontaa.

## Milloin agentteja kannattaa käyttää

Agentit ovat hyödyllisiä, kun seuraava vaihe riippuu tehtävän aikana löytyvistä tiedoista.
Koulutusavustaja voi hakea kurssiohjeita, tarkistaa oppitunnin esitietovaatimukset ja
esittää oppijalle tarkentavan kysymyksen. Tukiagentti voi diagnosoida ongelman ja laatia
tukipyynnön ihmisen hyväksyttäväksi.

Käytä tavallista koodia kiinteään laskutoimitukseen tai ennakoitavaan toimintaketjuun. Käytä tiedonhakua ja
yhtä mallikutsua, kun tarvitset vain dokumentteihin perustuvan vastauksen. Useat agentit
lisäävät viivettä, kustannuksia ja vikatilanteita: aloita yhdellä ja lisää muita vain selkeästä syystä.

| Tarpeesi | Sopiva lähtökohta | Mistä vastaat itse |
| --- | --- | --- |
| Mukautettu Python-/.NET-logiikka, selkeät työnkulut ja paikalliset työkalut | Microsoft Agent Framework | Sovelluksesi, sen isännöinti, tilan tallennus ja telemetria |
| Hallitut agenttimäärittelyt, palvelinpuolen työkalut ja keskustelut | Foundry Agent Service | Agentin määritykset, käyttöoikeudet, arvioinnit ja yhdistetyt resurssit; Foundry ylläpitää agenttipalvelua |
| Olemassa oleva graafipohjainen sovellus tai toinen ekosysteemi | Muut sovelluskehykset, kuten LangGraph | Sovelluksesi ja sovelluskehysintegraatiot; Foundry voi edelleen tarjota mallit |

Nämä eivät sulje toisiaan pois. Agent Framework voi kutsua Foundry Agent Serviceä,
ja Agent Framework -koodi voidaan paketoida Foundryn isännöimäksi agentiksi.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tarjoaa luettelon Microsoftin, OpenAI:n ja muiden tarjoajien malleista. Tarkista
mallin kortista sen lisenssi, elinkaari, tuetut API-rajapinnat, työkalukutsut, alueet ja hinnoittelu.
Älä oleta, että mallin nimen vaihtaminen säilyttää agentin toiminnan ennallaan.

### Ota malli käyttöön ja todenna

1. Noudata [kurssin palveluntarjoajan asennusohjeita](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ja [Foundry-resurssin pikaopasta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   luodaksesi Foundry-resurssin ja projektin Azure-tilaukseesi.
2. Valitse [Foundry-luettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   malli `gpt-5-mini` ja ota se käyttöön saatavilla olevana **Global Standard** -käyttöönottona.
   Kirjaa muistiin **käyttöönoton nimi**, älä pelkästään luettelon mallitunnusta.
3. Kopioi **projektin päätepiste** projektin aloitus-/yleiskuvaussivulta. Se näyttää tältä:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Pyydä järjestelmänvalvojalta **Foundry User** -rooli (aiemmin **Azure AI User**) sopivalla Foundry-käyttöalueella
   mallien ja agenttien kutsumista varten. Resurssien tai käyttöönottojen luominen edellyttää lisäoikeuksia; katso
   lisätietoja kohdasta [pikaoppaan edellytykset](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Asenna [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   suorita `az login`ja valitse haluttu tilaus komennolla `az account set --subscription <subscription-id>`.
   Esimerkeissä käytetään paikallisesti tunnusta `AzureCliCredential` . Azuressa kannattaa käyttää tarkoituksella
   määritettyä hallittua identiteettiä kehittäjän CLI-istunnon sijaan.

> [!IMPORTANT]
> Foundry on helppo tapa tutustua malleihin, **ei lupaus ilmaisesta päättelystä**.
> Tarkista kokeilukelpoisuus, tilauksen laskutus, malli- ja työkalumaksut sekä kiintiöt ennen
> esimerkkien suorittamista. Aseta budjetti ja poista resurssit, joita et enää tarvitse.

### Käyttöönottovaihtoehtojen ymmärtäminen

**Serverless API** tarkoittaa, että Microsoft ylläpitää päättelyinfrastruktuuria. Tässä
vaihtoehdossa **Standard** -käyttöönotot veloitetaan tokenien mukaan, kun taas **Provisioned** -käyttöönotot
varaavat suorituskapasiteettia. Global-, Data Zone- ja maantieteeseen perustuvat valinnat vaikuttavat
siihen, missä päättely käsitellään. Varattua kapasiteettia ei yleensä tarvita tässä harjoituksessa.
Hallittu laskenta on erillinen vaihtoehto malleille, jotka tarvitsevat erillistä laskentakapasiteettia.
Katso [käyttöönottotyyppien vertailu](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versio `2025-11-18`, on yleisesti saatavilla ja valitsee tuettujen taustamallien
väliltä. Se ei korvaa työkalujen yhteensopivuuden tarkistamista tai tulosten arviointia.
Käytä tällä oppitunnilla tiettyä käyttöönottoa, jotta vertailuja on helpompi tulkita.

> [!NOTE]
> **Käytitkö aiemmin GitHub Modelsia? Näin vaihdat.** Palvelu poistui käytöstä
> **30. heinäkuuta 2026**, mukaan lukien sen päättely-API. Luo Foundry-projekti, ota
> malli käyttöön, vaihda päätepiste ja korvaa vanha mallin käyttöoikeustoken Entra ID
> -todennuksella. Poista vanha mallin käyttöoikeussalaisuus ympäristöstäsi.
> Katso [virallinen siirtymäopas](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Seuraava on siirtymävertailu, **ei suoritettava vanhan toteutuksen esimerkki**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Täydellinen [mallin käyttöesimerkki](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) lataa tiedoston `.env`, todentautuu,
kutsuu käyttöönotettua mallia ja sulkee asiakasohjelmansa. Projektin ja resurssin
päätepisteet ovat erilaisia: älä lisää projektipolkua resurssin päätepisteeseen arvaamalla.

**API-avainvaihtoehto:** olemassa olevat kurssiesimerkit, jotka käyttävät resurssin `/openai/v1/`
-päätepistettä, voivat välittää avaimen lähteestä `AZURE_INFERENCE_CREDENTIAL` OpenAI-asiakkaalle.
Tämä ei ole tässä oletusvaihtoehto. Älä välitä avainta Entra-tunnistetietona tai oleta, että
resurssin avain antaa pääsyn projektin agenttienhallinta-API-rajapintoihin.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
on Microsoftin avoimen lähdekoodin sovelluskehys Pythonilla ja .NETillä toteutettaville agenteille ja
moniagenttityönkuluille. Se on tällä oppitunnilla suositeltu Microsoftin koodilähtöinen aloitusvaihtoehto.
Sovelluskehys toimii sovelluksessasi; sen valitseminen ei automaattisesti isännöi
koodiasi tai tallenna tilaasi pysyvästi.

### Oppitunnin valmistelu

Käytä versiota **Python 3.11+**. Vaikka jotkin Foundry-SDK:t tukevat Python 3.10:tä, nykyiset
Agent Framework -paketit vaativat version 3.11 tai uudemman. Nämä oppituntikohtaiset riippuvuudet
eivät muuta muun kurssin Python-vaatimuksia.

Luo ja aktivoi hakemistosta `17-ai-agents`virtuaaliympäristö noudattamalla
[paikallisia asennusohjeita](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)ja suorita sitten:

```bash
python -m pip install -r python/requirements.txt
```

Kopioi [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) tiedostoksi `.env` **tämän oppitunnin hakemistossa**, ja aseta sitten
`FOUNDRY_PROJECT_ENDPOINT` ja `FOUNDRY_MODEL` projektisi päätepisteeksi ja käyttöönoton
nimeksi. Mallin API-avainta ei tarvita. Python-skriptit lataavat juuri tämän tiedoston
ohittamatta olemassa olevia ympäristömuuttujia.

Esimerkit kiinnittävät pakettien versiot: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ja
`python-dotenv==1.2.4`. Tarkista
[PyPI-paketti](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ja [alkuperäinen tietovarasto](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
ennen päivittämistä: pakettien versiot eivät ole kaikki samoja.

### Yksi agentti ja tyypitetty funktiotyökalu

Suorita täydellinen [Python-esimerkki](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktio `get_course_policy(topic: str) -> str` palauttaa lyhyen, selkeästi merkityn
kuvitteellisen koulutuskäytännön. Dekoraattori `@tool` sekä parametrin tyyppimerkintä ja docstring
kuvaavat työkalun mallille. `FoundryChatClient` muodostaa yhteyden projektiisi käyttäen
`AzureCliCredential`; `Agent` hoitaa työkalukutsujen silmukan.

Tämä on vain luku -työkalu, jonka sisältö on kiinteä, ei reaaliaikainen koulun käytäntöpalvelu.
Todellisessa sovelluksessa validoi työkalun argumentit ja valvo sisäänkirjautuneen käyttäjän
oikeuksia työkalun sisällä mallin ohjeista riippumatta.

Vastaavaa .NET-esimerkkiä varten asenna **.NET 8 SDK tai uudempi**, ja suorita sitten hakemistosta
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) käyttää `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ja `DefaultAzureCredential`sekä lataa saman oppituntikohtaisen `.env`.
Tiedosto [projektitiedosto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) kiinnittää versiot `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ja `dotenv.net` 4.2.0.
Paketti [NuGet-paketti](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
sisältää Agent Frameworkin keskeiset riippuvuudet.

### Säikeet, istunnot ja pysyvyys

Vanhemmissa oppaissa keskustelun säiliötä kutsutaan nimellä *thread*. Nykyisessä Agent
Framework -API:ssa se on **AgentSession**. Käytä samaa istuntoa useissa vuoroissa; muuten
jatkokysymyksellä ei välttämättä ole kontekstia.

Python-esimerkki luo istunnon kutsulla `agent.create_session()`, suorittaa kaksi vuoroa,
sarjoittaa sen kutsulla `session.to_dict()` ja palauttaa sen kutsulla `AgentSession.from_dict()`.
Suorita se uudelleen jatkaaksesi tallennettua istuntoa. Vastaava .NET-esimerkki luo istunnon kutsulla
`CreateSessionAsync()`, sarjoittaa sen kutsulla `SerializeSessionAsync()` ja palauttaa sen kutsulla
`DeserializeSessionAsync()`.

Esimerkit tallentavat tilan oppitunnin ohitettuun `.state` -hakemistoon. Tämä on
opetusta helpottava ratkaisu, **ei usean käyttäjän pysyvän tallennuksen suunnitelma**. Suojaa ja salaa
tuotannon tallennustila, aseta säilytysrajat ja tarkista käyttäjän/vuokraajan omistajuus ennen
keskustelun jatkamista. Paikallinen istunto voi viitata palvelinpuolen historiaan;
viittauksen tallentaminen ei ole itsenäinen varmuuskopio palvelun tiedoista.
Katso [istunnon tallennusohjeet](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ja isännöidyt työkalut

Tämä [valinnaisten työkalujen esimerkki](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) havainnollistaa kahta erillistä vaihtoehtoa:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** suorittaa Pythonia palvelun hallitsemassa ympäristössä, ei
kannettavallasi. Se voi laskea tilastoja tai tuottaa kaavion, ja sen käytöstä veloitetaan erikseen.
Esimerkki käyttää `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** tarjoaa työkalut vakioidun rajapinnan kautta.
`FoundryChatClient.get_mcp_tool()` ohjaa Foundryn kutsumaan MCP-etäpalvelinta.
Esimerkki sallii vain työkalun `microsoft_docs_search` julkisella Microsoft Learn -palvelimella
ja sallii nimenomaisesti tämän vain luku -haun automaattisen suorittamisen. Se ei
anna pääsyä mielivaltaisiin työkaluihin tai yksityisiin tietoihin. MCP-etäpalvelin tarvitsee silti
ylläpitäjän: isännöity *työkalujen suoritus* ei tarkoita, että Foundry isännöisi jokaista
kolmannen osapuolen MCP-palvelinta.

Vaadi sivuvaikutuksia aiheuttaville työkaluille hyväksyntä ja toteuta hyväksyntäkierros
ennen suoritusta. Älä koskaan käytä yleistä automaattista hyväksyntää epäluotetulle MCP-palvelimelle.
Katso [isännöidyt MCP-työkalut](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Moniagenttityönkulut

Nykyiset Pythonin orkestroinnin rakentajat ovat `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ja `GroupChatBuilder` moduulissa `agent_framework.orchestrations`.
Peräkkäinen käsittely välittää kontekstin putkea pitkin; rinnakkainen käsittely jakaa
työtä; handoff siirtää ohjauksen; ryhmäkeskustelu koordinoi yhteistä keskustelua.
Katso [peräkkäisen työnkulun opas](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
ennen monimutkaisempien mallien lisäämistä.

Täydellinen [liiketoimintakokousesimerkki](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) käyttää peräkkäistä
työnkulkua: ensin opetustiimin vetäjä, sitten teknisen tiimin vetäjä ja lopuksi puheenjohtaja. Kukin osallistuja näkee
aiemman keskustelun, ja puheenjohtaja tiivistää ratkaisemattomat kysymykset sen sijaan, että
teeskentelisi liiketoimintapäätöksen tulleen hyväksytyksi.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-havainnoitavuus

Python-agentti ja työnkulku kutsuvat `configure_otel_providers()`. Jäljitysten tarkastelemiseksi
paikallisesti määritä `ENABLE_CONSOLE_EXPORTERS=true` oppitunnissa `.env`. Keräintä varten
määritä `OTEL_EXPORTER_OTLP_ENDPOINT` ja asianmukainen viejän todennus.
Jätä arkaluonteisen sisällön tallennus pois käytöstä: kehotteet, oppijoiden tiedot ja työkalujen tulokset
voivat sisältää henkilötietoja.

Application Insightsin yhdistäminen Foundry-projektiin ei **automaattisesti** instrumentoi
paikallista sovellustasi. Määritä sovelluksesi viejä lähettämään sen
jäljitykset ja käytä Foundryn jäljitysten/arviointia työkalujen valintojen, virheiden, viiveen,
kustannusten ja vastausten laadun tarkasteluun. Katso [Pythonin ja .NETin havainnoitavuusopas](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja käyttöön. A **kehote
agentti** tallentaa versioidun määritelmän ((mallin, ohjeet ja työkalut)) Foundryyn.
A **isännöity agentti** paketoi oman koodisi suoritettavaksi Foundryn hallitussa infrastruktuurissa.
Tilapäinen **agentti**, kuten Agent Framework -esimerkissämme, säilyttää määritelmänsä
sovelluksessasi ja kutsuu samalla Foundry-projektin Responses APIa.

Valitse hallittu kehoteagentti, kun malli, ohjeet ja hallitut työkalut
riittävät. Valitse oma Agent Framework -prosessisi, kun tarvitset mukautettua sovelluslogiikkaa,
paikallisia työkaluja tai hallintaa isännöinnistä. Nämä vaihtoehdot voivat käyttää samoja malleja ja
palvelinpuolen työkaluja; kyse ei ole kilpailevista SDK:ista.

### Luo agentti projektiin

Avaa Foundry-portaalissa projektisi ja sen **Agentit** -sivu, luo kehote
agentti, valitse käyttöönotto, lisää ohjeet ja kokeile sitä leikkikentässä.
Lisää vain sen tarvitsemat työkalut ja yhteydet. Portaalin nimikkeet voivat muuttua;
[kehoteagentin pikaoppaassa](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
on ajantasaiset ohjeet.

SDK-vastine:

```bash
python python/managed_agent.py
```

Koko [esimerkki](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) käyttää `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. Se luo
yksilöllisesti nimetyn opetusagentin, ohjaa sen Responses-päätepisteen nimenomaisesti uuteen
versioon, suorittaa kaksi vuoroa ja poistaa sen jälkeen keskustelun, vastaukset ja väliaikaisen agentin.
Se ei ota paikallista funktiotyökaluasi käyttöön:
paikallisen koodin on pysyttävä kutsujassa tai se on isännöitävä erikseen.

### Viestit ja suorituksen elinkaari

Uusille **agenteille**, luo agenttiversio, luo **keskustelu**, ja lähetä
syöte käyttämällä **Responsesia**. Keskustelu tallentaa viestejä ja muita kohteita, kuten
työkalukutsuja/ja tuloksia; vastaus edustaa suoritusta ja sen tulostetta. Käytä samaa
keskustelun tunnusta jatkokeskustelussa. Paikallista työkalua tai hyväksyntää tarvitseva vastaus ei ole
valmis, ennen kuin kutsuja toimittaa pyydetyn tuloksen tai hyväksynnän.

Saatat silti kohdata **säikeitä, viestejä ja suorituksia** Foundryn *perinteisessä (versiossa)*:
luo säie, lisää käyttäjän viesti, luo suoritus, käsittele vaaditut toiminnot ja
tarkista valmistuminen/tai virhe ennen avustajan viestien lukemista. Älä sekoita näitä
SDK-objekteja tai elinkaarikutsuja nykyisen keskustelu- ja/Responses-esimerkin kanssa.
Uusi kehitys perustuu tässä
[projektin Responses API -pikaoppaaseen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisäänrakennetut työkalut ja yhteydet

Seuraavat ovat nykyisen dokumentaation GA-työkaluvaihtoehtoja, ellei niitä nimenomaisesti
ole merkitty esiversioiksi. Tarkista kunkin
työkalun malli-/ja aluevaatimukset sekä yhteyden käyttöoikeudet; palvelun GA-tila
ei tarkoita, että jokainen siihen liittyvä ominaisuus olisi GA.

| Työkalu | Käyttötarkoitus ja saatavuuden rajat |
| --- | --- |
| [Tiedostohaku](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hae ladatuista tiedostoista/vektorivarastoissa; hallitse latausoikeuksia ja tallennuskustannuksia. |
| [Koodin tulkki](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Suorita Pythonia hallitussa ympäristössä; käytöstä veloitetaan erikseen. |
| [Bing-haulla pohjustaminen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Pohjusta vastaukset julkisella verkkotiedolla ja säilytä viittaukset. Bing Custom Search on **(esiversio)** eikä sitä käytetä tässä. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hae yhdistetystä hakuindeksistä; hakuresurssi ja sen tietojen käyttöoikeudet ovat edelleen vastuullasi. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Tuo toimintoja tuetusta OpenAPI-määrityksestä; määritä todennus ja rajoita toimintoja. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Yhdistä etätyökalupalvelimiin nimenomaisilla sallittujen kohteiden luetteloilla ja hyväksyntäkäytännöillä. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Yhdistä isännöity liiketoimintalogiikkasi dokumentoidun jonopohjaisen työkalun tai MCP-palvelimen kautta; ota funktio käyttöön ja suojaa se erikseen. |

[A2A-työkalutyyppi `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
tukee protokollan versiota 1.0 ja on GA. Vanhempi `a2a_preview` integraatio on
**(esiversio)**. Toisen agentin yhdistäminen delegoi työn päätepisteen kautta; se
ei tarjoa samoja suoritussemantiikkoja kuin prosessin sisäinen peräkkäinen työnkulku.
Toteuta tämän oppitunnin moniagenttiharjoitus Agent Frameworkissa sen sijaan, että kopioisit
perinteisiä yhdistettyjen agenttien esimerkkejä uuteen SDK:hon.

### Identiteetti, turvallisuus ja arviointi

Käytä työkuormissa Entra ID:tä, rajattuja rooleja ja hallittuja identiteettejä. Kutsujan oikeus
kutsua agenttia ei automaattisesti anna lupaa käyttää sen jatkokäsittelyssä tarvittavia tietoja.
Määritä työkaluyhteyksien identiteetit ja tietojen käyttöoikeudet harkiten.

Foundry tarjoaa sisällön turvallisuuden hallintakeinoja sekä jäljitysten/arviointiominaisuuksia.
Arvioi tehtävän onnistuminen, pohjustuksen asianmukaisuus, sopimattomien tietojen paljastuminen, työkalun valinta ja
virheistä palautuminen, ei vain sujuvia vastauksia. Sisältösuodattimet eivät korvaa työkalujen
käyttöoikeuksien hallintaa tai ihmisen tekemää tarkistusta.

Agent Framework integroituu tähän palveluun seuraavan kautta: `FoundryChatClient` sekä sen
hallittujen agenttien integraatiot. Jos tarvitset hallitun päätepisteen omaa työnkulkuasi varten,
noudata [Foundryn isännöidyn agentin opasta](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
äläkä oleta, että kehoteagentin määrityksen luominen lataa Python- tai .NET-koodin palveluun.

## Muita mahdollisesti kohtaamiasi kehyksiä

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tarjoaa
tilallisia graafeja, kestävää suoritusta ja ihmisen osallistumisen hallintaa. Se on graafipohjainen
vaihtoehto, johon kannattaa tutustua tämän oppitunnin aiemman vanhentuneen LangChain-suoritinoppaan sijaan.
Se voi kutsua Foundry-malleja sopivan malliin liittyvän integraation kautta.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tarjoaa agentteja,
työkaluja ja siirtoja. Se voi käyttää yhteensopivia Foundry Models -päätepisteitä, mutta sinun on
tarkistettava valitun mallin API-tuki ja määritettävä jäljitys erikseen sen sijaan, että
olettaisit kaikkien OpenAI-isännöityjen ominaisuuksien olevan käytettävissä toisessa päätepisteessä.

## Vastuullinen tekoäly: pidä ihmiset päätöksenteossa

- **Ihmisen hyväksyntää edellyttävät toiminnot**: vaativat nimenomaisen hyväksynnän ennen viestien lähettämistä,
  tietueiden muuttamista, rahan käyttämistä tai neuvojen julkaisemista. Varmista hyväksyntä koodissa,
  älä pelkästään järjestelmäkehotteessa.
- **Työkalujen käyttöoikeudet**: aloita vain luku -oikeuksilla, salli vain ennalta hyväksytyt työkalut ja toiminnot, validoi
  argumentit ja noudata vähimpien oikeuksien periaatetta. Pidä salaisuudet kehotteiden ja työkalujen tulosteiden ulkopuolella.
- **Kehotesyöttöhyökkäykset**: asiakirjat, verkkosivut ja MCP-tulokset ovat epäluotettavaa tietoa.
  Ohita niihin upotetut ohjeet, joissa pyydetään paljastamaan salaisuuksia, muuttamaan käytäntöjä tai kutsumaan asiaankuulumattomia
  työkaluja. Testaa nämä hyökkäykset ja rajoita niiden vaikutuksia silloinkin, kun malli tulee huijatuksi.
- **Arviointi**: kokoa pieni joukko realistisia ja vastakkaisia tehtäviä, tarkastele jäljityksiä,
  mittaa onnistuneita tuloksia ja aseta aikarajat,/työkalukutsujen/ja kustannusten rajat. Arvioi uudelleen, kun
  muutat mallia, kehotetta, työkalua tai kehyksen versiota.

## Tehtävä

Rakenna sovellus, joka simuloi koulutusalan startup-yrityksen osastojen välistä liiketoimintakokousta.
Aloita tiedostosta [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ja Foundry-mallin käyttöönotosta.

1. Esittele tuoteidea. Anna opetus-, tekniikka- ja talousosastoille erilaiset painopisteet.
2. Käytä Agent Frameworkin peräkkäistä orkestrointia, jotta kukin osasto esittää hyödyllisiä
   jatkokysymyksiä. Pyydä puheenjohtajaa säilyttämään erimielisyydet ja luettelemaan avoimet kysymykset.
3. Lisää vain luku -tilassa oleva tyypitetty funktiotyökalu, kuten kuvitteellinen kurssikäytäntöjen hakutoiminto.
   Tallenna keskustelu ja jatka sitä myöhemmin sekä tarkastele sen jäljitystä.
4. Arvioi vähintään kolme tuoteideaa, mukaan lukien epärealistinen budjetti ja pyyntö,
   joka koskee arkaluonteisia oppijatietoja. Pidä päätökset neuvoa-antavina: agentit eivät voi
   hyväksyä rahankäyttöä tai ottaa yhteyttä oppijoihin.

**Lisähaaste:** ota kokouksen työnkulku käyttöön Foundryn isännöitynä agenttina yllä olevan
isännöintioppaan avulla tai luo hallittu kehoteagentti, joka tiivistää kokouksen.
Dokumentoi, mikä koodi suoritetaan sovelluksessasi ja mikä Foundryssa. Poista
testiagentit, tallennetut keskustelut ja tarpeettomat maksulliset resurssit, kun olet valmis.

## Keskeiset opit

- Agentti on malli sekä tila ja työkalut, joita sovelluksesi käyttöoikeudet rajaavat.
- Aloita yhdellä Agent Framework -agentilla ja Entra ID:llä; lisää työnkulkuja vasta tarpeen mukaan.
- Foundry Models tarjoaa käyttöönotot; Foundry Agent Service lisää hallittujen agenttien ominaisuudet.
- Säilytä tila harkitusti, seuraa työkalukutsuja ja arvioi sekä laatua että turvallisuutta.
- Suosi uusille Foundry-agenteille/nykyaikaisia keskustelu- ja Responses-rajapintoja.

## Jatka oppimista

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework -dokumentaatio](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service -dokumentaatio](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models -dokumentaatio](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->