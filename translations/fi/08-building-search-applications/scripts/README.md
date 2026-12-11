# Transkriptiotietojen valmistelu

Transkriptiotietojen valmisteluun tarkoitetut komentosarjat lataavat YouTube-videoiden transkriptiot ja valmistelevat ne käytettäviksi Semantic Search with OpenAI Embeddings and Functions -esimerkin kanssa.

Transkriptiotietojen valmisteluun tarkoitetut komentosarjat on testattu uusimmissa julkaisuissa: Windows 11:ssä, macOS Venturassa ja Ubuntu 22.04:ssä (ja sitä uudemmissa versioissa).

## Tarvittavien Azure OpenAI Service -resurssien luominen

> [!IMPORTANT]
> Suosittelemme päivittämään Azure CLI:n uusimpaan versioon yhteensopivuuden varmistamiseksi OpenAI:n kanssa
> Katso [dokumentaatio](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Luo resurssiryhmä

> [!NOTE]
> Näissä ohjeissa käytämme resurssiryhmää nimeltä "semantic-video-search" alueella East US.
> Voit vaihtaa resurssiryhmän nimeä, mutta jos muutat resurssien sijaintia, 
> tarkista [mallien saatavuustaulukko](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Luo Azure OpenAI Service -resurssi.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hae tämän sovelluksen käyttöön tarvittava päätepiste ja avaimet

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Ota käyttöön seuraavat mallit:
   - `text-embedding-3-small` versio `1`, nimeltä `text-embedding-3-small`
   - `gpt-5-mini` nimeltä `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Vaaditut ohjelmistot

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) tai uudempi

## Ympäristömuuttujat

YouTube-transkriptiotietojen valmisteluun tarkoitettujen komentosarjojen suorittaminen edellyttää seuraavia ympäristömuuttujia.

### Windowsissa

Suosittelemme lisäämään muuttujat `user` ympäristömuuttujiin.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` käyttäjälle [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linuxissa ja macOS:ssä

Suosittelemme lisäämään seuraavat export-komennot `~/.bashrc` tai `~/.zshrc` tiedostoon.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Asenna tarvittavat Python-kirjastot

Tietojen valmisteluun tarkoitetut komentosarjat sisältyvät tähän tietovarastoon, joten sinun ei tarvitse kloonata erillistä esimerkkitietovarastoa. Siirry tietovaraston juuresta scripts-kansioon ja luo virtuaaliympäristö.

Windowsissa:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä ja Linuxissa:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Suorita YouTube-transkriptiotietojen valmisteluun tarkoitetut komentosarjat

Suorita käyttöjärjestelmääsi vastaava komento kansiosta `08-building-search-applications/scripts` . Komentosarjat kutsuvat YouTube Data API:a ja Azure OpenAIta, mistä voi aiheutua kustannuksia.

### Windowsissa

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS:ssä ja Linuxissa

```bash
./prepare_transcripts_ai_show.sh
```

Kolmen minuutin hakuindeksi tallennetaan kohteeseen `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->