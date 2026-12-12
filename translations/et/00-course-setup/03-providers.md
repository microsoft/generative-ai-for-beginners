# LLM-i pakkuja valimine ja konfigureerimine 🔑

Ülesandeid **saab** seadistada töötama ka ühe või mitme suure keelemudeli (LLM) juurutusega toetatud teenusepakkuja, näiteks OpenAI, Azure või Hugging Face kaudu. Need pakuvad _majutatud lõpp-punkti_ (API) millele saame õigete mandaatidega programmiliselt juurde pääseda (API-võtme või loa). Selles kursuses käsitleme järgmisi pakkujaid:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) mitmesuguste mudelitega, sealhulgas GPT põhisarjaga.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI mudelite jaoks, keskendudes ettevõtete vajadustele
 - [Microsoft Foundry mudelid](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistrali, Cohere'i, Microsofti ja teiste mudelite jaoks; autentimiseks kasutatakse Microsoft Entra ID-d või ressursi API-võtit, kui lõpp-punkt seda toetab
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) avatud lähtekoodiga mudelite ja järeldusserveri jaoks
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) või [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) kui eelistad käitada mudeleid täiesti võrguühenduseta oma seadmes, ilma pilvetellimuseta

**Nende harjutuste jaoks pead kasutama oma kontosid**. Ülesanded on valikulised, nii et saad oma huvide põhjal seadistada ühe, kõik või mitte ühegi pakkuja. Mõned registreerumisjuhised:

