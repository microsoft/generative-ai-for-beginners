[![Tekoälyagentteja käsittelevän oppitunnin video (tallennettu ennen joulukuun 2026 päivitystä)](../../../translated_images/fi/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tekoälyagenttien rakentaminen

## Johdanto

Tekoälyagentit yhdistävät kielimallin työkaluihin ja keskustelutilaan. Sen sijaan, että agentti vain
ehdottaisi, mitä pitäisi tehdä, se voi valita käytettävissä olevan työkalun, tarkastella sen tulosta ja
päättää, mitä tehdä seuraavaksi. Sinä kehittäjänä päätät, mitä toimintoja se voi suorittaa.

Tässä oppitunnissa käsitellään kolmea toisiaan täydentävää rakennuspalikkaa Microsoftin alustalla:

- **Microsoft Agent Framework**: agenttien kirjoittamiseen ja orkestrointiin Pythonilla tai .NETillä.
- **Foundry Agent Service**: hallittua palvelua agenttien määrityksiin, keskusteluihin ja työkaluihin.
- **Microsoft Foundry Models**: agenttien käyttämien mallien löytämiseen ja käyttöönottoon.

Alkuperäisessä videossa esitellään aiempia kehyksiä. Seuraa alla olevia esimerkkejä
nykyisestä toteutuksesta. Tuote- ja pakettitiedot tarkistettiin **4. joulukuuta 2026**.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää agentin määritelmän **LLM + tila + työkalut** .
- Rakentaa Agent Framework -agentin tyypitetyllä funktiotyökalulla ja Microsoft Entra ID -todennuksella.
- Säilyttää keskustelutilan ja koordinoida useita agentteja.
- Valita oman agenttisovelluksen suorittamisen ja Foundry Agent Servicen käytön välillä.
- Arvioida agentin toimintaa ja suojata työkaluja käyttöoikeuksilla ja ihmisen hyväksynnällä.

## Mitä tekoälyagentit ovat?

**Tekoälyagentit antavat suurille kielimalleille ((LLM)) mahdollisuuden suorittaa tehtäviä antamalla niille pääsyn
tilaan ja työkaluihin.**

![Agentti yhdistää kielimallin, keskustelutilan ja työkalut käyttäjän pyynnön toteuttamiseksi.](../../../translated_images/fi/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suuri kielimalli** – Malli tulkitsee pyynnön ja ehdottaa seuraavaa toimintoa.
Foundry-luettelossa olevia esimerkkejä ovat `gpt-5-mini` (versio `2025-08-07`),
`gpt-5.4-mini` (versio `2026-03-17`) ja `Llama-3.3-70B-Instruct`. Nämä ovat
yleisesti saatavilla ((GA)) tarkistetun
[mallin elinkaaritaulukon](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA-tila ei tarkoita, että malli olisi saatavilla kaikilla alueilla tai yhteensopiva kaikkien työkalujen kanssa. Tässä oppitunnissa
käytetään kurssin oletusmallia, `gpt-5-mini`, joka otetaan käyttöön itse valitsemallasi nimellä.

**Tila** – Keskusteluhistoria, työkalujen tulokset ja sovelluksen tiedot tarjoavat kontekstin
seuraavaa vuoroa varten. Tila ei ole sama asia kuin mallin koulutus, eikä se
säily automaattisesti prosessin uudelleenkäynnistyksen jälkeen.

**Työkalut** – Funktiot, hakupalvelut, API:t tai muut agentit suorittavat tiettyjä tehtäviä.
Malli pyytää työkalukutsua; sovelluksesi tai palvelu suorittaa sen.
Työkalun antaminen mallille ei anna sille oikeutta ohittaa sovelluksesi käyttöoikeuksien valvontaa.

## Milloin kannattaa käyttää agentteja

Agenteista on hyötyä, kun seuraava vaihe riippuu tehtävän aikana löydetyistä tiedoista.
Koulutusavustaja voisi hakea kurssiohjeita, tarkistaa oppitunnin esitietovaatimukset ja
esittää oppijalle tarkentavan kysymyksen. Tukipalvelun agentti voisi selvittää ongelman ja laatia
tukipyynnön ihmisen hyväksyttäväksi.

Käytä tavallista koodia kiinteään laskentaan tai ennakoitavaan toimintasarjaan. Käytä hakua ja
yksittäistä mallikutsua, kun tarvitset vain dokumentteihin perustuvan vastauksen. Useat agentit
lisäävät viivettä, kustannuksia ja virhetilanteita: aloita yhdellä ja lisää muita vain selvästä syystä.

| Tarpeesi | Sopiva lähtökohta | Mitä ylläpidät |
| --- | --- | --- |
| Mukautettu Python- tai/.NET-logiikka, eksplisiittiset työnkulut ja paikalliset työkalut | Microsoft Agent Framework | Sovelluksesi, sen isännöinti, tilan tallennus ja telemetria |
| Hallittujen agenttien määritykset, palvelinpuolen työkalut ja keskustelut | Foundry Agent Service | Agentin määritykset, käyttöoikeudet, arvioinnit ja yhdistetyt resurssit; Foundry ylläpitää agenttipalvelua |
| Olemassa oleva graafipohjainen sovellus tai muu ekosysteemi | Muut kehykset, kuten LangGraph | Sovelluksesi ja kehysintegraatiot; Foundry voi silti tarjota malleja |

Nämä vaihtoehdot eivät sulje toisiaan pois. Agent Framework voi kutsua Foundry Agent Serviceä,
ja Agent Framework -koodi voidaan paketoida Foundryssa isännöidyksi agentiksi.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tarjoaa luettelon Microsoftin, OpenAI:n ja muiden palveluntarjoajien malleista. Tarkista
mallin kortista sen käyttöoikeus, elinkaari, tuetut API:t, työkalukutsut, alueet ja hinnoittelu.
Älä oleta, että mallin nimen vaihtaminen säilyttää agentin toiminnan.

### Ota malli käyttöön ja todenna

1. Seuraa [kurssin palveluntarjoajan määritysohjeita](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ja [Foundry-resurssin pika-aloitusohjetta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   luodaksesi Foundry-resurssin ja projektin Azure-tilaukseesi.
2. Valitse [Foundry-luettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   ja ota se käyttöön käytettävissä olevalla `gpt-5-mini` käyttöönotolla. **Global Standard** -käyttöönotto.
   Merkitse muistiin **käyttöönoton nimi**, eikä pelkästään luettelossa näkyvää mallin tunnusta.
3. Kopioi **projektin päätepiste** projektisi tervetuloa-sivulta eli/yleiskatsaussivulta. Se näyttää tältä:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Pyydä järjestelmänvalvojaltasi **Foundry User** -rooli ((aiemmin **Azure AI User**) ) sopivassa Foundry-laajuudessa
   mallien ja agenttien kutsumista varten. Resurssien tai käyttöönottojen luominen edellyttää lisä
   käyttöoikeuksia; katso [pika-aloitusohjeen edellytykset](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Asenna [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   suorita `az login`, ja valitse tarkoitettu tilaus komennolla `az account set --subscription <subscription-id>`.
   Esimerkeissä käytetään `AzureCliCredential` paikallisesti. Azuressa kannattaa käyttää tarkoitusta varten
   määritettyä hallittua identiteettiä kehittäjän CLI-istunnon sijasta.

> [!IMPORTANT]
> Foundry on helppo tapa tutustua malleihin, **mutta se ei takaa ilmaista päättelyä**.
> Tarkista kokeilujakson ehdot, tilauksen laskutus, mallien ja työkalujen maksut sekä kiintiöt ennen
> esimerkkien suorittamista. Aseta budjetti ja poista tarpeettomat resurssit.

### Ymmärrä käyttöönottovaihtoehdot

**Serverless API** tarkoittaa, että Microsoft ylläpitää päättelyinfrastruktuuria. Tässä
vaihtoehdossa **Standard** -käyttöönotot laskutetaan tunnuskohtaisesti, kun taas **Provisioned** -käyttöönotot
varaavat läpäisykapasiteettia. Global-, Data Zone- ja maantieteelliset vaihtoehdot vaikuttavat siihen,
missä päättely suoritetaan. Provisioned-kapasiteettia ei yleensä tarvita tässä harjoituksessa.
Hallittu laskenta on erillinen vaihtoehto malleille, jotka tarvitsevat omistetun laskentakapasiteetin.
Katso [käyttöönottotyyppien vertailu](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, - `2025-11-18`versio on yleisesti saatavilla (GA), ja se valitsee tuettujen taustalla olevien
mallien joukosta. Se ei korvaa työkalujen yhteensopivuuden tarkistamista tai tulosten arviointia.
Käytä tässä oppitunnissa tiettyä käyttöönottoa, jotta vertailuja on helpompi tulkita.

> [!NOTE]
> **Käytitkö aiemmin GitHub Modelsia? Näin vaihdat.** Palvelun tuki päättyi
> **30. heinäkuuta 2026**, , mukaan lukien sen päättely-API. Luo Foundry-projekti, ota
> malli käyttöön, vaihda päätepiste ja korvaa vanha mallin käyttöoikeustunnus Entra ID -
> todennuksella. Poista vanha mallin käyttöoikeussalaisuus ympäristöstäsi.
> Katso [virallinen siirto-opas](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Seuraavassa vertaillaan siirtymistä, **eikä esitetä suoritettavaa vanhaa esimerkkiä**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kokonainen [mallin käyttöesimerkki](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) lataa mallin `.env`, todentaa käyttäjän,
kutsuu käyttöönotettua mallia ja sulkee asiakkaansa. Projektin päätepisteet ja resurssien
päätepisteet ovat eri asioita: älä lisää projektipolkua resurssin päätepisteeseen arvaamalla.

**API-avaimen vaihtoehto:** resurssin `/openai/v1/`
päätepistettä käyttävät kurssiesimerkit voivat välittää avaimen kohteesta `AZURE_INFERENCE_CREDENTIAL` OpenAI-asiakkaalle.
Tässä se ei ole oletus. Älä välitä avainta Entra-tunnistetietona tai oleta, että
resurssiavain antaa pääsyn projektin agentinhallinta-API-rajapintoihin.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
on Microsoftin avoimen lähdekoodin kehys Python- ja .NET-agentteihin sekä moniagenttityönkulkuihin.
Se on Microsoftin suosittelema koodikeskeinen lähtökohta tälle oppitunnille.
Kehys suoritetaan sovelluksessasi; sen valitseminen ei automaattisesti isännöi
koodiasi tai säilytä tilaasi.

### Valmistele tämän oppitunnin ympäristö

Käytä **Python 3.14.11:tä** uutta ympäristöä varten; **Python 3.12** on kurssin vähimmäisversio.
Pidä tämän oppitunnin lukitut Agent Framework -paketit erillisessä virtuaaliympäristössä
sen sijaan, että sekoittaisit ne kurssin juurihakemiston riippuvuuksiin.

Luo hakemistosta `17-ai-agents`virtuaaliympäristö ja aktivoi se
[paikallisen määrityksen ohjeiden mukaan](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), ja suorita sitten:

```bash
python -m pip install -r python/requirements.txt
```

Kopioi tiedosto [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) tiedostoksi `.env` **tähän oppitunnin hakemistoon**, ja määritä sitten
`FOUNDRY_PROJECT_ENDPOINT` sekä `FOUNDRY_MODEL` projektisi päätepisteeseen ja käyttöönoton nimeen
. Mallin API-avainta ei tarvita. Python-komentosarjat lataavat juuri tämän tiedoston
eivätkä korvaa olemassa olevia ympäristömuuttujia.

Esimerkeissä käytetään lukittuja versioita `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ja
`python-dotenv==1.2.4`. Tarkista
[PyPI-paketti](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ja [alkuperäinen tietovarasto](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
ennen päivittämistä: pakettien versiot eivät ole kaikki samoja.

### Yksi agentti ja tyypitetty funktiotyökalu

Suorita kokonainen [Python-esimerkki](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktio `get_course_policy(topic: str) -> str` palauttaa pienen, selkeästi fiktiiviseksi merkityn
koulutuskäytännön. Mallille esitellään työkalua `@tool` koristelijan, parametrin tyypin ja dokumentaatiomerkkijonon avulla.
kuvaa työkalun mallille. `FoundryChatClient` yhdistää projektisi palveluun käyttämällä
`AzureCliCredential`; `Agent` käsittelee työkalukutsujen silmukan.

Tämä on vain luku -työkalu, jonka sisältö on kiinteä, ei toimiva koulun käytäntöpalvelu.
Todellisessa sovelluksessa validoi työkalun argumentit ja valvo kirjautuneen käyttäjän
käyttöoikeuksia työkalun sisällä, mallin ohjeista riippumatta.

Asenna vastaavaa .NET-esimerkkiä varten **..NET 8 SDK tai uudempi**, ja suorita sitten hakemistosta
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) käyttää `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ja `DefaultAzureCredential`, ja lataa saman oppitunnin `.env`.
Projektin [projektitiedosto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) lukitsee versiot `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ja `dotenv.net` 4.2.0.
NuGet [paketti](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
sisältää Agent Frameworkin ydinkomponenttien riippuvuudet.

### Säikeet, istunnot ja pysyvä tallennus

Vanhemmissa opetusohjelmissa keskustelusäilöä kutsutaan *säikeeksi*. Nykyisessä Agent
Frameworkin API:ssa se on **AgentSession**. Käytä samaa istuntoa vuorojen välillä; muuten
jatkokysymyksellä ei ehkä ole kontekstia.

Python-esimerkki luo istunnon komennolla `agent.create_session()`, suorittaa kaksi vuoroa,
sarjallistaa sen komennolla `session.to_dict()` ja palauttaa sen komennolla `AgentSession.from_dict()`.
Suorita esimerkki uudelleen tallennetun istunnon jatkamiseksi. Vastaava .NET-esimerkki luo istunnon komennolla
`CreateSessionAsync()`, sarjallistaa sen komennolla `SerializeSessionAsync()` ja palauttaa sen komennolla
`DeserializeSessionAsync()`.

Esimerkit tallentavat tilan oppitunnin ohitettuun `.state` hakemistoon. Tämä on
opetusta helpottava ratkaisu, **ei usean käyttäjän pysyvän tallennuksen toteutus**. Suojaa ja salaa
tuotantokäyttöön tarkoitettu tallennus, määritä säilytysrajat ja tarkista käyttäjän/vuokraajan omistajuus ennen
keskustelun jatkamista. Paikallinen istunto voi viitata palvelinpuolen historiaan; tämän viittauksen
tallentaminen ei ole palvelun tietojen erillinen varmuuskopio.
Katso [istuntojen tallennusohjeet](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ja isännöidyt työkalut

Valinnainen [työkaluesimerkki](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) havainnollistaa kahta erillistä vaihtoehtoa:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** suorittaa Pythonia palvelun hallitsemassa ympäristössä, ei
kannettavallasi. Sillä voi laskea tilastoja tai tuottaa kaavion, ja työkalusta veloitetaan erikseen.
Esimerkissä käytetään `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocolia ((MCP))** työkalujen tarjoamiseen vakiomuotoisella rajapinnalla.
`FoundryChatClient.get_mcp_tool()` käskee Foundrya kutsumaan etäkäytössä olevaa MCP-palvelinta.
Esimerkki sallii vain toiminnon `microsoft_docs_search` julkisella Microsoft Learn -palvelimella
ja sallii nimenomaisesti tämän vain luku -haun automaattisen suorittamisen. Se ei
anna pääsyä mielivaltaisiin työkaluihin tai yksityisiin tietoihin. Etäkäytössä olevaa MCP-palvelinta täytyy silti
jonkun ylläpitää: isännöity *työkalun suoritus* ei tarkoita, että Foundry isännöisi kaikkia
kolmannen osapuolen MCP-palvelimia.

Vaadi sivuvaikutuksia aiheuttaville työkaluille hyväksyntä ja toteuta hyväksynnän edestakainen käsittely
ennen suorittamista. Älä koskaan käytä rajoittamatonta automaattista hyväksyntää epäluotetulle MCP-palvelimelle.
Katso [isännöidyt MCP-työkalut](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Moniagenttityönkulut

Nykyiset Python-orkestroinnin rakentajat ovat `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ja `GroupChatBuilder` Agent Frameworkissa. `agent_framework.orchestrations`.
Peräkkäinen käsittely välittää kontekstin työnkulussa eteenpäin; rinnakkainen käsittely jakaa työn
osiin; hallinnan siirto luovuttaa ohjauksen; ryhmäkeskustelu koordinoi yhteistä keskustelua.
Katso [sekventiaalisen työnkulun opas](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
ennen monimutkaisempien mallien lisäämistä.

Kokonainen [liikekokousesimerkki](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) käyttää sekventiaalista
työnkulkua: opetuksesta vastaava johtaja, tekniikasta vastaava johtaja ja lopuksi puheenjohtaja. Kukin osallistuja näkee
aiemman keskustelun, ja puheenjohtaja kokoaa ratkaisemattomat kysymykset sen sijaan, että
väittäisi liiketoimintapäätöksen tulleen hyväksytyksi.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-havainnoitavuus

Python-agentti ja työnkulku kutsuvat `configure_otel_providers()`. Jäljitystietojen tarkastelemiseksi
paikallisesti aseta `ENABLE_CONSOLE_EXPORTERS=true` oppitunnissa `.env`. Keräintä varten
määritä `OTEL_EXPORTER_OTLP_ENDPOINT` ja asianmukainen viejän todennus.
Jätä arkaluonteisen sisällön tallennus pois käytöstä: kehotteet, oppijoiden tiedot ja työkalujen tulokset
saattavat sisältää henkilötietoja.

Application Insightsin yhdistäminen Foundry-projektiin ei **automaattisesti** instrumentoi
paikallista sovellustasi. Määritä sovelluksesi viejä lähettämään
jäljitystietonsa ja käytä Foundryn jäljitystietojen/arviointia työkalujen valintojen, virheiden, viiveen,
kustannusten ja vastausten laadun tarkasteluun. Katso [Pythonin ja .NETin havainnoitavuusopas](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja käyttöön. A **kehote
agentti** tallentaa versioidun määritelmän (mallista, ohjeista ja työkaluista) Foundryyn.
A **isännöity agentti** paketoi oman koodisi suoritettavaksi Foundryn hallitussa infrastruktuurissa.
An **tilapäinen agentti**, kuten Agent Framework -esimerkissämme, säilyttää määritelmänsä
sovelluksessasi ja kutsuu samalla Foundry-projektin Responses-rajapintaa.

Valitse hallittu kehoteagentti, kun malli, ohjeet ja hallitut työkalut ovat
riittäviä. Valitse oma Agent Framework -prosessi, kun tarvitset mukautettua sovelluslogiikkaa,
paikallisia työkaluja tai hallintaa isännöinnistä. Nämä vaihtoehdot voivat käyttää samoja malleja ja
palvelinpuolen työkaluja; ne eivät ole kilpailevia SDK:ita.

### Agentin luominen projektiin

Avaa Foundry-portaalissa projektisi ja sen **Agentit** sivu, luo kehote
agentti, valitse käyttöönotto, lisää ohjeet ja kokeile sitä leikkikentässä.
Lisää vain tarvittavat työkalut ja yhteydet. Portaalin nimet voivat muuttua;
[kehoteagentin pika-aloitusopas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sisältää ajantasaiset vaiheet.

Vastaava SDK-esimerkki:

```bash
python python/managed_agent.py
```

Tämä [kokonainen esimerkki](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) käyttää `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. Se luo
yksilöllisesti nimetyn opetusagentin, ohjaa sen Responses-päätepisteen nimenomaisesti uuteen
versioon, suorittaa kaksi vuoroa ja poistaa sen jälkeen keskustelun, vastaukset ja väliaikaisen agentin.
Se ei ota paikallista funktiotyökalua käyttöön:
paikallisen koodin on pysyttävä kutsujassa tai se on isännöitävä erikseen.

### Viestit ja suorituksen elinkaari

Luo **uusia agentteja varten**, agenttiversio, luo **keskustelu**, ja lähetä
syöte käyttämällä **Responsesia**. Keskustelu tallentaa viestejä ja muita kohteita, kuten
työkalukutsujen/tuloksia; vastaus edustaa suoritusta ja sen tulostetta. Käytä
keskustelun tunnusta uudelleen jatkokyselyssä. Paikallista työkalua tai hyväksyntää edellyttävä vastaus ei ole
valmis ennen kuin kutsuja toimittaa pyydetyn tuloksen tai hyväksynnän.

Saatat edelleen kohdata **säikeitä, viestejä ja suorituksia** Foundryn *perinteisessä (versiossa)*:
luo säie, lisää käyttäjäviesti, luo suoritus, käsittele vaaditut toiminnot ja
tarkista valmistuminen tai/virhe ennen avustajan viestien lukemista. Älä sekoita näitä
SDK-objekteja tai elinkaarikutsuja nykyisiin keskustelujen/Responses-esimerkkeihin.
Uusi kehitys perustuu tässä
[projektin Responses API -pika-aloitusoppaaseen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisäänrakennetut työkalut ja yhteydet

Seuraavat ovat nykyisten ohjeiden GA-työkaluvaihtoehtoja, ellei niitä nimenomaisesti
ole merkitty esiversioiksi. Tarkista kunkin
työkalun malli- ja/aluevaatimukset sekä yhteyden käyttöoikeudet; se, että palvelu on GA-tasoinen,
ei tarkoita, että jokainen siihen liittyvä ominaisuus olisi GA-tasoinen.

| Työkalu | Käyttötarkoitus ja saatavuusrajoitukset |
| --- | --- |
| [Tiedostohaku](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hae ladatuista tiedostoista/vektorivarastoista; hallitse latausoikeuksia ja tallennuskustannuksia. |
| [Koodin tulkki](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Suorita Pythonia hallitussa ympäristössä; käytöstä veloitetaan lisämaksu. |
| [Perustaminen Bing-hakuun](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Perusta vastaukset julkiseen verkkotietoon ja säilytä viittaukset. Bing Custom Search on **(esiversio)** eikä sitä käytetä tässä. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hae yhdistetystä hakuindeksistä; hakuresurssi ja sen tietojen käyttöoikeudet ovat edelleen vastuullasi. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Tuo toimintoja tuetusta OpenAPI-määrityksestä; määritä todennus ja rajoita toimintoja. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Yhdistä etätyökalupalvelimiin nimenomaisilla sallittujen luetteloilla ja hyväksyntäkäytännöillä. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Yhdistä isännöity liiketoimintalogiikkasi dokumentoidun jonopohjaisen työkalun tai MCP-palvelimen kautta; ota funktio käyttöön ja suojaa se erikseen. |

[A2A-työkalutyyppi `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
tukee protokollan versiota 1.0 ja on GA-tasoinen. Vanhempi `a2a_preview` integraatio on
**(esiversio)**. Toisen agentin yhdistäminen delegoi työn päätepisteen kautta; se
ei tarjoa samoja suorituksen semantiikkoja kuin prosessin sisäinen sekventiaalinen työnkulku.
Tee tämän oppitunnin moniagenttiharjoitus Agent Frameworkilla sen sijaan, että kopioisit
perinteisiä yhdistettyjen agenttien esimerkkejä uuteen SDK:hon.

### Identiteetti, turvallisuus ja arviointi

Käytä Entra ID:tä, rajattuja rooleja ja hallittuja identiteettejä työkuormille. Kutsujan oikeus
kutsua agenttia ei automaattisesti anna lupaa käyttää sen jatkokäsittelyssä tarvittavia tietoja.
Määritä työkaluyhteyksien identiteetit ja tietojen käyttöoikeudet harkiten.

Foundry tarjoaa sisällön turvallisuutta koskevia hallintakeinoja ja jäljitystietojen/arviointitoimintoja.
Arvioi tehtävän onnistumista, tietopohjaisuutta, sopimatonta tietojen paljastamista, työkalujen valintaa ja
virheistä palautumista, älä vain vastausten sujuvuutta. Sisältösuodattimet eivät korvaa työkalujen
käyttöoikeuksien hallintaa tai ihmisen tekemää tarkistusta.

Agent Framework integroituu tähän palveluun käyttämällä `FoundryChatClient` ja sen
hallittujen agenttien integraatioita. Jos tarvitset hallitun päätepisteen omalle työnkulullesi,
noudata [Foundryn isännöityjen agenttien opasta](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
äläkä oleta, että kehoteagentin määrityksen luominen lataa Python- tai .NET-koodia.

## Muita kohtaamiasi kehyksiä

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tarjoaa
tilallisia graafeja, kestävää suoritusta ja ihmisen osallistumiseen perustuvaa hallintaa. Se on graafipohjainen
vaihtoehto, jota kannattaa opetella tämän oppitunnin aiemman, vanhentuneeseen LangChain-suorittimeen perustuneen opetusohjelman sijaan.
Se voi kutsua Foundry-malleja sopivan malliintegràation kautta.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tarjoaa agentteja,
työkaluja ja siirtoja. Se voi käyttää yhteensopivia Foundry Models -päätepisteitä, mutta sinun on
tarkistettava valitun mallin API-tuki ja määritettävä jäljitystiedot erikseen sen sijaan, että
olettaisit kaikkien OpenAI-isännöityjen ominaisuuksien olevan saatavilla toisessa päätepisteessä.

## Vastuullinen tekoäly: pidä ihmiset ohjaksissa

- **Ihmisen hyväksyntää edellyttävät vaiheet**: vaativat nimenomaisen hyväksynnän ennen viestien lähettämistä,
  tietueiden muuttamista, rahan käyttämistä tai neuvojen julkaisemista. Varmista hyväksyntä koodissa,
  älä pelkästään järjestelmäkehotteessa.
- **Työkalujen käyttöoikeudet**: aloita vain luku -oikeuksilla, salli työkalut ja toiminnot erikseen, validoi
  argumentit ja noudata vähimpien oikeuksien periaatetta. Pidä salaisuudet poissa kehotteista ja työkalujen tulosteista.
- **Kehoteruiskutus**: asiakirjat, verkkosivut ja MCP-tulokset ovat epäluotettavia tietoja.
  Ohita niihin upotetut ohjeet, joissa pyydetään paljastamaan salaisuuksia, muuttamaan käytäntöjä tai kutsumaan asiaan kuulumattomia
  työkaluja. Testaa nämä hyökkäykset ja rajoita niiden vaikutuksia, vaikka malli tulisi huijatuksi.
- **Arviointi**: laadi pieni joukko realistisia ja vastakkaisia tehtäviä, tarkastele jäljitystietoja,
  mittaa onnistuneita tuloksia ja aseta aika- ja/työkalukutsu-/kustannusrajat. Arvioi uudelleen, kun muutat
  mallia, kehotetta, työkalua tai kehyksen versiota.

## Tehtävä

Rakenna sovellus, joka simuloi koulutusalan startup-yrityksen osastojen välistä
liikekokousta. Aloita tiedostosta [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ja Foundry-mallisi käyttöönotosta.

1. Esittele tuoteidea. Anna opetukselle, tekniikalle ja taloudelle omat painopisteet.
2. Käytä Agent Frameworkin sekventiaalista orkestrointia niin, että kukin osasto esittää hyödyllisiä
   jatkokysymyksiä. Pyydä puheenjohtajaa säilyttämään erimielisyydet ja listaamaan avoimet kysymykset.
3. Lisää vain luku -tilassa oleva tyypitetty funktiotyökalu, kuten kuvitteellinen kurssikäytäntöjen hakutoiminto.
   Tallenna keskustelu ja jatka sitä myöhemmin sekä tarkastele sen jäljitystietoja.
4. Arvioi vähintään kolme esitystä, mukaan lukien epärealistinen budjetti ja pyyntö,
   joka koskee arkaluonteisia oppijatietoja. Pidä päätökset neuvoa-antavina: agentit eivät voi
   hyväksyä menoja tai ottaa yhteyttä oppijoihin.

**Lisähaaste:** Ota kokoustyönkulku käyttöön Foundry-isännöitynä agenttina yllä olevan
isännöintioppaan avulla tai luo hallittu kehoteagentti, joka tiivistää kokouksen.
Dokumentoi, mikä koodi suoritetaan sovelluksessasi ja mikä Foundryssa. Poista
testiagentit, tallennetut keskustelut ja käyttämättömät laskutettavat resurssit, kun olet valmis.

## Keskeiset asiat

- Agentti on malli sekä tila ja työkalut, joita sovelluksesi käyttöoikeudet rajaavat.
- Aloita yhdellä Agent Framework -agentilla ja Entra ID:llä; ota työnkulut käyttöön vasta tarpeen mukaan.
- Foundry Models tarjoaa käyttöönotot; Foundry Agent Service lisää hallittujen agenttien ominaisuuksia.
- Säilytä tila harkitusti, seuraa työkalukutsuja ja arvioi sekä laatua että turvallisuutta.
- Suosi uusien Foundry-agenttien kehityksessä/nykyisiä Conversations- ja Responses-rajapintoja.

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