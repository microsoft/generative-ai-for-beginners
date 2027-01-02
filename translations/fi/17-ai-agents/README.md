[![Tekoälyagenttien oppituntivideo (tallennettu ennen tätä joulukuun 2026 päivitystä)](../../../translated_images/fi/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tekoälyagenttien rakentaminen

## Johdanto

Tekoälyagentit yhdistävät kielimallin työkaluihin ja keskustelutilaan. Sen sijaan, että
agentti vain ehdottaisi, mitä tehdä, se voi valita käytettävissä olevan työkalun, tarkastella sen tulosta ja
päättää, mitä tehdä seuraavaksi. Sinä kehittäjänä päätät, mitä toimintoja se saa tehdä.

Tässä oppitunnissa käsitellään kolmea toisiaan täydentävää Microsoftin alustan rakennuspalikkaa:

- **Microsoft Agent Framework**: agenttien kirjoittamiseen ja orkestrointiin Pythonilla tai .NETillä.
- **Foundry Agent Service**: hallittuun palveluun agenttimääritelmille, keskusteluille ja työkaluille.
- **Microsoft Foundry Models**: agenttien käyttämien mallien etsimiseen ja käyttöönottoon.

Alkuperäisellä videolla esitellään aiempia kehyksiä. Noudata alla olevia esimerkkejä
nykyisen toteutuksen osalta. Tuote- ja pakettitiedot tarkistettiin **4. joulukuuta 2026**.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää **LLM + tila + työkalut** -määritelmän mukaisen agentin.
- Rakentaa Agent Framework -agentin tyypitetyllä funktiotyökalulla ja Microsoft Entra ID -todennuksella.
- Säilyttää keskustelutilan ja koordinoida useita agentteja.
- Valita oman agenttisovelluksen suorittamisen ja Foundry Agent Servicen käytön välillä.
- Arvioida agentin toimintaa ja suojata työkalut käyttöoikeuksilla sekä ihmisen hyväksynnällä.

## Mitä tekoälyagentit ovat?

**Tekoälyagentit antavat suurille kielimalleille (LLM:t) mahdollisuuden suorittaa tehtäviä antamalla niille pääsyn
tilaan ja työkaluihin.**

![Agentti yhdistää kielimallin, keskustelutilan ja työkalut käyttäjän pyynnön toteuttamiseksi.](../../../translated_images/fi/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suuri kielimalli** – Malli tulkitsee pyynnön ja ehdottaa seuraavaa toimintoa.
Kurssitekstin oletusarvo on `gpt-6-luna` (Azure-versio `2026-09-22`), joka otetaan käyttöön valitsemallasi
nimellä. Sen julkaistu käytöstäpoistoajankohta on **11. maaliskuuta 2028**. GA-merkintä ei
takaa saatavuutta kaikilla alueilla, yhteensopivuutta työkalujen kanssa eikä kuuden kuukauden takuuta.
Tutustu [palveluntarjoajan elinkaaritarkistukseen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
ja vahvista sitten tämän oppitunnin agenttityökalujen ja keskustelutilan toiminta omassa käyttöönotossasi.
Käytä Responses-rajapintaa työkalujen kanssa päättelyyn; Chat Completions -funktiokutsut vaativat
`reasoning_effort="none"` tätä mallia varten.

**Tila** – Keskusteluhistoria, työkalujen tulokset ja sovelluksen tiedot antavat kontekstin
seuraavaa vuoroa varten. Tila ei ole sama asia kuin mallin koulutus, eikä se
säily automaattisesti prosessin uudelleenkäynnistyksen jälkeen.

**Työkalut** – Funktiot, hakupalvelut, API:t tai muut agentit suorittavat tiettyjä tehtäviä.
Malli pyytää työkalukutsua; sovelluksesi tai palvelu suorittaa sen.
Työkalun antaminen mallille ei anna sille oikeutta ohittaa sovelluksesi pääsynhallintaa.

## Milloin agentteja kannattaa käyttää

Agentit ovat hyödyllisiä, kun seuraava vaihe riippuu tehtävän aikana löydetyistä tiedoista.
Oppimisavustaja voisi hakea kurssiohjeita, tarkistaa oppitunnin esitietovaatimukset ja
esittää oppijalle tarkentavan kysymyksen. Tukipalvelun agentti voisi diagnosoida ongelman ja laatia
tukipyynnön henkilön hyväksyttäväksi.

Käytä tavallista koodia kiinteään laskutoimitukseen tai ennakoitavaan toimintaketjuun. Käytä hakua ja
yhtä mallikutsua, kun tarvitset vain asiakirjoihin perustuvan vastauksen. Useat agentit
lisäävät viivettä, kustannuksia ja virhetilanteita: aloita yhdellä ja lisää muita vain selvästä syystä.

| Tarpeesi | Sopiva lähtökohta | Mitä ylläpidät |
| --- | --- | --- |
| Mukautettu Python-//.NET-logiikka, eksplisiittiset työnkulut ja paikalliset työkalut | Microsoft Agent Framework | Sovelluksesi, isännöinti, tilan tallennus ja telemetria |
| Hallittavat agenttimääritelmät, palvelinpuolen työkalut ja keskustelut | Foundry Agent Service | Agentin määritys, käyttöoikeudet, arvioinnit ja yhdistetyt resurssit; Foundry ylläpitää agenttipalvelua |
| Olemassa oleva graafipohjainen sovellus tai muu ekosysteemi | Muut kehykset, kuten LangGraph | Sovelluksesi ja kehyksen integraatiot; Foundry voi silti tarjota malleja |

Nämä eivät sulje toisiaan pois. Agent Framework voi kutsua Foundry Agent Serviceä,
ja Agent Framework -koodi voidaan paketoida Foundryssa isännöidyksi agentiksi.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
tarjoaa luettelon Microsoftin, OpenAI:n ja muiden palveluntarjoajien malleista. Tutustu
mallikorttiin saadaksesi tietoa lisenssistä, elinkaaresta, tuetuista API-rajapinnoista, työkalukutsuista, alueista ja hinnoittelusta.
Älä oleta, että mallin nimen vaihtaminen säilyttää agentin toiminnan.

### Ota malli käyttöön ja todenna

1. Noudata [kurssin palveluntarjoajan määritysohjeita](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ja [Foundry-resurssin pika-aloitusohjetta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   luodaksesi Foundry-resurssin ja projektin Azure-tilaukseesi.
2. Valitse [Foundry-luettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   versio `gpt-6-luna` ja ota se käyttöön käytettävissä olevalla `2026-09-22` Global Standard **-käyttöönotolla.** Kirjaa muistiin
   käyttöönoton nimi **– älä pelkästään luettelon mallin tunnusta.**, Kopioi
3. projektin päätepiste **projektisi tervetuloa-** yleisnäkymäsivulta. Se näyttää tältä:/Pyydä järjestelmänvalvojaasi myöntämään
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Foundry User **-rooli** (aiemmin (Azure AI User **) sopivassa Foundry-laajuudessa**) mallien ja agenttien kutsumista varten. Resurssien tai käyttöönottojen luominen vaatii lisä-
   oikeuksia; katso
   pika-aloituksen edellytykset [Asenna](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Azure CLI [, suorita](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ja valitse haluamasi tilaus komennolla `az login`Esimerkeissä käytetään `az account set --subscription <subscription-id>`.
   paikallisesti. Azuressa kannattaa käyttää tarkoituksella `AzureCliCredential` määritettyä hallittua identiteettiä kehittäjän CLI-istunnon sijaan.
   Foundry on vaivaton tapa tutustua malleihin,

> [!IMPORTANT]
> ei lupaus maksuttomasta päättelystä **Tarkista kokeilujakson kelpoisuus, tilauksen laskutus, mallien ja työkalujen maksut sekä kiintiöt ennen**.
> esimerkkien suorittamista. Aseta budjetti ja poista tarpeettomat resurssit.
> Ymmärrä käyttöönottovaihtoehdot

### Palvelimetön API

**tarkoittaa, että Microsoft ylläpitää päättelyinfrastruktuuria. Tässä** vaihtoehdossa
Standard **-käyttöönotot veloitetaan tokenien mukaan, kun taas** Provisioned **-käyttöönotot** varaavat läpäisykapasiteettia. Globaalit, datavyöhykkeeseen perustuvat ja maantieteelliset vaihtoehdot vaikuttavat
siihen, missä päättely käsitellään. Provisioned-kapasiteettia ei yleensä tarvita tähän harjoitukseen.
Hallittu laskenta on erillinen vaihtoehto malleille, jotka tarvitsevat omistetun laskentakapasiteetin.
Katso
käyttöönottotyyppien vertailu [Model router -malli](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**versio**, on GA ja valitsee tuettujen taustalla olevien `2025-11-18`mallien joukosta. Se ei korvaa työkalujen yhteensopivuuden tarkistamista tai tulosten arviointia.
Käytä tässä oppitunnissa tiettyä käyttöönottoa, jotta vertailuja on helpompi tulkita.
Käytitkö aiemmin GitHub Modelsia? Näin vaihdat

> [!NOTE]
> **Palvelun käyttö päättyi.** 30. heinäkuuta 2026
> **, mukaan lukien sen päättely-API. Luo Foundry-projekti, ota**, malli käyttöön, vaihda päätepiste ja korvaa vanha mallin käyttöoikeustunnus Entra ID -
> todennuksella. Poista vanha mallin käyttöoikeussalaisuus ympäristöstäsi.
> Katso
> virallinen siirtymisopas [Seuraava on siirtymien vertailu,](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

ei suoritettava vanha esimerkki **Kokonainen**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

mallin käyttöesimerkki [lataa](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) , todentaa, `.env`kutsuu käyttöönotettua mallia ja sulkee asiakkaansa. Projektin päätepisteet ja resurssin
päätepisteet ovat erilaisia: älä lisää projektipolkua resurssin päätepisteeseen arvaamalla.
API-avaimen vaihtoehto

**Olemassa olevat kurssiesimerkit, joissa käytetään resurssin:** päätepistettä, voivat välittää avaimen kohteesta `/openai/v1/`
OpenAI-asiakkaalle. `AZURE_INFERENCE_CREDENTIAL` Tämä ei ole tässä käytettävä oletustapa. Älä välitä avainta Entra-tunnistetietona tai oleta, että
resurssiavain antaa pääsyn projektin agentinhallinta-API-rajapintoihin.
Microsoft Agent Framework

## Microsoft Agent Framework

[on Microsoftin avoimen lähdekoodin kehys agenteille ja moniagenttisille työnkuluille Pythonissa ja](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
.NETissä. Se on tässä oppitunnissa suositeltu Microsoftin koodikeskeinen lähtökohta.
Kehys suoritetaan sovelluksessasi; sen valitseminen ei automaattisesti isännöi
koodiasi eikä säilytä tilaasi.
Oppitunnin määrittäminen

### Käytä

Python 3.14.11:tä **uudessa ympäristössä;** Python 3.12 **on kurssin vähimmäisversio.** Pidä tämän oppitunnin kiinnitetyt Agent Framework -paketit erillisessä virtuaali-
ympäristössä sen sijaan, että sekoittaisit ne kurssin juurihakemiston riippuvuuksiin.
Luo ja aktivoi hakemistossa

virtuaaliympäristö noudattamalla `17-ai-agents`paikallisia määritysohjeita
[, ja suorita sitten:](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)Kopioi

```bash
python -m pip install -r python/requirements.txt
```

tähän oppituntihakemistoon [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ja määritä sitten `.env` **ja**, projektisi päätepisteeseen ja käyttöönoton
`FOUNDRY_PROJECT_ENDPOINT` nimeen. Mallin API-avainta ei tarvita. Python-skriptit lataavat juuri tämän tiedoston `FOUNDRY_MODEL` korvaamatta olemassa olevia ympäristömuuttujia.
Esimerkeissä kiinnitetään versiot
ja

. Tarkista `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` PyPI-paketti
`python-dotenv==1.2.4`ja
[ylävirran tietovarasto](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ennen päivittämistä: pakettien versiot eivät ole kaikki samoja. [Yksi agentti ja tyypitetty funktiotyökalu](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
Suorita koko

### Python-esimerkki

Funktio [palauttaa pienen, selkeästi fiktiiviseksi merkityn koulutuspolitiikan. Koriste,](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

parametrin tyyppimääritys ja dokumenttimerkkijono `get_course_policy(topic: str) -> str` kuvaavat työkalun mallille.
yhdistää projektisi käyttäen `@tool` ja käsittelee työkalukutsujen silmukan.
Tämä on vain luku -työkalu, jonka sisältö on kiinteä; se ei ole käytössä oleva koulun käytäntöpalvelu. `FoundryChatClient` Todellisessa sovelluksessa validoi työkalun argumentit ja valvo kirjautuneen käyttäjän
`AzureCliCredential`; `Agent` käyttöoikeuksia työkalun sisällä mallin ohjeista riippumatta.

Vastaavaa .NET-esimerkkiä varten asenna
NET 8 SDK tai uudempi
ja suorita sitten hakemistosta

: **.Program.cs**, käyttää
`17-ai-agents`ja

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[, ja lataa saman oppitunnin](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) .NET-esimerkki käyttää `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` projektitiedostoa, `DefaultAzureCredential`johon on kiinnitetty versio `.env`.
1.21.0, ja [NuGet-paketti](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) sisältää Agent Frameworkin ydinkomponenttien riippuvuudet. `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` Säikeet, istunnot ja pysyvä tallennus `dotenv.net` 4.2.0.
Vanhemmissa opetusohjelmissa keskustelusäiliötä kutsutaan [säikeeksi](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Nykyisessä Agent Framework -rajapinnassa se on

### AgentSession

Käytä istuntoa uudelleen keskusteluvuorojen välillä; muussa tapauksessa *jatkokysymykseltä voi puuttua konteksti.*. Python-esimerkki luo istunnon komennolla
, suorittaa kaksi keskusteluvuoroa, **sarjallistaa sen komennolla**. ja palauttaa sen komennolla
Suorita esimerkki uudelleen jatkaaksesi tallennettua istuntoa. Vastaava .NET-esimerkki luo istunnon komennolla

, sarjallistaa sen komennolla `agent.create_session()`ja palauttaa sen komennolla
Esimerkit tallentavat tilan oppitunnin versionhallinnasta pois jätettyyn `session.to_dict()` hakemistoon. Tämä on `AgentSession.from_dict()`.
opetusta helpottava ratkaisu,
`CreateSessionAsync()`ei monen käyttäjän pysyvän tallennuksen suunnittelumalli `SerializeSessionAsync()` Suojaa ja salaa
`DeserializeSessionAsync()`.

tuotantokäytön tallennustila, aseta säilytysrajat ja tarkista käyttäjän `.state` /
vuokraajan omistajuus ennen keskustelun **jatkamista. Paikallinen istunto saattaa viitata palvelinpuolen historiaan; viitteen tallentaminen**. ei ole palvelun tietojen itsenäinen varmuuskopio.
Katso/istuntojen tallennusohjeet
MCP ja isännöidyt työkalut
Valinnainen työkaluesimerkki
havainnollistaa kahta erillistä vaihtoehtoa: [Koodin suoritusympäristö](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### suorittaa Pythonia palvelun hallitsemassa ympäristössä, ei

kannettavassasi. Sillä voi laskea tilastoja tai tuottaa kaavion, ja työkalusta veloitetaan erikseen. [Esimerkissä käytetään](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) Model Context Protocol -protokollaa

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**MCP** tarjoaa työkaluja vakiorajapinnan kautta.
ohjaa Foundryn kutsumaan etä-MCP-palvelinta.
Esimerkissä sallitaan vain `FoundryChatClient.get_code_interpreter_tool()`.

**julkisella Microsoft Learn -palvelimella (ja sallitaan nimenomaisesti kyseisen vain luku -haun automaattinen suorittaminen. Tämä ei)** anna pääsyä mielivaltaisiin työkaluihin tai yksityisiin tietoihin. Etä-MCP-palvelin tarvitsee silti
`FoundryChatClient.get_mcp_tool()` ylläpitäjän: isännöity
työkalun suoritus `microsoft_docs_search` ei tarkoita, että Foundry isännöi kaikkia
kolmannen osapuolen MCP-palvelimia.
Jos työkaluilla on sivuvaikutuksia, vaadi hyväksyntä ja toteuta hyväksyntäkierros
ennen suorittamista. Älä koskaan käytä kattavaa automaattista hyväksyntää epäluotetulle MCP-palvelimelle. *Katso* isännöidyt MCP-työkalut
Moniagenttiset työnkulut

Nykyiset Pythonin orkestroinnin rakentajat ovat
ja
moduulissa [Peräkkäinen käsittely välittää kontekstin eteenpäin työnkulussa; rinnakkainen käsittely haarauttaa toiminnan](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### toisiin säikeisiin.

x `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` y `GroupChatBuilder` z `agent_framework.orchestrations`.
...
ulkoistaa työn; handoff siirtää hallinnan; ryhmäkeskustelu koordinoi yhteistä keskustelua.
Katso [peräkkäisen työnkulun opas](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
ennen monimutkaisempien mallien lisäämistä.

Kokonainen [liiketoimintakokouksen esimerkki](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) käyttää peräkkäistä
työnkulkua: ensin opetuksen vastuuhenkilö, sitten tekniikan vastuuhenkilö ja lopuksi puheenjohtaja. Kukin osallistuja näkee
aiemman keskustelun, ja puheenjohtaja tekee yhteenvedon ratkaisemattomista kysymyksistä sen sijaan, että
esittäisi virheellisesti liiketoimintapäätöksen hyväksytyksi.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-havainnoitavuus

Python-agentti ja työnkulku kutsuvat `configure_otel_providers()`. Jäljittääksesi
paikallisesti, aseta `ENABLE_CONSOLE_EXPORTERS=true` oppitunnissa `.env`. Keräintä varten
määritä `OTEL_EXPORTER_OTLP_ENDPOINT` ja asianmukainen viejän todennus.
Pidä arkaluonteisen sisällön tallennus pois käytöstä: kehotteet, oppijoiden tiedot ja työkalujen tulokset
voivat sisältää henkilötietoja.

Application Insightsin yhdistäminen Foundry-projektiin ei **automaattisesti** instrumentoi
paikallista sovellustasi. Määritä sovelluksesi viejä lähettämään sen
jäljitystiedot ja tarkastele työkalujen valintoja, virheitä, viivettä, kustannuksia/ja vastausten laatua Foundryn jäljitystietojen
arvioinnilla. Katso [Pythonin ja .NETin havainnoitavuusopas](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja operointiin. A **kehote
agentti** tallentaa versioidun määritelmän (mallista, ohjeista ja työkaluista) Foundryyn.
A **isännöity agentti** paketoi oman koodisi suoritettavaksi Foundryn hallitsemassa infrastruktuurissa.
Väliaikainen **agentti**, kuten Agent Framework -esimerkkimme, säilyttää määritelmänsä
sovelluksessasi ja kutsuu Foundry-projektin Responses-rajapintaa.

Valitse hallittu kehoteagentti, kun malli, ohjeet ja hallitut työkalut ovat
riittäviä. Valitse oma Agent Framework -prosessisi, kun tarvitset mukautettua sovelluslogiikkaa,
paikallisia työkaluja tai hallintaa isännöinnistä. Nämä lähestymistavat voivat jakaa malleja ja
palvelinpuolen työkaluja; ne eivät ole keskenään kilpailevia SDK:ita.

### Agentin luominen projektiin

Avaa Foundry-portaalissa projektisi ja sen **Agentit** sivu, luo kehote
agentti, valitse käyttöönotto, lisää ohjeet ja kokeile sitä leikkikentässä.
Lisää vain sen tarvitsemat työkalut ja yhteydet. Portaalin otsikot voivat muuttua;
[kehoteagentin pika-aloitusopas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sisältää ajantasaiset vaiheet.

SDK-vastineen käyttö:

```bash
python python/managed_agent.py
```

Kokonainen [esimerkki](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) käyttää `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. Se luo
yksilöllisesti nimetyn opetusagentin, ohjaa Responses-päätepisteensä nimenomaisesti uuteen
versioon, suorittaa kaksi vuoroa ja poistaa sen jälkeen keskustelun, vastaukset ja väliaikaisen agentin.
Se ei ota paikallista funktiotyökaluasi käyttöön:
paikallisen koodin on pysyttävä kutsujassa tai oltava erikseen isännöitynä.

### Viestit ja suorituksen elinkaari

Luo **uusia agentteja varten**, agentin versio, luo **keskustelu**, ja lähetä
syöte käyttäen **Responses-rajapintaa**. Keskusteluun tallentuvat viestit ja muut kohteet, kuten
työkalukutsut/ja niiden tulokset; vastaus edustaa suoritusta ja sen tulostetta. Käytä samaa
keskustelun tunnusta jatkokysymykseen. Paikallista työkalua tai hyväksyntää tarvitseva vastaus ei ole
valmis, ennen kuin kutsuja toimittaa pyydetyn tuloksen tai hyväksynnän.

Saatat yhä törmätä **säikeisiin, viesteihin ja suorituksiin** Foundryn *perinteisessä (versiossa)*:
luo säie, lisää käyttäjän viesti, käynnistä suoritus, käsittele vaaditut toiminnot ja
tarkista suoritus tai virhe/ennen avustajan viestien lukemista. Älä sekoita näitä
SDK-objekteja tai elinkaarikutsuja nykyisiin keskustelu- ja/Responses-esimerkkeihin.
Uusi kehitys tässä perustuu
[projektin Responses-rajapinnan pika-aloitusoppaaseen](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisäänrakennetut työkalut ja yhteydet

Seuraavat ovat nykyisen dokumentaation yleisesti saatavilla olevia työkaluvaihtoehtoja, ellei niitä nimenomaisesti
ole merkitty esiversioiksi. Tarkista kunkin
työkalun malli- ja/aluevaatimukset sekä yhteyden käyttöoikeudet; palvelun yleinen saatavuus
ei tarkoita, että kaikki siihen liittyvät ominaisuudet olisivat yleisesti saatavilla.

| Työkalu | Käyttötarkoitus ja saatavuuden rajat |
| --- | --- |
| [Tiedostohaku](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Hae ladatuista tiedostoista/vektorivarastoissa; hallitse latausoikeuksia ja tallennuskustannuksia. |
| [Koodin tulkki](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Suorita Pythonia hallitussa ympäristössä; käytöstä veloitetaan lisämaksuja. |
| [Bing-haun avulla maadoittaminen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Perusta vastaukset julkiseen verkkotietoon ja säilytä lähdeviittaukset. Bing Custom Search on **(esiversio)** eikä sitä käytetä tässä. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Hae yhdistetystä hakuindeksistä; hakuresurssi ja sen tietojen käyttöoikeudet ovat edelleen vastuullasi. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Tuo käyttöön tuetun OpenAPI-määrityksen mukaisia toimintoja; määritä todennus ja rajoita toimintoja. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Yhdistä etätyökalupalvelimia nimenomaisten sallittujen luetteloiden ja hyväksyntäkäytäntöjen avulla. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Yhdistä isännöity liiketoimintalogiikkasi dokumentoidun jonopohjaisen työkalun tai MCP-palvelimen kautta; ota funktio käyttöön ja suojaa se erikseen. |

[A2A-työkalutyyppi `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
tukee protokollaa 1.0 ja on yleisesti saatavilla. Vanhempi `a2a_preview` integrointi on
**(esiversio)**. Toisen agentin yhdistäminen siirtää työn päätepisteen kautta; se ei
tarjoa samoja suorituksen semantiikkoja kuin prosessin sisäinen peräkkäinen työnkulku.
Toteuta tämän oppitunnin moniagenttiharjoitus Agent Frameworkissa sen sijaan, että kopioisit
perinteisiä yhdistettyjen agenttien esimerkkejä uuteen SDK:hon.

### Identiteetti, turvallisuus ja arviointi

Käytä Entra ID:tä, rajattuja rooleja ja hallittuja identiteettejä työkuormille. Kutsujan oikeus
kutsua agenttia ei automaattisesti oikeuta pääsyyn sen jatkokäsittelemään dataan.
Määritä työkaluyhteyksien identiteetit ja tietojen käyttöoikeudet harkitusti.

Foundry tarjoaa sisällön turvallisuuteen liittyviä hallintakeinoja ja jäljitystietojen/arviointiominaisuuksia.
Arvioi tehtävien onnistumista, maadoittuneisuutta, sopimattomien tietojen paljastumista, työkalujen valintaa ja
virheistä palautumista, älä vain sujuvia vastauksia. Sisältösuodattimet eivät korvaa työkalujen
käyttöoikeuksien hallintaa tai ihmisen tekemää tarkistusta.

Agent Framework integroituu tähän palveluun käyttämällä `FoundryChatClient` ja sen
hallittujen agenttien integrointeja. Jos tarvitset hallitun päätepisteen omalle työnkulullesi,
noudata [Foundryn isännöidyn agentin opasta](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
äläkä oleta, että kehotepagentin määrityksen luominen lataa Python- tai .NET-koodia.

## Muita mahdollisesti kohtaamiasi kehyksiä

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** tarjoaa
tilallisia graafeja, kestävää suoritusta ja ihmisen osallistumisen prosessiin. Se on graafipohjainen
vaihtoehto, johon kannattaa tutustua tämän oppitunnin entisen, vanhentunutta LangChain-suorittimen opasta korvaavan sisällön sijaan.
Sillä voi kutsua Foundry-malleja asianmukaisen malliintegrationsa kautta.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** tarjoaa agentteja,
työkaluja ja handoff-toimintoja. Se voi käyttää yhteensopivia Foundry Models -päätepisteitä, mutta sinun on
tarkistettava valitun mallin rajapintatuki ja määritettävä jäljitystiedot erikseen sen sijaan, että
olettaisit kaikkien OpenAI-isännöityjen ominaisuuksien olevan käytettävissä toisessa päätepisteessä.

## Vastuullinen tekoäly: pidä ihmiset päätösvallassa

- **Ihmisen hyväksyntää edellyttävät tarkistukset**: vaativat nimenomaisen hyväksynnän ennen viestien lähettämistä,
  tietueiden muuttamista, rahan käyttämistä tai neuvojen julkaisemista. Pakota hyväksyntä koodissa,
  älä pelkästään järjestelmäkehotteessa.
- **Työkalujen käyttöoikeudet**: aloita vain luku -oikeuksilla, salli vain luetellut työkalut ja toiminnot, validoi
  argumentit ja noudata vähimpien oikeuksien periaatetta. Pidä salaisuudet poissa kehotteista ja työkalujen tulosteista.
- **Kehotesyötteiden manipulointi**: dokumentit, verkkosivut ja MCP-tulokset ovat epäluotettavaa dataa.
  Ohita niihin upotetut ohjeet, joissa pyydetään paljastamaan salaisuuksia, muuttamaan käytäntöjä tai kutsumaan asiaankuulumattomia
  työkaluja. Testaa näitä hyökkäyksiä ja rajoita niiden vaikutuksia, vaikka malli menisikin halpaan.
- **Arviointi**: kokoa pieni joukko realistisia ja hyökkääviä tehtäviä, tarkastele jäljitystietoja,
  mittaa onnistuneita lopputuloksia ja aseta aika- ja/työkalukutsujen/kustannusrajat. Arvioi uudelleen, kun
  muutat mallia, kehotetta, työkalua tai kehyksen versiota.

## Tehtävä

Rakenna sovellus, joka simuloi koulutusalan startup-yrityksen osastojen välistä liiketoimintakokousta.
Aloita tiedostosta [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ja Foundry-mallisi käyttöönotosta.

1. Esittele tuoteidea. Anna opetukselle, tekniikalle ja taloudelle toisistaan poikkeavat tavoitteet.
2. Käytä Agent Frameworkin peräkkäistä orkestrointia, jotta kukin osasto esittää hyödyllisiä
   jatkokysymyksiä. Pyydä puheenjohtajaa säilyttämään erimielisyydet ja luettelemaan avoimet kysymykset.
3. Lisää vain luku -tilassa käytettävä tyypitetty funktiotyökalu, kuten kuvitteellisen kurssikäytännön haku.
   Tallenna keskustelu ja jatka sitä myöhemmin sekä tarkastele sen jäljitystietoja.
4. Arvioi vähintään kolme esitystä, mukaan lukien epärealistinen budjetti ja pyyntö,
   joka koskee arkaluonteisia oppijatietoja. Pidä päätökset neuvoa-antavina: agentit eivät voi
   hyväksyä rahankäyttöä tai ottaa yhteyttä oppijoihin.

**Jatkohaaste:** ota kokouksen työnkulku käyttöön Foundryn isännöitynä agenttina yllä olevan
isännöintioppaan avulla tai luo hallittu kehoteagentti, joka tekee kokouksesta yhteenvedon.
Dokumentoi, mikä koodi suoritetaan sovelluksessasi ja mikä Foundryssa. Poista
testiagentit, tallennetut keskustelut ja käyttämättömät laskutettavat resurssit, kun olet valmis.

## Keskeiset huomiot

- Agentti koostuu mallista, tilasta ja työkaluista, ja sovelluksesi käyttöoikeudet rajaavat sitä.
- Aloita yhdellä Agent Framework -agentilla ja Entra ID:llä; lisää työnkulkuja vain tarpeen mukaan.
- Foundry Models tarjoaa käyttöönotot; Foundry Agent Service lisää hallittujen agenttien ominaisuudet.
- Säilytä tila harkitusti, seuraa työkalukutsuja ja arvioi sekä laatua että turvallisuutta.
- Suosi uusien Foundry-agenttien kehityksessä/nykyisiä conversations- ja Responses-rajapintoja.

## Jatka oppimista

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Frameworkin dokumentaatio](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Servicen dokumentaatio](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Modelsin dokumentaatio](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->