| Registreerumine | Hind | API-võti | Tööruum | Märkused |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Hinnakiri](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektipõhine](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Koodivaba veebiliides](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Saadaval mitu mudelit |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Hinnakiri](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Juurdepääsu saamiseks tuleb eelnevalt taotlus esitada](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Hinnakiri](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekti seadistamine](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry tööruum](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vajalik Azure'i tellimus; vaata mudeli/tööriistatasusid, prooviperioodi tingimusi ja kvoote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Hinnakiri](https://huggingface.co/pricing) | [Juurdepääsutõendid](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatis on piiratud valik mudeleid](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Tasuta (töötab sinu seadmes) | Pole vajalik | [Kohalik CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Täiesti võrguühenduseta, OpenAI-ga ühilduv lõpp-punkt |
| | | | | |

Järgi allolevaid juhiseid, et _seadistada_ see hoidla eri pakkujatega kasutamiseks. Konkreetset pakkujat nõudvad ülesanded sisaldavad failinimes üht järgmistest märgenditest:

- `aoai` - nõuab Azure OpenAI lõpp-punkti ja võtit
- `oai` - nõuab OpenAI lõpp-punkti ja võtit
- `hf` - nõuab Hugging Face'i luba
- `githubmodels` - pärandfailinime eesliide; need migreeritud näited nõuavad Microsoft Foundry mudelite lõpp-punkti ja võtit

Saad seadistada ühe, mitu või kõik pakkujad. Seotud ülesanded annavad lihtsalt vea, kui mandaadid puuduvad.

## Loo `.env` fail

Eeldame, et oled ülaltoodud juhised juba läbi lugenud, vastava pakkuja juures registreerunud ja vajalikud autentimismandaadid hankinud (API_KEY või loa). Azure OpenAI puhul eeldame ka, et sul on Azure OpenAI teenuses kehtiv juurutus (lõpp-punkt) vähemalt ühe vestluse lõpetamiseks juurutatud GPT-mudeliga.

Järgmise sammuna tuleb konfigureerida oma **kohalikud keskkonnamuutujad** järgmiselt:

1. Otsi juurkaustast `.env.copy` faili, mille sisu peaks välja nägema umbes selline:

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

2. Kopeeri see fail asukohta `.env` kasutades allolevat käsku. See fail on _gitignore'is_, saladuste kaitsmiseks.

   ```bash
   cp .env.copy .env
   ```

3. Täida väärtused (asenda parempoolsed kohatäited failis `=`) nagu järgmises jaotises kirjeldatud.

4. (Valik) Kui kasutad GitHub Codespacesi, saad keskkonnamuutujad salvestada _Codespacesi saladustena_ selle hoidlaga seotult. Sel juhul pole sul vaja kohalikku .env-faili seadistada. **Pane siiski tähele, et see valik töötab ainult GitHub Codespacesi kasutamisel.** Kui kasutad selle asemel Docker Desktopi, pead .env-faili ikkagi seadistama.

## Täida `.env` fail

Vaatame korraks muutujate nimesid, et mõista, mida need tähistavad:

| Muutuja  | Kirjeldus  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | See on sinu profiilis seadistatud kasutaja juurdepääsutõend |
| OPENAI_API_KEY | See on autoriseerimisvõti teenuse kasutamiseks muude kui Azure OpenAI lõpp-punktidega |
| AZURE_OPENAI_API_KEY | See on selle teenuse kasutamise autoriseerimisvõti |
| AZURE_OPENAI_ENDPOINT | See on Azure OpenAI ressursi juurutatud lõpp-punkt |
| AZURE_OPENAI_DEPLOYMENT | See on _teksti genereerimise_ mudeli juurutuse lõpp-punkt |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | See on _teksti vektoriseerimise_ mudeli juurutuse lõpp-punkt |
| AZURE_INFERENCE_ENDPOINT | See on sinu Microsoft Foundry ressursi põhilõpp-punkt (nt `https://<resource-name>.services.ai.azure.com`), mida kasutatakse Microsoft Foundry mudelite jaoks. Näited lisavad sellele `/openai/v1/` selle järele |
| AZURE_INFERENCE_CREDENTIAL | See on sinu Microsoft Foundry projekti API-võti |
| | |

Märkus. Kaks viimast Azure OpenAI muutujat tähistavad vestluse lõpetamiseks kasutatava vaikemudeli (teksti genereerimise) ja vektorotsingu (vektoriseerimise) sätteid. Nende määramise juhised leiad asjakohastest ülesannetest.

## Azure OpenAI konfigureerimine: portaalist

> **Märkus:** Azure OpenAI Service kuulub nüüd teenuse [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)koosseisu. Ressursid ja juurutused on endiselt nähtavad Azure'i portaalis, kuid igapäevane mudelite haldamine ((juurutused, tööruum, jälgimine)) toimub nüüd vana eraldiseisva „Azure OpenAI Studio” asemel Foundry portaalis.

Azure OpenAI lõpp-punkti ja võtme väärtused leiad [Azure'i portaalist](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) alustame sealt.

1. Ava [Azure'i portaal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klõpsa külgriba valikul **Võtmed ja lõpp-punkt** vasakul menüüribal (vasakpoolses menüüs).
1. Klõpsa **Kuva võtmed** — peaksid nägema järgmisi väärtusi: KEY 1, KEY 2 ja Endpoint.
1. Kasuta väärtust KEY 1 muutuja jaoks AZURE_OPENAI_API_KEY
1. Kasuta väärtust Endpoint muutuja jaoks AZURE_OPENAI_ENDPOINT

Järgmisena vajame konkreetsete juurutatud mudelite lõpp-punkte.

1. Klõpsa valikul **Mudeli juurutused** külgribal (vasakpoolses menüüs) Azure OpenAI ressursi jaoks.
1. Avanenud lehel klõpsa valikul **Mine Microsoft Foundry portaali** (või **Halda juurutusi**, olenevalt sinu ressursi tüübist)

See viib sind Microsoft Foundry portaali, kust leiame allpool kirjeldatud ülejäänud väärtused.

## Azure OpenAI konfigureerimine: Microsoft Foundry portaalist

1. Liigu [Microsoft Foundry portaali](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **oma ressursist** nagu eespool kirjeldatud.
1. Klõpsa vahekaardil **Juurutused** külgribal (vasakul) et vaadata praegu juurutatud mudeleid.
1. Kui soovitud mudel pole juurutatud, kasuta valikut **Juuruta mudel** et juurutada see [mudelikataloogist](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Vajad _teksti genereerimise_ mudelit — soovitame: **gpt-5-mini**
1. Vajad _teksti vektoriseerimise_ mudelit — soovitame **text-embedding-3-small**

Nüüd uuenda keskkonnamuutujaid, et need vastaksid kasutatavale _juurutuse nimele_ . Tavaliselt on see sama mis mudeli nimi, välja arvatud juhul, kui muutsid seda selgesõnaliselt. Näiteks võib sul olla:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ära unusta pärast lõpetamist .env-faili salvestada**. Nüüd saad failist väljuda ja naasta märkmiku käivitamise juhiste juurde.

## OpenAI konfigureerimine: profiilist

Oma OpenAI API-võtme leiad oma [OpenAI kontolt](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kui sul kontot pole, saad registreeruda ja luua API-võtme. Kui võti on olemas, saad selle sisestada muutujasse `OPENAI_API_KEY` failis `.env` .

## Hugging Face'i konfigureerimine: profiilist

Oma Hugging Face'i loa leiad profiili jaotisest [Juurdepääsutõendid](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ära avalda neid ega jaga neid teistega. Loo selle projekti jaoks uus luba ja kopeeri see `.env` failis muutuja alla `HUGGING_FACE_API_KEY` . _Märkus:_ Tehniliselt pole see API-võti, kuid seda kasutatakse autentimiseks, seega hoiame nimetuse järjepidevuse huvides sama.

## Microsoft Foundry mudelite konfigureerimine: portaalist

> **Märkus:** Microsoft Foundry mudelid pakuvad mitme pakkuja mudeleid koondavat kataloogi. Kasutamine ei pruugi olla tasuta: kontrolli tellimuse arveldust, mudelite hindu ja kvoote. Kursuse olemasolevad näited kasutavad ressursi `/openai/v1/` lõpp-punkti kaudu tavalist OpenAI SDK-d.

1. Ava [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ja loo (või ava) Foundry projekt.
1. Sirvi [mudelikataloogi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ja juuruta mudel, näiteks `gpt-5-mini`.
1. Klõpsa projekti lehel **Ülevaade** ning kopeeri **lõpp-punkt** ja **API-võti**.
1. Kasuta võtme väärtust muutuja jaoks `AZURE_INFERENCE_CREDENTIAL` ja ressursi põhi-URL-i muutuja jaoks `AZURE_INFERENCE_ENDPOINT` oma `.env` failis — ainult `https://<resource-name>.services.ai.azure.com`, ilma ühegi `/models` või `/api/projects/...` järelliiteta. Näited lisavad sellele `/openai/v1/` selle järele ja kasutavad `openai` SDK-d, nii et sama lõpp-punkt töötab nii OpenAI mudelitega (nt `gpt-5-mini`) kui ka teiste kataloogis olevate mudelitega (nt `Llama-3.3-70B-Instruct`).

### Õppetund 17: võtmeta agendi seadistus

[Õppetund 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab **projekti
lõpp-punkti**, mitte eespool nimetatud ressursi põhi-URL-i. See nõuab Python 3.12+ (või .NET 8
SDK-d), mudeli juurutust ja Entra identiteeti, millel on roll **Foundry User** roll
(varasema nimetusega **Azure AI User**) sobivas
ulatuses. Ressursi/ja juurutuse loomine nõuab lisalube.
Järgi [Foundry ressursi kiirkäivituse juhendit](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Käivita `az login`, vali tellimus ja kopeeri seejärel Õppetunni 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) muutujasse `.env` selle õppetunni kataloogis:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Paigalda õppetunni jaoks fikseeritud versioonidega sõltuvused, selle asemel et lisada Agent Framework
kogu kursuse keskkonda. Näited kasutavad Pythonis `AzureCliCredential` ja .NET-is
`DefaultAzureCredential` . Juurutatud rakenduste jaoks konfigureeri hallatav
identiteet selgesõnaliselt. Mudeli API-võtit ega GitHubi mandaati pole vaja.

## Võrguühenduseta / kohalikud pakkujad

Kui sa ei soovi üldse pilvetellimust kasutada, saad ühilduvaid avatud mudeleid käitada otse oma seadmes:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – Microsofti seadmesisene käituskeskkond. See valib automaatselt parima käitusplatvormi (NPU, GPU või CPU) ning pakub OpenAI-ga ühilduvat lõpp-punkti, nii et saad enamikku selle kursuse näidiskoodist väikeste muudatustega taaskasutada. Alustamiseks vaata [Foundry Locali dokumentatsiooni](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) või installi see süsteemis `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – populaarne alternatiiv avatud mudelite, näiteks Llama, Phi, Mistrali ja Gemma kohalikuks käitamiseks.

Vaata [Õppetund 19: väikeste keelemudelitega arendamine](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) praktilisi näiteid mõlema valiku kasutamise kohta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->