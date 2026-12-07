# Výběr a konfigurace poskytovatele LLM 🔑

Úlohy **lze** také nastavit pro práci s jednou či více nasazenými instancemi velkých jazykových modelů (LLM) prostřednictvím podporovaného poskytovatele služeb, jako je OpenAI, Azure nebo Hugging Face. Ti poskytují _hostovaný koncový bod_ (API) ke kterému můžeme programově přistupovat pomocí správných přihlašovacích údajů (klíče API nebo tokenu). V tomto kurzu se věnujeme těmto poskytovatelům:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s různými modely včetně základní řady GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pro modely OpenAI se zaměřením na připravenost pro podnikové použití
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pro modely od OpenAI, Meta, Mistral, Cohere, Microsoftu a dalších, s ověřováním pomocí Microsoft Entra ID nebo klíče API prostředku podle podpory daného koncového bodu
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pro open-source modely a inferenční server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) nebo [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) pokud chcete modely spouštět zcela offline na vlastním zařízení bez nutnosti cloudového předplatného

**Pro tato cvičení budete muset použít vlastní účty**. Úlohy jsou nepovinné, takže si podle svých zájmů můžete nastavit jednoho, všechny nebo žádného poskytovatele. Několik pokynů k registraci:

| Registrace | Cena | Klíč API | Playground | Poznámky |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Ceník](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Podle projektu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kódu, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | K dispozici více modelů |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Ceník](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Rychlý start se SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Rychlý start se Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [O přístup je nutné požádat předem](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Ceník](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavení projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Je vyžadováno předplatné Azure; ověřte poplatky za modely/a nástroje, nárok na zkušební verzi a kvóty |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Ceník](https://huggingface.co/pricing) | [Přístupové tokeny](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat má omezený výběr modelů](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Zdarma (běží na vašem zařízení) | Není vyžadován | [Lokální CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Plně offline koncový bod kompatibilní s OpenAI |
| | | | | |

Podle následujících pokynů _nakonfigurujte_ tento repozitář pro použití s různými poskytovateli. Úlohy vyžadující konkrétního poskytovatele budou mít v názvu souboru jednu z těchto značek:

- `aoai` - vyžaduje koncový bod a klíč Azure OpenAI
- `oai` - vyžaduje koncový bod a klíč OpenAI
- `hf` - vyžaduje token Hugging Face
- `githubmodels` - starší předpona názvu souboru; tyto migrované ukázky vyžadují koncový bod a klíč Microsoft Foundry Models

Můžete nakonfigurovat jednoho, žádného nebo všechny poskytovatele. Příslušné úlohy při chybějících přihlašovacích údajích jednoduše skončí chybou.

## Vytvořte soubor `.env` pro konfiguraci

Předpokládáme, že jste si již přečetli výše uvedené pokyny, zaregistrovali se u příslušného poskytovatele a získali požadované ověřovací údaje (API_KEY nebo token). V případě Azure OpenAI také předpokládáme, že máte platnou nasazenou instanci služby Azure OpenAI Service (koncový bod) s alespoň jedním modelem GPT nasazeným pro generování odpovědí v chatu.

Dalším krokem je nastavit **lokální proměnné prostředí** následovně:

1. V kořenové složce vyhledejte soubor `.env.copy` který by měl mít následující obsah:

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

2. Zkopírujte tento soubor jako `.env` pomocí níže uvedeného příkazu. Tento soubor je _vyloučen pomocí gitignore_, což chrání tajné údaje.

   ```bash
   cp .env.copy .env
   ```

3. Vyplňte hodnoty (nahraďte zástupné hodnoty na pravé straně znaku `=`) podle popisu v následující části.

4. (Možnost) Pokud používáte GitHub Codespaces, můžete proměnné prostředí uložit jako _tajné údaje Codespaces_ přidružené k tomuto repozitáři. V takovém případě nebudete muset nastavovat lokální soubor .env. **Tato možnost však funguje pouze při použití GitHub Codespaces.** Pokud místo toho používáte Docker Desktop, budete muset soubor .env přesto nastavit.

## Vyplňte soubor `.env` hodnotami

Podívejme se stručně na názvy proměnných, abychom pochopili, co představují:

| Proměnná  | Popis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Uživatelský přístupový token, který jste nastavili ve svém profilu |
| OPENAI_API_KEY | Autorizační klíč pro používání služby s koncovými body OpenAI mimo Azure |
| AZURE_OPENAI_API_KEY | Autorizační klíč pro používání této služby |
| AZURE_OPENAI_ENDPOINT | Koncový bod nasazeného prostředku Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Koncový bod nasazení modelu pro _generování textu_ v dané službě |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Koncový bod nasazení modelu pro _textové embeddingy_ v dané službě |
| AZURE_INFERENCE_ENDPOINT | Základní koncový bod vašeho prostředku Microsoft Foundry (např. `https://<resource-name>.services.ai.azure.com`), používaný pro Microsoft Foundry Models. Ukázky k němu připojují `/openai/v1/` jako příponu |
| AZURE_INFERENCE_CREDENTIAL | Klíč API vašeho projektu Microsoft Foundry |
| | |

Poznámka: Poslední dvě proměnné Azure OpenAI určují výchozí modely pro generování odpovědí v chatu (generování textu) a vektorové vyhledávání (embeddingy) v uvedeném pořadí. Pokyny k jejich nastavení budou uvedeny v příslušných úlohách.

## Konfigurace Azure OpenAI: z portálu

> **Poznámka:** Azure OpenAI Service je nyní součástí [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Prostředky a nasazení se stále zobrazují v Azure Portal, ale běžná správa modelů (nasazení, playground, monitorování) nyní probíhá na portálu Foundry namísto původního samostatného „Azure OpenAI Studio“.

Koncový bod a klíč Azure OpenAI najdete v [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) takže začneme tam.

1. Přejděte na [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klikněte na možnost **Keys and Endpoint** v postranním panelu (nabídka vlevo).
1. Klikněte na **Show Keys** - měli byste vidět následující položky: KEY 1, KEY 2 a Endpoint.
1. Hodnotu KEY 1 použijte pro AZURE_OPENAI_API_KEY
1. Hodnotu Endpoint použijte pro AZURE_OPENAI_ENDPOINT

Dále potřebujeme koncové body konkrétních modelů, které jsme nasadili.

1. Klikněte na možnost **Model deployments** v postranním panelu (nabídka vlevo) prostředku Azure OpenAI.
1. Na cílové stránce klikněte na **Go to Microsoft Foundry portal** (nebo **Manage Deployments**, podle typu prostředku)

Tím přejdete na portál Microsoft Foundry, kde najdeme další hodnoty podle níže uvedeného postupu.

## Konfigurace Azure OpenAI: z portálu Microsoft Foundry

1. Přejděte na [portál Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ze svého prostředku** podle výše uvedeného postupu.
1. Klikněte na kartu **Deployments** v nabídce (postranní panel vlevo) a zobrazte aktuálně nasazené modely.
1. Pokud požadovaný model není nasazen, použijte **Deploy model** k jeho nasazení z [katalogu modelů](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Budete potřebovat model pro _generování textu_ – doporučujeme: **gpt-5-mini**
1. Budete potřebovat model pro _textové embeddingy_ – doporučujeme **text-embedding-3-small**

Nyní aktualizujte proměnné prostředí tak, aby odpovídaly použitému _názvu nasazení_ . Ten bude obvykle stejný jako název modelu, pokud jste jej výslovně nezměnili. Můžete tedy mít například:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po dokončení nezapomeňte soubor .env uložit**. Nyní můžete soubor zavřít a vrátit se k pokynům pro spuštění notebooku.

## Konfigurace OpenAI: z profilu

Klíč OpenAI API najdete ve svém [účtu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Pokud jej nemáte, můžete si účet zaregistrovat a vytvořit klíč API. Jakmile klíč získáte, můžete jím vyplnit proměnnou `OPENAI_API_KEY` v souboru `.env` pro konfiguraci.

## Konfigurace Hugging Face: z profilu

Token Hugging Face najdete ve svém profilu v části [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nezveřejňujte jej ani veřejně nesdílejte. Místo toho vytvořte nový token pro použití v tomto projektu a zkopírujte jej do souboru `.env` pod proměnnou `HUGGING_FACE_API_KEY` určenou pro token. _Poznámka:_ Technicky vzato nejde o klíč API, ale používá se k ověřování, proto kvůli konzistenci zachováváme tuto konvenci pojmenování.

## Konfigurace Microsoft Foundry Models: z portálu

> **Poznámka:** Microsoft Foundry Models nabízí katalog modelů od více poskytovatelů. Používání nemusí být zdarma: ověřte si fakturaci předplatného, ceny modelů a kvóty. Stávající ukázky kurzu používají standardní OpenAI SDK prostřednictvím koncového bodu prostředku `/openai/v1/` pro přístup k modelům.

1. Přejděte na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) a vytvořte (nebo otevřete) projekt Foundry.
1. Projděte si [katalog modelů](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a nasaďte model, například `gpt-5-mini`.
1. Na stránce **Overview** projektu zkopírujte **koncový bod** a **klíč API**.
1. Hodnotu klíče použijte pro `AZURE_INFERENCE_CREDENTIAL` a základní URL prostředku pro `AZURE_INFERENCE_ENDPOINT` v souboru `.env` – pouze `https://<resource-name>.services.ai.azure.com`, bez přípony `/models` nebo `/api/projects/...` . Ukázky k němu připojují `/openai/v1/` a používají `openai` SDK, takže stejný koncový bod funguje pro modely OpenAI (např. `gpt-5-mini`) i další modely z katalogu (např. `Llama-3.3-70B-Instruct`).

### Lekce 17: nastavení agenta bez klíče

[Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá **koncový
bod projektu**, nikoli výše uvedenou základní URL prostředku. Vyžaduje Python 3.11+ (nebo .NET 8
SDK), nasazený model a identitu Entra s rolí **Foundry User** přiřazenou
(dříve **Azure AI User**) v
příslušném rozsahu. Vytváření prostředků/a nasazení vyžaduje další oprávnění.
Postupujte podle [rychlého startu pro prostředek Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Spusťte `az login`, vyberte své předplatné a poté zkopírujte soubor lekce 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) jako `.env` v adresáři dané lekce:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Nainstalujte závislosti lekce s pevně určenými verzemi namísto přidávání Agent Framework do
prostředí společného pro celý kurz. Příklady používají `AzureCliCredential` v Pythonu a
`DefaultAzureCredential` v .NET. Pro nasazené aplikace výslovně nakonfigurujte spravovanou
identitu. Není potřeba žádný klíč API modelu ani přihlašovací údaje GitHub.

## Offline / lokální poskytovatelé

Pokud vůbec nechcete používat cloudové předplatné, můžete kompatibilní otevřené modely spouštět přímo na svém zařízení:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - běhové prostředí Microsoftu na zařízení. Automaticky vybírá nejlepšího poskytovatele výpočtů (NPU, GPU nebo CPU) a poskytuje koncový bod kompatibilní s OpenAI, takže většinu ukázkového kódu v tomto kurzu můžete znovu použít s minimálními úpravami. Začněte podle [dokumentace Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) nebo jej nainstalujte pomocí `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - oblíbená alternativa pro lokální spouštění otevřených modelů, jako jsou Llama, Phi, Mistral a Gemma.

Viz [Lekce 19: Vývoj s SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) kde najdete praktické příklady využívající obě možnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->