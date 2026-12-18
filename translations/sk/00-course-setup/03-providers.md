# Výber a konfigurácia poskytovateľa LLM 🔑

Zadania **možno** nastaviť aj na používanie jedného alebo viacerých nasadení veľkých jazykových modelov (LLM) prostredníctvom podporovaného poskytovateľa služieb, ako sú OpenAI, Azure alebo Hugging Face. Tie poskytujú _hostovaný koncový bod_ (API) ku ktorému môžeme programovo pristupovať pomocou správnych prihlasovacích údajov (kľúč alebo token API). V tomto kurze sa venujeme týmto poskytovateľom:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s rôznymi modelmi vrátane základného radu GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pre modely OpenAI so zameraním na pripravenosť pre podnikové prostredie
 - [Modely Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre modely od spoločností OpenAI, Meta, Mistral, Cohere, Microsoft a ďalších, s overovaním Microsoft Entra ID alebo kľúčom API zdroja podľa toho, čo podporuje koncový bod
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pre modely s otvoreným zdrojovým kódom a inferenčný server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) alebo [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ak chcete modely spúšťať úplne offline na vlastnom zariadení bez potreby cloudového predplatného

**Na tieto cvičenia budete potrebovať vlastné účty**. Zadania sú voliteľné, takže si môžete podľa svojich záujmov nastaviť jedného, všetkých alebo žiadneho z poskytovateľov. Niekoľko rád k registrácii:

| Registrácia | Cena | Kľúč API | Playground | Poznámky |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cenník](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Podľa projektu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kódu, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | K dispozícii viacero modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cenník](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Rýchly úvod k SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Rýchly úvod k Studiu](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [O prístup treba požiadať vopred](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cenník](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavenie projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vyžaduje sa predplatné Azure; overte si poplatky za používanie modelov/nástroja, oprávnenosť na skúšobnú verziu a kvóty |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cenník](https://huggingface.co/pricing) | [Prístupové tokeny](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat má obmedzený výber modelov](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Bezplatné (spúšťa sa na vašom zariadení) | Nevyžaduje sa | [Lokálne CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Úplne offline, koncový bod kompatibilný s OpenAI |
| | | | | |

Postupujte podľa pokynov nižšie a _nakonfigurujte_ tento repozitár na používanie rôznych poskytovateľov. Zadania, ktoré vyžadujú konkrétneho poskytovateľa, budú mať v názve súboru jednu z týchto značiek:

- `aoai` - vyžaduje koncový bod a kľúč Azure OpenAI
- `oai` - vyžaduje koncový bod a kľúč OpenAI
- `hf` - vyžaduje token Hugging Face
- `githubmodels` - predpona starého názvu súboru; tieto migrované ukážky vyžadujú koncový bod a kľúč Microsoft Foundry Models

Môžete nakonfigurovať jedného, žiadneho alebo všetkých poskytovateľov. Súvisiace zadania jednoducho skončia chybou, ak chýbajú prihlasovacie údaje.

## Vytvorenie `.env` súboru

Predpokladáme, že ste si už prečítali vyššie uvedené pokyny, zaregistrovali sa u príslušného poskytovateľa a získali potrebné prihlasovacie údaje (API_KEY alebo token). V prípade Azure OpenAI predpokladáme aj to, že máte platné nasadenie služby Azure OpenAI (koncového bodu) s nasadeným aspoň jedným modelom GPT na dokončovanie chatu.

Ďalším krokom je nastaviť **premenné lokálneho prostredia** nasledovne:

1. V koreňovom priečinku vyhľadajte `.env.copy` súbor, ktorý by mal mať takýto obsah:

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

2. Skopírujte tento súbor do `.env` pomocou nižšie uvedeného príkazu. Tento súbor je _ignorovaný systémom Git_, na ochranu tajných údajov.

   ```bash
   cp .env.copy .env
   ```

3. Vyplňte hodnoty (a nahraďte zástupné symboly na pravej strane `=`) podľa pokynov v nasledujúcej časti.

4. (Možnosť) Ak používate GitHub Codespaces, môžete uložiť premenné prostredia ako _tajné údaje Codespaces_ priradené k tomuto repozitáru. V takom prípade nemusíte nastavovať lokálny súbor .env. **Upozorňujeme však, že táto možnosť funguje iba pri používaní GitHub Codespaces.** Ak namiesto toho používate Docker Desktop, stále budete musieť nastaviť súbor .env.

## Vyplnenie `.env` súboru

Pozrime sa v krátkosti na názvy premenných, aby sme pochopili, čo označujú:

| Premenná  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Toto je používateľský prístupový token, ktorý ste nastavili vo svojom profile |
| OPENAI_API_KEY | Toto je autorizačný kľúč na používanie služby pre koncové body OpenAI, ktoré nie sú Azure |
| AZURE_OPENAI_API_KEY | Toto je autorizačný kľúč na používanie tejto služby |
| AZURE_OPENAI_ENDPOINT | Toto je nasadený koncový bod zdroja Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Toto je _generatívny textový_ koncový bod nasadeného modelu |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Toto je _textových vektorových reprezentácií_ koncový bod nasadeného modelu |
| AZURE_INFERENCE_ENDPOINT | Toto je základný koncový bod vášho zdroja Microsoft Foundry (napr. `https://<resource-name>.services.ai.azure.com`), používaný pre Microsoft Foundry Models. Ukážky k nemu pripájajú `/openai/v1/` túto hodnotu |
| AZURE_INFERENCE_CREDENTIAL | Toto je kľúč API pre váš projekt Microsoft Foundry |
| | |

Poznámka: Posledné dve premenné Azure OpenAI označujú predvolený model na dokončovanie chatu (generovanie textu) a vektorové vyhľadávanie (vkladanie) v tomto poradí. Pokyny na ich nastavenie budú uvedené v príslušných zadaniach.

## Konfigurácia Azure OpenAI: cez portál

> **Poznámka:** Azure OpenAI Service je teraz súčasťou [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Zdroje a nasadenia sa stále zobrazujú na portáli Azure, no každodenná správa modelov (nasadenia, playground a monitorovanie) teraz prebieha na portáli Foundry, nie v starom samostatnom „Azure OpenAI Studio“.

Hodnoty koncového bodu a kľúča Azure OpenAI nájdete na [portáli Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) začnime teda tam.

1. Prejdite na [portál Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite na možnosť **Kľúče a koncový bod** na bočnom paneli (v ponuke vľavo).
1. Kliknite na **Zobraziť kľúče** – mali by ste vidieť tieto položky: KEY 1, KEY 2 a Endpoint.
1. Hodnotu KEY 1 použite pre AZURE_OPENAI_API_KEY
1. Hodnotu Endpoint použite pre AZURE_OPENAI_ENDPOINT

Ďalej potrebujeme koncové body konkrétnych nasadených modelov.

1. Kliknite na možnosť **Nasadenia modelov** na bočnom paneli (v ponuke vľavo) zdroja Azure OpenAI.
1. Na cieľovej stránke kliknite na **Prejsť na portál Microsoft Foundry** (alebo **Spravovať nasadenia**, podľa typu vášho zdroja)

Tým sa otvorí portál Microsoft Foundry, kde nájdeme ďalšie hodnoty uvedené nižšie.

## Konfigurácia Azure OpenAI: cez portál Microsoft Foundry

1. Prejdite na [portál Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **z vášho zdroja** podľa vyššie uvedeného opisu.
1. Kliknite na kartu **Nasadenia** na (bočnom paneli vľavo) a zobrazte aktuálne nasadené modely.
1. Ak požadovaný model nie je nasadený, použite možnosť **Nasadiť model** a nasaďte ho z [katalógu modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Budete potrebovať model na _generovanie textu_ – odporúčame: **gpt-5-mini**
1. Budete potrebovať model na _vkladanie textov_ – odporúčame **text-embedding-3-small**

Teraz aktualizujte premenné prostredia tak, aby odrážali použitý _názov nasadenia_ . Zvyčajne bude rovnaký ako názov modelu, pokiaľ ste ho výslovne nezmenili. Napríklad môžete mať:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po dokončení nezabudnite uložiť súbor .env**. Teraz môžete súbor zavrieť a vrátiť sa k pokynom na spustenie notebooku.

## Konfigurácia OpenAI: cez profil

Kľúč API OpenAI nájdete vo svojom [účte OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ak účet ešte nemáte, môžete si ho vytvoriť a vygenerovať kľúč API. Keď budete mať kľúč, môžete ho použiť na vyplnenie `OPENAI_API_KEY` premennej v `.env` súbore.

## Konfigurácia Hugging Face: cez profil

Token Hugging Face nájdete vo svojom profile v časti [Prístupové tokeny](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nezverejňujte ich ani s nikým nezdieľajte. Namiesto toho vytvorte nový token na použitie v tomto projekte a skopírujte ho do `.env` súboru do premennej `HUGGING_FACE_API_KEY` . _Poznámka:_ Technicky nejde o kľúč API, ale používa sa na overovanie, preto toto označenie ponechávame kvôli jednotnosti.

## Konfigurácia Microsoft Foundry Models: cez portál

> **Poznámka:** Microsoft Foundry Models ponúka katalóg modelov od viacerých poskytovateľov. Používanie nemusí byť bezplatné: overte si fakturáciu predplatného, ceny modelov a kvóty. Existujúce ukážky kurzu používajú štandardné OpenAI SDK prostredníctvom `/openai/v1/` koncového bodu zdroja.

1. Prejdite na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) a vytvorte (alebo otvorte) projekt Foundry.
1. Prehliadnite si [katalóg modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a nasaďte model, napríklad `gpt-5-mini`.
1. Na stránke projektu **Prehľad** skopírujte **koncový bod** a **kľúč API**.
1. Hodnotu kľúča použite pre `AZURE_INFERENCE_CREDENTIAL` a základnú adresu URL zdroja pre `AZURE_INFERENCE_ENDPOINT` v `.env` súbore; iba `https://<resource-name>.services.ai.azure.com`, bez prípony `/models` ani `/api/projects/...` . Ukážky k nemu pripájajú `/openai/v1/` a používajú `openai` SDK, takže rovnaký koncový bod funguje pre modely OpenAI (napr. `gpt-5-mini`) aj pre ostatné modely v katalógu (napr. `Llama-3.3-70B-Instruct`).

### Lekcia 17: nastavenie agenta bez kľúča

[Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa **projektový
koncový bod**, namiesto vyššie uvedenej základnej adresy URL zdroja. Vyžaduje Python 3.12+ (alebo súpravu SDK pre .NET 8
SDK), nasadenie modelu a identitu Entra s rolou **Foundry User** rola
(predtým **Azure AI User**) v
príslušnom rozsahu. Vytváranie nasadení zdroja/vyžaduje ďalšie povolenia.
Postupujte podľa [rýchleho úvodu k zdroju Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Spustite `az login`, vyberte svoje predplatné a skopírujte koncový bod z lekcie 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` v adresári tejto lekcie:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Nainštalujte pripnuté závislosti lekcie namiesto pridávania Agent Framework do
prostredia pre celý kurz. Ukážky používajú `AzureCliCredential` v Pythone a
`DefaultAzureCredential` v .NET. V nasadených aplikáciách výslovne nakonfigurujte spravovanú
identitu. Nie je potrebný kľúč API modelu ani prihlasovacie údaje GitHubu.

## Offline / lokálni poskytovatelia

Ak nechcete vôbec používať cloudové predplatné, môžete kompatibilné otvorené modely spúšťať priamo na vlastnom zariadení:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – lokálne prostredie na zariadení od spoločnosti Microsoft. Automaticky vyberie najvhodnejší výpočtový procesor (NPU, GPU alebo CPU) a sprístupní koncový bod kompatibilný s OpenAI, takže väčšinu ukážkového kódu v tomto kurze môžete použiť s minimálnymi úpravami. Začnite podľa pokynov v [dokumentácii Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) alebo nainštalujte pomocou `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – obľúbená alternatíva na lokálne spúšťanie otvorených modelov, ako sú Llama, Phi, Mistral a Gemma.

Pozrite si [Lekciu 19: Tvorba s SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) kde nájdete praktické príklady používania oboch možností.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->