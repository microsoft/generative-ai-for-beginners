# LLM-palveluntarjoajan valitseminen ja määrittäminen 🔑

Tehtävät **voidaan** määrittää käytettäviksi myös yhden tai useamman suuren kielimallin (LLM) käyttöönottojen kanssa tuetun palveluntarjoajan, kuten OpenAI:n, Azuren tai Hugging Facen, kautta. Ne tarjoavat _ylläpidetyn päätepisteen_ (API) johon voimme muodostaa ohjelmallisesti yhteyden oikeilla tunnistetiedoilla (API-avaimella tai tunnuksella). Tällä kurssilla käsittelemme seuraavia palveluntarjoajia:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) useilla eri malleilla, mukaan lukien GPT:n keskeinen mallisarja.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI-malleille, joissa painotetaan yrityskäyttöön soveltuvuutta
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI:n, Metan, Mistralin, Coheren, Microsoftin ja muiden malleille; tunnistautuminen tapahtuu Microsoft Entra ID:llä tai resurssin API-avaimella päätepisteen tuen mukaan
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) avoimen lähdekoodin malleille ja päättelypalvelimille
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) tai [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jos haluat mieluummin suorittaa malleja täysin paikallisesti omalla laitteellasi ilman pilvipalvelutilausta

**Näitä harjoituksia varten tarvitset omat tilisi**. Tehtävät ovat valinnaisia, joten voit valita kiinnostuksesi mukaan yhden, kaikki tai ei yhtäkään palveluntarjoajaa. Rekisteröitymisohjeita:

| Rekisteröityminen | Hinta | API-avain | Leikkikenttä | Huomautukset |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Hinnoittelu](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektikohtainen](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kooditon, verkkopohjainen](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Useita malleja saatavilla |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Hinnoittelu](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK:n pika-aloitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studion pika-aloitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Käyttöoikeutta on haettava etukäteen](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Hinnoittelu](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektin määritys](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundryn leikkikenttä](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-tilaus vaaditaan; tarkista mallin/työkalumaksut, kokeiluun oikeuttavat ehdot ja kiintiöt |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Hinnoittelu](https://huggingface.co/pricing) | [Käyttöoikeustunnukset](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatissa on rajallinen valikoima malleja](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Maksuton (suoritetaan omalla laitteellasi) | Ei vaadita | [Paikallinen CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Täysin paikallinen, OpenAI-yhteensopiva päätepiste |
| | | | | |

Noudata alla olevia ohjeita _määrittääksesi_ tämän repositorion käytettäväksi eri palveluntarjoajien kanssa. Tiettyä palveluntarjoajaa edellyttävien tehtävien tiedostonimessä on jokin seuraavista tunnisteista:

- `aoai` - edellyttää Azure OpenAI -päätepistettä ja avainta
- `oai` - edellyttää OpenAI-päätepistettä ja avainta
- `hf` - edellyttää Hugging Face -tunnusta
- `githubmodels` - vanha tiedostonimen etuliite; nämä siirretyt esimerkit edellyttävät Microsoft Foundry Models -päätepistettä ja avainta

Voit määrittää yhden, ei yhtäkään tai kaikki palveluntarjoajat. Niihin liittyvät tehtävät antavat virheilmoituksen, jos tunnistetietoja puuttuu.

## Luo `.env` tiedosto

Oletamme, että olet jo lukenut yllä olevat ohjeet, rekisteröitynyt asianomaisen palveluntarjoajan käyttäjäksi ja hankkinut tarvittavat todennustunnistetiedot (API_KEY tai tunnuksen). Azure OpenAI -palvelun tapauksessa oletamme lisäksi, että sinulla on käytössäsi kelvollinen Azure OpenAI Service -käyttöönotto (päätepiste) ja vähintään yksi GPT-malli, joka on otettu käyttöön keskustelun täydentämistä varten.

Seuraavaksi määritetään **paikalliset ympäristömuuttujat** seuraavasti:

1. Etsi juurikansiosta `.env.copy` tiedosto, jonka sisällön pitäisi näyttää tältä:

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

2. Kopioi tiedosto nimelle `.env` alla olevalla komennolla. Tämä tiedosto on _lisätty gitignoreen_, salaisuuksien suojaamiseksi.

   ```bash
   cp .env.copy .env
   ```

3. Täytä arvot (korvaamalla oikeanpuoleiset paikkamerkit `=`) seuraavassa osiossa kuvatulla tavalla.

4. (Vaihtoehto) Jos käytät GitHub Codespacesia, voit tallentaa ympäristömuuttujat _Codespaces-salaisuuksiksi_ tähän repositorioon liitettyinä. Tällöin sinun ei tarvitse määrittää paikallista .env-tiedostoa. **Huomaa kuitenkin, että tämä vaihtoehto toimii vain GitHub Codespacesia käytettäessä.** Jos käytät sen sijaan Docker Desktopia, sinun on silti määritettävä .env-tiedosto.

## Täytä `.env` tiedosto

Katsotaan nopeasti muuttujien nimiä, jotta ymmärrämme, mitä ne tarkoittavat:

| Muuttuja  | Kuvaus  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Tämä on käyttäjän käyttöoikeustunnus, jonka määritit profiilissasi |
| OPENAI_API_KEY | Tämä on valtuutusavain palvelun käyttämiseen muissa kuin Azure OpenAI -päätepisteissä |
| AZURE_OPENAI_API_KEY | Tämä on kyseisen palvelun käyttämiseen tarvittava valtuutusavain |
| AZURE_OPENAI_ENDPOINT | Tämä on Azure OpenAI -resurssin käyttöönotetun päätepisteen osoite |
| AZURE_OPENAI_DEPLOYMENT | Tämä on _tekstin generoinnin_ mallin käyttöönoton päätepiste |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Tämä on _tekstivektorien_ mallin käyttöönoton päätepiste |
| AZURE_INFERENCE_ENDPOINT | Tämä on Microsoft Foundry -resurssisi peruspäätepiste (esim. `https://<resource-name>.services.ai.azure.com`), jota käytetään Microsoft Foundry Models -malleissa. Esimerkit liittävät siihen `/openai/v1/` sen |
| AZURE_INFERENCE_CREDENTIAL | Tämä on Microsoft Foundry -projektisi API-avain |
| | |

Huomautus: Kaksi viimeistä Azure OpenAI -muuttujaa määrittävät keskustelun täydentämiseen käytettävän oletusmallin (tekstin generointiin) ja vektorihaun (upotuksiin) tässä järjestyksessä. Niiden määritysohjeet annetaan asiaankuuluvissa tehtävissä.

## Azure OpenAI -palvelun määrittäminen: portaalista

> **Huomautus:** Azure OpenAI Service on nyt osa [Microsoft Foundrya](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resurssit ja käyttöönotot näkyvät edelleen Azure-portaalissa, mutta mallien päivittäinen hallinta (käyttöönotot, leikkikenttä ja valvonta) tapahtuu nyt Foundry-portaalissa vanhan erillisen ”Azure OpenAI Studion” sijaan.

Azure OpenAI -päätepisteen ja avaimen arvot löytyvät [Azure-portaalista](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) joten aloitetaan sieltä.

1. Siirry [Azure-portaaliin](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Valitse **Avaimet ja päätepiste** sivupalkista (vasemmanpuoleisesta valikosta).
1. Valitse **Näytä avaimet** — näkyvissä pitäisi olla seuraavat: KEY 1, KEY 2 ja Endpoint.
1. Käytä KEY 1 -arvoa muuttujalle AZURE_OPENAI_API_KEY
1. Käytä Endpoint-arvoa muuttujalle AZURE_OPENAI_ENDPOINT

Seuraavaksi tarvitsemme käyttöönottamiemme mallien päätepisteet.

1. Valitse **Mallien käyttöönotot** sivupalkista (vasemmanpuoleisesta valikosta) Azure OpenAI -resurssia varten.
1. Valitse kohdesivulla **Siirry Microsoft Foundry -portaaliin** (tai **Hallitse käyttöönottoja**, resurssityypin mukaan)

Tämä vie sinut Microsoft Foundry -portaaliin, josta löydät muut arvot alla kuvatulla tavalla.

## Azure OpenAI -palvelun määrittäminen: Microsoft Foundry -portaalista

1. Siirry [Microsoft Foundry -portaaliin](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **resurssistasi** yllä kuvatulla tavalla.
1. Valitse **Käyttöönotot** välilehti (vasemmasta sivupalkista) nähdäksesi tällä hetkellä käyttöönotetut mallit.
1. Jos haluamaasi mallia ei ole otettu käyttöön, valitse **Ota malli käyttöön** ottaaksesi sen käyttöön [mallivalikoimasta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Tarvitset _tekstin generointiin tarkoitetun_ mallin — suosittelemme seuraavaa: **gpt-5-mini**
1. Tarvitset _tekstin upotuksiin tarkoitetun_ mallin — suosittelemme seuraavaa: **text-embedding-3-small**

Päivitä nyt ympäristömuuttujat vastaamaan _käyttöönoton nimeä_ jota käytit. Se on yleensä sama kuin mallin nimi, ellet muuttanut sitä erikseen. Esimerkiksi arvosi voisi olla:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Muista tallentaa .env-tiedosto, kun olet valmis**. Voit nyt sulkea tiedoston ja palata muistikirjan suorittamisohjeisiin.

## OpenAI:n määrittäminen: profiilista

OpenAI API -avaimesi löytyy [OpenAI-tililtäsi](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jos sinulla ei ole tiliä, voit rekisteröityä ja luoda API-avaimen. Kun olet saanut avaimen, voit lisätä sen `OPENAI_API_KEY` muuttujan arvoksi `.env` tiedostoon.

## Hugging Facen määrittäminen: profiilista

Hugging Face -tunnuksesi löytyy profiilisi kohdasta [Käyttöoikeustunnukset](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Älä julkaise tai jaa tunnuksia. Luo sen sijaan uusi tunnus tätä projektia varten ja kopioi se `.env` tiedostoon muuttujan `HUGGING_FACE_API_KEY` arvoksi. _Huomautus:_ Teknisesti kyseessä ei ole API-avain, vaan todennuksessa käytettävä tunnus; yhdenmukaisuuden vuoksi käytämme kuitenkin samaa nimeämiskäytäntöä.

## Microsoft Foundry Models -mallien määrittäminen: portaalista

> **Huomautus:** Microsoft Foundry Models tarjoaa usean palveluntarjoajan mallivalikoiman. Käyttö ei välttämättä ole maksutonta: tarkista tilauksen laskutus, mallien hinnat ja kiintiöt. Kurssin nykyisissä esimerkeissä käytetään tavallista OpenAI SDK:ta resurssin `/openai/v1/` päätepisteen kautta.

1. Siirry [Microsoft Foundryyn](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ja luo (tai avaa) Foundry-projekti.
1. Selaa [mallivalikoimaa](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ja ota käyttöön jokin malli, esimerkiksi `gpt-5-mini`.
1. Projektin **Yleiskatsaus** sivulta kopioi **päätepiste** ja **API-avain**.
1. Käytä avaimen arvoa muuttujalle `AZURE_INFERENCE_CREDENTIAL` ja resurssin perus-URL-osoitetta muuttujalle `AZURE_INFERENCE_ENDPOINT` omassa `.env` tiedostossasi — lisää vain `https://<resource-name>.services.ai.azure.com`, ilman mitään `/models` tai `/api/projects/...` päätettä. Esimerkit liittävät siihen `/openai/v1/` ja käyttävät `openai` SDK:ta, joten sama päätepiste toimii OpenAI-malleissa (esim. `gpt-5-mini`) ja muissa mallivalikoiman malleissa (esim. `Llama-3.3-70B-Instruct`).

### Oppitunti 17: avaimeton agentin määritys

[Oppitunti 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) käyttää **projektin
päätepistettä**, yllä kuvatun resurssin perus-URL-osoitteen sijaan. Se edellyttää Python 3.12:ta tai uudempaa (tai .NET 8:n
SDK:ta), mallin käyttöönottoa ja Entra-identiteettiä, jolla on **Foundry User** -rooli
(aiemmin nimeltään **Azure AI User**) sopivassa
laajuudessa. Resurssin/käyttöönoton luominen edellyttää lisäoikeuksia.
Noudata [Foundry-resurssin pika-aloitusohjetta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Suorita `az login`, valitse tilauksesi ja kopioi sitten oppitunnin 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) arvo `.env` kyseisen oppitunnin hakemistoon:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Asenna oppitunnin lukitut riippuvuudet sen sijaan, että lisäisit Agent Frameworkin
koko kurssin yhteiseen ympäristöön. Esimerkeissä käytetään Pythonissa `AzureCliCredential` ja .NETissä
`DefaultAzureCredential` . Määritä käyttöönotetuissa sovelluksissa hallittu
identiteetti erikseen. Mallin API-avainta tai GitHub-tunnistetietoja ei tarvita.

## Paikallinen käyttö / Paikalliset palveluntarjoajat

Jos et halua käyttää lainkaan pilvipalvelutilausta, voit suorittaa yhteensopivia avoimia malleja suoraan omalla laitteellasi:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoftin paikallinen suoritusympäristö. Se valitsee automaattisesti parhaan suoritusympäristön (NPU:n, GPU:n tai CPU:n) ja tarjoaa OpenAI-yhteensopivan päätepisteen, joten voit käyttää useimpia tämän kurssin esimerkkikoodeja vain vähäisin muutoksin. Aloita tutustumalla [Foundry Localin dokumentaatioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) tai asentamalla se komennolla `winget install Microsoft.FoundryLocal` (Windowsissa) / `brew install microsoft/foundrylocal/foundrylocal` (macOS:ssä).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — suosittu vaihtoehto avointen, kuten Llama-, Phi-, Mistral- ja Gemma-mallien paikalliseen suorittamiseen.

Katso [Oppitunti 19: Pienten kielimallien (SLM) käyttö](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) käytännön esimerkkejä molempien vaihtoehtojen käytöstä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->