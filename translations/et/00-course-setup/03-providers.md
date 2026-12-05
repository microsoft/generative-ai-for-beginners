# LLM-i pakkuja valimine ja seadistamine 🔑

Ülesanded **võivad** olla seadistatud töötama ühe või mitme suurt keeletöötlusmudelit (LLM) kasutava teenusepakkuja kaudu, näiteks OpenAI, Azure või Hugging Face. Need pakuvad _hostitud lõpp-punkti_ (API), millele pääseme programmeeritult ligi õige autentimisinfo (API võti või token) abil. Selles kursuses käsitleme järgmisi pakkujaid:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) mitmete mudelitega, sh põhiosa GPT seeriast.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI mudelitele, keskendudes ettevõttesisesele kasutusvalmidusele.
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsofti ja teiste mudelite jaoks, kasutades Microsoft Entra ID või ressurssi API võtit, nagu lõpp-punkt toetab.
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) avatud lähtekoodiga mudelite ja järeldusserveri jaoks.
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) või [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), kui soovid mudelit täielikult võrguühenduseta oma seadmes käivitada, ilma pilveteenuse tellimuseta.

**Nende harjutuste jaoks on vajalik kasutada oma kontosid.** Ülesanded on valikulised, seega saad huvi järgi seadistada ühe, kõigi või mitte ühegi pakkuja. Mõned juhised registreerimiseks:

