# Výber a konfigurácia poskytovateľa LLM 🔑

Zadania **môžu** byť tiež nastavené na prácu s jedným alebo viacerými nasadeniami veľkých jazykových modelov (LLM) cez podporovaného poskytovateľa služieb, ako sú OpenAI, Azure alebo Hugging Face. Tieto poskytujú _hostovaný endpoint_ (API), ku ktorému môžeme programovo pristupovať s vhodnými povereniami (API kľúčom alebo tokenom). V tomto kurze preberáme týchto poskytovateľov:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s rôznymi modelmi vrátane základnej série GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pre OpenAI modely so zameraním na pripravenosť pre podniky
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre modely od OpenAI, Meta, Mistral, Cohere, Microsoft a ďalšie, s autentifikáciou cez Microsoft Entra ID alebo API kľúč zdroja, ako umožňuje endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pre open-source modely a inferenčný server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) alebo [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), ak radšej spúšťate modely úplne offline na vlastnom zariadení, bez potreby cloudového predplatného

**Na tieto cvičenia si budete musieť vytvoriť vlastné účty**. Zadania sú voliteľné, takže si môžete vybrať nastavenie jedného, všetkých alebo žiadneho z poskytovateľov podľa svojich záujmov. Niekoľko rád k registrácii:

| Registrácia | Cena | API kľúč | Playground | Komentáre |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cenník](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na báze projektu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kódu, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostupných viacero modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cenník](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Rýchly štart SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Rýchly štart Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Je potrebné sa vopred prihlásiť na prístup](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cenník](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavenie projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Predplatné Azure povinné; skontrolujte poplatky za model/nástroj, oprávnenosť na skúšku a kvóty |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cenník](https://huggingface.co/pricing) | [Prístupové tokeny](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat má limitované modely](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Zadarmo (beží na vašom zariadení) | Nie je vyžadovaný | [Lokálne CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Úplne offline, OpenAI-kompatibilný endpoint |
| | | | | |

Postupujte podľa pokynov nižšie na _konfiguráciu_ tohto repozitára na použitie s rôznymi poskytovateľmi. Zadania, ktoré vyžadujú konkrétneho poskytovateľa, budú obsahovať jeden z týchto tagov v názve súboru:

- `aoai` - vyžaduje Azure OpenAI endpoint, kľúč
- `oai` - vyžaduje OpenAI endpoint, kľúč
- `hf` - vyžaduje Hugging Face token
- `githubmodels` - starší prefix názvu súboru; tieto migrované príklady vyžadujú Microsoft Foundry Models endpoint a kľúč

Môžete nakonfigurovať jedného, žiadneho alebo všetkých poskytovateľov. Súvisiace zadania jednoducho skončia chybou pri chýbajúcich povereniach.

## Vytvorte súbor `.env`

Predpokladáme, že ste už prečítali vyššie uvedené pokyny, zaregistrovali sa u príslušného poskytovateľa a získali požadované autentifikačné údaje (API_KĽÚČ alebo token). V prípade Azure OpenAI predpokladáme, že máte tiež platné nasadenie služby Azure OpenAI (endpoint) s minimálne jedným GPT modelom nasadeným pre dokončenie chatu.

Ďalším krokom je nastavenie vašich **lokálnych premenných prostredia** podľa nasledujúceho postupu:

1. Pozrite sa do koreňového priečinka na súbor `.env.copy`, ktorý by mal obsahovať niečo takéto:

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

2. Skopírujte tento súbor na `.env` pomocou nižšie uvedeného príkazu. Tento súbor je _gitignore-ovaný_, aby boli tajomstvá v bezpečí.

   ```bash
   cp .env.copy .env
   ```

3. Vyplňte hodnoty (nahraďte zástupné znaky napravo od `=`) podľa popisu v nasledujúcej sekcii.

4. (Voliteľné) Ak používate GitHub Codespaces, máte možnosť uložiť premenné prostredia ako _Codespaces tajomstvá_ spojené s týmto repozitárom. V takom prípade nebude potrebné nastavovať lokálny súbor .env. **Táto možnosť však funguje len v prípade, že používate GitHub Codespaces.** Súbor .env si budete musieť nastaviť, ak používate Docker Desktop.

## Naplňte súbor `.env`

Pozrime sa rýchlo na názvy premenných, aby sme pochopili, čo predstavujú:

| Premenná  | Popis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Toto je používateľský prístupový token, ktorý ste nastavili vo svojom profile |
| OPENAI_API_KEY | Toto je autorizačný kľúč pre používanie služby pre ne-Azure OpenAI endpointy |
| AZURE_OPENAI_API_KEY | Toto je autorizačný kľúč pre používanie tejto služby |
| AZURE_OPENAI_ENDPOINT | Toto je nasadený endpoint pre Azure OpenAI zdroj |
| AZURE_OPENAI_DEPLOYMENT | Toto je endpoint nasadenia modelu pre _generovanie textu_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Toto je endpoint nasadenia modelu pre _vektorové vloženia (embeddings)_ |
| AZURE_INFERENCE_ENDPOINT | Toto je základný endpoint vášho Microsoft Foundry zdroja (napr. `https://<resource-name>.services.ai.azure.com`), používaný pre Microsoft Foundry Models. Príklady k nemu pridávajú `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Toto je API kľúč pre váš Microsoft Foundry projekt |
| | |

Poznámka: Posledné dve premenné Azure OpenAI odrážajú predvolený model pre dokončenie chatu (generovanie textu) a vyhľadávanie vo vektoroch (embeddings) v danom poradí. Pokyny na ich nastavenie budú definované v príslušných zadaniach.

## Konfigurácia Azure OpenAI: cez portál

> **Poznámka:** Služba Azure OpenAI je teraz súčasťou [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Zdroje a nasadenia sa stále zobrazujú v Azure portáli, no každodenná správa modelov (nasadenia, playground, monitorovanie) prebieha teraz v Foundry portáli namiesto starého samostatného "Azure OpenAI Studio".

Hodnoty koncového bodu Azure OpenAI a kľúča nájdete v [Azure Portáli](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), tak začnime tam.

1. Prejdite do [Azure Portálu](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite na možnosť **Kľúče a Koncový bod** v bočnom paneli (menu vľavo).
1. Kliknite na **Zobraziť kľúče** – mali by ste vidieť nasledujúce: KĽÚČ 1, KĽÚČ 2 a Koncový bod.
1. Použite hodnotu KĽÚČ 1 pre AZURE_OPENAI_API_KEY
1. Použite hodnotu Koncového bodu pre AZURE_OPENAI_ENDPOINT

Ďalej potrebujeme koncové body pre špecifické modely, ktoré sme nasadili.

1. Kliknite na možnosť **Nasadenia modelov** v bočnom paneli (ľavé menu) pre Azure OpenAI zdroj.
1. Na cieľovej stránke kliknite na **Prejsť do portálu Microsoft Foundry** (alebo **Spravovať nasadenia**, v závislosti od typu vášho zdroja)

Tým sa dostanete do portálu Microsoft Foundry, kde nájdeme ostatné hodnoty ako je popísané nižšie.

## Konfigurácia Azure OpenAI: Z portálu Microsoft Foundry

1. Prejdite do [portálu Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **zo svojho zdroja** ako bolo popísané vyššie.
1. Kliknite na kartu **Nasadenia** (bočný panel, vľavo) pre zobrazenie aktuálne nasadených modelov.
1. Ak váš požadovaný model nie je nasadený, použite **Nasadiť model** na jeho nasadenie z [katalógu modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Budete potrebovať _model na generovanie textu_ - odporúčame: **gpt-5-mini**
1. Budete potrebovať _model na vkladanie textu_ - odporúčame **text-embedding-3-small**

Teraz aktualizujte premenné prostredia tak, aby odrážali použitý _názov nasadenia_. Typicky to bude rovnaké ako názov modelu, ak ste ho explicitne nezmenili. Napríklad by ste mohli mať:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Nezabudnite uložiť .env súbor po dokončení**. Teraz môžete súbor zatvoriť a vrátiť sa k inštrukciám na spustenie poznámkového bloku.

## Konfigurácia OpenAI: Z profilu

Váš OpenAI API kľúč nájdete vo vašom [OpenAI účte](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ak účet nemáte, môžete si ho založiť a vytvoriť API kľúč. Po získaní kľúča ho môžete použiť na vyplnenie premennej `OPENAI_API_KEY` v súbore `.env`.

## Konfigurácia Hugging Face: Z profilu

Váš Hugging Face token nájdete vo svojom profile v sekcii [Prístupové tokeny](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nezverejňujte ich ani nesdielajte verejne. Namiesto toho si pre tento projekt vytvorte nový token a skopírujte ho do súboru `.env` pod premennú `HUGGING_FACE_API_KEY`. _Poznámka:_ Technicky nejde o API kľúč, ale používa sa na autentifikáciu, preto zachovávame toto pomenovanie pre konzistenciu.

## Konfigurácia modelov Microsoft Foundry: Z portálu

> **Poznámka:** Modely Microsoft Foundry ponúkajú katalóg modelov od viacerých poskytovateľov. Použitie nemusí byť vždy zadarmo: skontrolujte fakturáciu, ceny modelov a kvóty. Existujúce ukážky kurzov používajú štandardné OpenAI SDK cez koncový bod `/openai/v1/` zdroja.

1. Prejdite do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) a vytvorte (alebo otvorte) Foundry projekt.
1. Prezrite si [katalóg modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a nasadte model, napríklad `gpt-5-mini`.
1. Na stránke **Prehľad** projektu skopírujte **koncový bod** a **API kľúč**.
1. Použite hodnotu kľúča pre `AZURE_INFERENCE_CREDENTIAL` a základnú URL zdroja pre `AZURE_INFERENCE_ENDPOINT` vo vašom súbore `.env` - len `https://<resource-name>.services.ai.azure.com`, bez žiadneho prípony `/models` alebo `/api/projects/...`. Ukážky dopĺňajú `/openai/v1/` a používajú SDK `openai`, takže ten istý koncový bod funguje pre OpenAI modely (napr. `gpt-5-mini`) aj pre ostatné modely z katalógu (napr. `Llama-3.3-70B-Instruct`).

### Lekcia 17: nastavenie agenta bez kľúča

[Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa **projekt
endpoint**, nie základnú URL zdroja vyššie. Vyžaduje Python 3.11+ (alebo .NET 8
SDK), nasadenie modelu a identitu Entra s rolou **Foundry User**
(predtým **Azure AI používateľ**) v
príslušnom rozsahu. Vytváranie zdrojov/deployments vyžaduje dodatočné oprávnenia.
Postupujte podľa [rýchleho štartu zdroja Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Spustite `az login`, vyberte svoje predplatné, potom skopírujte Lekciu 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` v adresári tejto lekcie:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Nainštalujte pripnuté požiadavky lekcie namiesto pridávania Agent Framework do
prostredia platného pre celý kurz. Príklady používajú `AzureCliCredential` v Pythone a
`DefaultAzureCredential` v .NET. Pre nasadené aplikácie explicitne nakonfigurujte spravovanú
identitu. Nie je potrebný žiadny kľúč API modelu ani prihlasovacie údaje GitHub.

## Offline / Lokálni poskytovatelia

Ak radšej nechcete vôbec používať cloudové predplatné, môžete kompatibilné otvorené modely spúšťať priamo na svojom zariadení:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft runtime zariadenia. Automaticky vyberá najlepší výkonný poskytovateľ (NPU, GPU alebo CPU) a vystavuje kompatibilnú OpenAI koncovú stanicu, takže môžete väčšinu ukážkového kódu v tomto kurze znovu použiť s minimálnymi zmenami. Pozrite si [Foundry Local dokumentáciu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) na začiatok alebo nainštalujte pomocou `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - populárna alternatíva na lokálne spúšťanie otvorených modelov ako Llama, Phi, Mistral a Gemma.

Pozrite si [Lekciu 19: Budovanie s SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) pre praktické príklady oboch možností.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->