| Registreerimine | Hind | API võti | Mänguväljak | Kommentaarid |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Hinnakiri](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projekti-põhine](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ilma koodita, veebi](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Mitmed mudelid saadaval |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Hinnakiri](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Stuudio kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Juurdepääsuks tuleb eelnevalt taotleda](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Hinnakiri](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekti seadistamine](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry mänguväljak](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vajalik Azure tellimus; kontrolli modelleerimise ja tööriistade tasusid, prooviperioodi tingimusi ja kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Hinnakiri](https://huggingface.co/pricing) | [Juurdepääsu tokenid](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat piiratud mudelitega](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Tasuta (jooksutab sinu seadmes) | Pole vajalik | [Kohalik CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Töötab täielikult võrguühenduseta, OpenAI-ga ühilduv lõpp-punkt |
| | | | | |

Järgi allolevaid juhiseid, et _seadistada_ see hoidla kasutamiseks erinevate pakkujatega. Ülesanded, mis nõuavad konkreetset pakkujat, sisaldavad faili nimes ühte järgmistest siltidest:

- `aoai` - nõuab Azure OpenAI lõpp-punkti ja võtit
- `oai` - nõuab OpenAI lõpp-punkti ja võtit
- `hf` - nõuab Hugging Face tokenit
- `githubmodels` - pärandfailinime eesliide; need migratsiooninäited nõuavad Microsoft Foundry mudelite lõpp-punkti ja võtit

Sa võid seadistada ühe, mitte ühegi või kõik pakkujad. Vastavad ülesanded ebaõnnestuvad, kui mandaate pole.

## Loo `.env` fail

Eeldame, et oled eelnevalt lugenud ülaltoodud juhiseid, registreerunud soovitud pakkuja juures ja hankinud vajaliku autentimisinfo (API_VÕTI või token). Azure OpenAI puhul eeldame ka, et sul on kehtiv Azure OpenAI teenuse (lõpp-punkti) juurutus, kus vähemalt üks GPT mudel on vestluste täitmiseks üles seatud.

Järgmine samm on seadistada oma **kohalikud keskkonnamuutujad** järgmiselt:

1. Otsi juurkaustast `.env.copy` fail, mille sisu peaks olema selline:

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

2. Kopeeri see fail `.env` käsuga allpool. See fail on _gitignore'd_, et saladused oleksid kaitstud.

   ```bash
   cp .env.copy .env
   ```

3. Täida väärtused (asenda kohatäited `=` paremal) vastavalt järgnevatele juhistele.

4. (Valikuline) Kui kasutad GitHub Codespacesi, võid salvestada keskkonnamuutujad ka _Codespaces salvestustena_, mis on seotud selle hoidla projektiga. Sel juhul ei pea kohalikku .env faili seadistama. **Siiski märgi, et see võimalus töötab ainult GitHub Codespacesi kasutamisel.** Docker Desktopi puhul pead .env faili ikkagi seadistama.

## Täida `.env` fail

Vaatame üle muutujanimed, et mõista, mida need tähendavad:

| Muutuja  | Kirjeldus  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | See on kasutajale juurdepääsu token, mis on seatud sinu profiilis |
| OPENAI_API_KEY | See on autentimisvõti teenuse kasutamiseks mitte-Azure OpenAI lõpp-punktide puhul |
| AZURE_OPENAI_API_KEY | See on autentimisvõti selle teenuse kasutamiseks |
| AZURE_OPENAI_ENDPOINT | See on Azure OpenAI ressursi juurutatud lõpp-punkt |
| AZURE_OPENAI_DEPLOYMENT | See on _teksti genereerimise_ mudeli juurutuslõpp-punkt |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | See on _teksti sisendvektorite_ mudeli juurutuslõpp-punkt |
| AZURE_INFERENCE_ENDPOINT | See on Microsoft Foundry ressurssi põhijuurdepääsu lõpp-punkt (nt `https://<resource-name>.services.ai.azure.com`), mida kasutatakse Microsoft Foundry mudelite jaoks. Näidised lisavad sellele `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | See on API võti Microsoft Foundry projekti jaoks |
| | |

Märkus: Viimased kaks Azure OpenAI muutujat viitavad vaikimisi mudelile vestluste (teksti genereerimine) ja vektoriotsingute (sisendvektorid) jaoks vastavalt. Need seadistused määratakse vastavates ülesannetes.

## Azure OpenAI seadistamine: portaalist

> **Märkus:** Azure OpenAI teenus on nüüd osa [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)st. Ressursid ja juurutused on endiselt nähtavad Azure portaali kaudu, kuid igapäevane mudelite haldamine (juurutused, mänguväljak, jälgimine) toimub nüüd Foundry portaalis, mitte vanas iseseisvas "Azure OpenAI Studio"s.

Azure OpenAI lõpp-punkti ja võtit leiad [Azure portaalist](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), alustame sealt.

1. Mine [Azure portaalile](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klõpsa külgribal (vasakul menüüs) **Võtmed ja lõpp-punkt** valikul.
1. Klõpsa **Kuva võtmed** - peaksid nägema: VÕTI 1, VÕTI 2 ja lõpp-punkt.
1. Kasuta AZURE_OPENAI_API_KEY jaoks VÕTI 1 väärtust.
1. Kasuta AZURE_OPENAI_ENDPOINT jaoks lõpp-punkti väärtust.

Järgmiseks vajame konkreetsete mudelite lõpp-punkte, mida oleme juurutanud.

1. Klõpsa Azure OpenAI ressursil külgribal (vasakul menüüs) **Mudelite juurutused** valikul.
1. Sihtlehel klõpsa **Mine Microsoft Foundry portaalile** (või **Halda juurutusi**, sõltuvalt ressursitüübist).

Sind viib see Microsoft Foundry portaalile, kus leiame järgmised väärtused allpool kirjeldatult.

## Azure OpenAI seadistamine: Microsoft Foundry portaalist

1. Ava [Microsoft Foundry portaal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **oma ressursist** nagu eelpool kirjeldatud.
1. Klõpsa vasakul menüüs **Juurutuste** sakile, et vaadata praeguseid juurutatud mudeleid.
1. Kui soovitud mudelit pole juurutatud, kasuta **Juuruta mudel**, et juurutada see [mudeli kataloogist](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Vajalik on _teksti genereerimise_ mudel - soovitame: **gpt-5-mini**
1. Vajalik on _teksti sisendvektorite_ mudel - soovitame **text-embedding-3-small**

Nüüd uuenda keskkonnamuutujaid vastavalt kasutatava _juurutuse nimele_. Tavaliselt on see sama mis mudeli nimi, kui sa seda otseselt ei muutnud. Näiteks võiks sul olla:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ära unusta .env faili salvestada!** Võid nüüd faili sulgeda ja jätkata juhistest sülearvuti käivitamiseks.

## OpenAI seadistamine: profiilist

Oma OpenAI API võti leiad oma [OpenAI kontolt](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kui sul kontot veel pole, saad selle registreerida ja luua API võtme. Kui võtme saad, täida see `OPENAI_API_KEY` muutujasse `.env` failis.

## Hugging Face seadistamine: profiilist

Oma Hugging Face tokeni leiad kontoprofiili alt [Juurdepääsu tokenid](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ära avalda neid avalikult ega jaga neid teistega. Loo selle projekti tarbeks uus token ja kopeeri see `.env` faili muutujasse `HUGGING_FACE_API_KEY`. _Märkus:_ Tehniliselt ei ole see API võti, kuid seda kasutatakse autentimiseks ja seetõttu kasutame sama nimetust järjepidevuse huvides.

## Microsoft Foundry mudelite seadistamine: portaalist

> **Märkus:** Microsoft Foundry mudelid pakuvad mitme pakkuja mudelikataloogi. Kasutamine ei pruugi olla tasuta: kontrolli tellimustasu, mudelite hinnakirja ja kvotasid. Kursuse olemasolevad näited kasutavad tavaliselt OpenAI standardset SDK-d ressursi `/openai/v1/` lõpp-punkti kaudu.

1. Mine [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ja loo (või ava) Foundry projekt.
1. Sirvi [mudeli kataloogi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ning juuruta mudel, näiteks `gpt-5-mini`.
1. Projekti **Ülevaade** lehel kopeeri **lõpp-punkt** ja **API võti**.
1. Kasuta võti väärtust `AZURE_INFERENCE_CREDENTIAL`-s ja ressursi baasaadressi `AZURE_INFERENCE_ENDPOINT`-s oma `.env` failis - ainult `https://<resource-name>.services.ai.azure.com`, ilma `/models` või `/api/projects/...` lõpuliideteta. Näited lisavad lõppu `/openai/v1/` ning kasutavad `openai` SDK-d, nii et sama lõpp-punkt töötab nii OpenAI mudelite (näiteks `gpt-5-mini`) kui ka teiste kataloogimudelitega (näiteks `Llama-3.3-70B-Instruct`).

### Õppetund 17: võtmeta agendi seadistamine

[Õppetund 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab **projekti
lõpp-punkti**, mitte ülaltoodud ressursi baasaadressi. Vajab Python 3.11+ (või .NET 8
SDK-d), mudelijuurutust ja Entra identiteeti koos **Foundry kasutaja** rolliga
(varem tuntud kui **Azure AI kasutaja**) aadressil
asjakohases ulatuses. Ressursi/paigutuse loomine nõuab täiendavaid õigusi.
Järgige [Foundry ressursi kiiret algust](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Käivitage `az login`, valige oma tellimus ja kopeerige seejärel õppetunni 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) sellesse õppetunni kataloogi `.env`:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installige õppetunni kinnitatud nõuded selle asemel, et lisada Agent Framework
kogu kursuse keskkonda. Näited kasutavad Pythonis `AzureCliCredential` ja
.NET-is `DefaultAzureCredential`. Paigaldatud rakenduste jaoks seadistage hallatav
identiteet selgesõnaliselt. Mudeli API-võtit ega GitHubi mandaati pole vaja.

## Võrguühenduseta / Kohalikud pakkujad

Kui te ei soovi üldse pilvetellimust kasutada, saate ühildubvaid avatud mudeleid käivitada otse oma seadmes:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsofti seadmesisene täitmisaeg. See valib automaatselt parima täitmispakkuja (NPU, GPU või CPU) ja pakub OpenAI-ühilduvat otsapunkti, nii et saate selle kursuse näidiskoodi suurema osa minimaalse vaevaga taaskasutada. Vaadake alustamiseks [Foundry Local dokumentatsiooni](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) või installige `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - populaarne alternatiiv avatud mudelite nagu Llama, Phi, Mistral ja Gemma kohalikuks käitamiseks.

Vaadake praktiliste näidete jaoks [Õppetund 19: Ehitus SLMidega](../19-slm/README.md?WT.mc_id=academic-105485-koreyst), kasutades mõlemat võimalust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->