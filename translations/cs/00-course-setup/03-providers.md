# Výběr a konfigurace poskytovatele LLM 🔑

Zadání **lze** také nakonfigurovat pro práci s jedním nebo více nasazeními velkých jazykových modelů (LLM) prostřednictvím podporovaného poskytovatele služeb, jako jsou OpenAI, Azure nebo Hugging Face. Ti poskytují _hostovaný koncový bod_ (API) ke kterému můžeme programově přistupovat se správnými přihlašovacími údaji (klíč nebo token API). V tomto kurzu probíráme tyto poskytovatele:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s různými modely, včetně hlavní řady GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pro modely OpenAI se zaměřením na připravenost pro podnikové nasazení
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pro modely od OpenAI, Meta, Mistral, Cohere, Microsoftu a dalších, s ověřováním pomocí Microsoft Entra ID nebo klíče rozhraní API prostředku, pokud ho koncový bod podporuje
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pro modely s otevřeným zdrojovým kódem a inferenční servery
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) nebo [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) pro inferenci přímo na zařízení po prvotním stažení, se samostatnými kontrolami podpory/běhového prostředí modelu

**Pro tato cvičení budete potřebovat vlastní účty**. Zadání jsou nepovinná, takže si podle svých zájmů můžete vybrat jednoho, všechny nebo žádného z poskytovatelů. Několik tipů k registraci:

| Registrace | Cena | Klíč API | Hřiště | Poznámky |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Ceník](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Založené na projektech](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kódu, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | K dispozici více modelů |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Ceník](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Rychlý start s SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Rychlý start ve Studiu](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [O přístup je nutné požádat předem](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Ceník](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavení projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vyžaduje předplatné Azure; ověřte poplatky za/nástroje modelu, nárok na zkušební verzi a kvóty |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Ceník](https://huggingface.co/pricing) | [Přístupové tokeny](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat má omezený výběr modelů](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Běží na vašem zařízení; vyžaduje se/úložiště | Není vyžadováno | [Místní CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Náhled; offline inference po stažení, neodpovídá plně cloudovému rozhraní API |
| | | | | |

Podle níže uvedených pokynů _nakonfigurujte_ toto úložiště pro použití s různými poskytovateli. Zadání, která vyžadují konkrétního poskytovatele, budou mít v názvu souboru jednu z těchto značek:

- `aoai` - vyžaduje koncový bod a klíč Azure OpenAI
- `oai` - vyžaduje koncový bod a klíč OpenAI
- `hf` - vyžaduje token Hugging Face
- `githubmodels` - zastaralá předpona názvu souboru; tyto ukázky používají Microsoft Foundry Models. Většina vyžaduje klíč; samostatný skript receptu v Pythonu pro lekci 06 podporuje také Entra ID.

Můžete nakonfigurovat jednoho, žádného nebo všechny poskytovatele. Související zadání jednoduše skončí chybou, pokud chybí přihlašovací údaje.

## Přehled životního cyklu modelů

Před nasazením ověřte, zda bude vámi zvolený model dostupný po dobu, po kterou ho potřebujete. **Ukončení podpory** může novým studentům znemožnit nasazení modelu, i když stávající nasazení stále fungují; **vyřazení z provozu** ukončí inferenci. Tato kontrola byla provedena **11. prosince 2026** pro výukové období končící **11. června 2027**.

Níže uvedené možnosti vycházejí z aktuálně zveřejněných informací, nikoli ze záruky, že poskytovatelé nevydají nová oznámení. Azure a přímé OpenAI mají odlišné harmonogramy. Ověřte přesnou **verzi**, hostovací službu, oblast a typ nasazení (způsob, jakým Azure model poskytuje a účtuje), místo abyste se spoléhali pouze na název modelu.

| Ukázková cesta | Možnost nebo stávající omezení | Výsledek kontroly |
| --- | --- | --- |
| Azure/Foundry Text, Responses API | `gpt-6-luna`, verze `2026-09-22` | **Podporuje období životního cyklu podle standardních zásad; omezené živé textové kontroly prošly.** Jeho ověřené obecné uvedení na trh dne **22. září 2026** spolu s dvanáctiměsíčními zásadami Azure znamená **odvozenou hranici ukončení podpory podle zásad: 22. září 2027**. Samostatně je plánované vyřazení z provozu stanoveno na **11. března 2028**, což potvrzuje harmonogram i rozhraní Models API. Obě data jsou za mezním datem kontroly; data životního cyklu neověřují celou laboratoř. Rozsah zkoušky funkčnosti je uveden níže. |
| Cvičení s teplotou, lekce 04/06 | `gpt-6-luna` přes Chat Completions | Nastavte `reasoning_effort="none"` a použijte `max_completion_tokens`. Řízení vzorkování zůstává součástí cvičení; nejde o obecné pravidlo pro všechny modely usuzování. |
| Přímé OpenAI Text, Responses API | `gpt-6-luna` | Aktivní, bez oznámeného vypnutí v kontrolovaném harmonogramu; samo o sobě to **nepotvrzuje šestiměsíční období bez ukončení podpory**. Přímé OpenAI `gpt-5-mini` se vypne **11. prosince 2026**, , na rozdíl od harmonogramu Azure. |
| Vložení Azure, včetně lekce 20 | `text-embedding-3-small`, verze `1` | Aktuálně obecně dostupné; plánované vyřazení z provozu **9. února 2028** podporuje období inference pro předplatná, která nasadí model v době, kdy na to mají nárok. **Dostupnost pro nová předplatná po celé výukové období není ověřena.** Pozdější datum vyřazení z provozu neprodlužuje přístup pro nové zákazníky. Pro dokumenty a dotazy použijte jedno nasazení a odpovídající dimenze; při změně modelu znovu vytvořte všechny uložené vektory a indexy. |
| Generování obrázků, lekce 09 | Python/TypeScript: `gpt-image-2.5-flare` prostřednictvím rozhraní Images API v1 | **Nesplňuje přísné požadavky na životní cyklus; možná je pouze offline migrace.** Harmonogram Azure uvádí verzi `2026-09-09` a vyřazení z provozu **9. září 2027**, zatímco dokumentace API uvádí snímek `2026-09-08`; nejde o zaměnitelné údaje. V regionálním katalogu kontrolovaného prostředku nebyla nalezena žádná položka Flare. Přímé OpenAI uvádí snímek `gpt-image-2.5-flare-2026-09-08` bez oznámeného vypnutí, ale u obrazových modelů platí pouze minimální tříměsíční výpovědní lhůta pro vyřazení z provozu. Cesta přes SDK .NET zůstává neověřená. |
| Trénování SFT, lekce 18 | Stávající `gpt-4.1-mini` cvičení | **Blokováno.** Samoobslužné dolaďování modelů v přímém OpenAI končí **15. prosince 2026**. Azure uvádí, že vyřazení trénování nenastane dříve než **14. dubna 2027** (u stávajících zákazníků) a vyřazení nasazení dolaďovaných modelů z provozu **14. října 2027**; jde o různé záruky. Model určený pouze k inferenci není náhradou SFT. |
| Generování Mistral, lekce 20 | Stávající cvičení s Mistral Small/a Large | **Blokováno.** `mistral-small-2503` je zastaralý a jeho vyřazení z provozu je naplánováno na **15. února 2027**. `Mistral-Large-3` je ve verzi Preview bez zveřejněného data vyřazení z provozu. Navržená náhrada Small používá spravované výpočetní prostředky a není ověřenou přímou náhradou. |
| Hostovaná inference Meta, lekce 21 | Stávající nabídky Llama 3.3/4 | **Blokováno.** Platnost těchto hostovaných nabídek končí **3. února 2027**. Nahrazení Meta jiným vydavatelem by změnilo cíl lekce. |
| Další příklady hostovaného katalogu | řada Phi-4; vkládání Cohere v3 | **Nejde o alternativy pro toto období.** Platnost hostovaných nabídek Phi-4 končí **17. ledna 2027**; Platnost nabídek vkládání Cohere v3 končí **15. února 2027**. Tato data se nevztahují na místně stažené váhy. |
| Stažené modely/tokenizéry, lekce 19 a místní části lekce 20/21 | Místní váhy a soubory tokenizéru | Vyřazení hostované nabídky z provozu **neznamená** vyřazení těchto stažených souborů z provozu. Samostatně ověřte licenci, hardware a místní běhové prostředí; dostupnost dalšího stahování zde není potvrzena. |
| Diagnostika Foundry Local, lekce 19 | CLI `0.14.0`, z mezipaměti `Phi-4-mini-instruct-generic-cpu:5` | Požadavky CLI a textové požadavky OpenAI SDK vrátily neprázdné odpovědi. **Schválení šestiměsíční podpory zůstává blokováno:** CLI/REST API je ve verzi Preview a jeho dokumentace připouští zpětně nekompatibilní změny bez upozornění. Jde o důkaz funkčnosti dnešní textové cesty, nikoli o příslib životního cyklu ani ověření celé lekce. |

Pro srovnání, Azure `gpt-5-mini` verze `2025-08-07` je aktuálně obecně dostupná s
plánovaným ukončením inference **13. července 2027**. Toto datum je za mezním datem kontroly,
ale neurčuje, kdy začne ukončování podpory pro nové zákazníky. Přímé OpenAI
oznámilo ukončení podpory `gpt-5-mini` / `gpt-5-mini-2025-08-07` dne **11. června 2026**
a uvádí vypnutí dne **11. prosince 2026**. Jeden harmonogram nelze zaměňovat
za druhý. Pro aktivní univerzální modely OpenAI platí minimální šestiměsíční
výpovědní lhůta před vyřazením z provozu, s výjimkami z důvodu bezpečnosti/a souladu s předpisy; nejde o příslib
že nebude oznámeno ukončení podpory.

Počáteční kontrola pouze pro čtení nezjistila žádná nasazení modelů. Po samostatném schválení
**prošlo v omezených živých kontrolách 7 textových a 4 vkládacích požadavků** pomocí dočasných nasazení
Azure `gpt-6-luna` a `text-embedding-3-small` . **Zkouška funkčnosti** je
malý časově omezený test vybraných funkcí, nikoli úplné spuštění lekce. Obě
dočasná nasazení byla po testování odstraněna.

Tyto kontroly ověřily recept v lekci 06 bez klíče, vybrané pomocné funkce lekce 04
a porovnání vkládání v lekci 08 a malé testy chatovacího/rozhraní API funkcí.
Neověřují **všechny** cesty v rámci ukázky, celé notebooky, ukázky v TypeScriptu
ani celý kurz. Kontroly pomocných funkcí notebooku používaly klienta Entra ID
poskytnutého testovacím nástrojem, nikoli buňky nastavení založené na klíči. Nastavení
založená na klíči zůstávají nekompatibilní s prostředky, u nichž jsou klíče API zakázané, pokud nejsou samostatně
upravená. Při sdílení
výsledků nezveřejňujte skutečné údaje o účtu, prostředku ani koncovém bodu.

Používejte společně [harmonogram vyřazování Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [zásady životního cyklu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)a [ukončování podpory přímého OpenAI](https://developers.openai.com/api/docs/deprecations) . Standardní zásady Azure stanovují zahájení ukončování podpory po 12 měsících a vyřazení z provozu po 18 měsících, s výjimkami pro konkrétní vydavatele. Nepočítejte přesné datum ukončení podpory z řetězce verze modelu a nepředpokládejte, že pozdější datum vyřazení z provozu prodlužuje přístup nových zákazníků.

U Azure Luna [oficiální oznámení o obecném uvedení na trh](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) stanovuje **22. září 2026** nezávisle na řetězci verze. Po přičtení dvanácti měsíců podle zásad získáme **22. září 2027**. . Jde o hranici odvozenou ze zásad, nikoli o samostatně zveřejněné datum ukončení podpory konkrétního modelu. Plánované datum vyřazení z provozu **11. března 2028** ponechte oddělené a nepřepočítávejte ho. Závazky vyplývající ze standardních zásad představují pro tuto kontrolu dostatečný podklad pro plánování; nevylučují omezení regionální kapacity ani výjimečné vyřazení z provozu z bezpečnostních důvodů.

Azure definuje stávajícího zákazníka na úrovni **předplatného a přesné verze modelu** : dané předplatné muselo tuto verzi nasadit již dříve. Nové předplatné ve stejném tenantovi přístup nezíská automaticky. To je důležité u vkládání: nasazení aktuálně způsobilé verze umožňuje její další používání až do plánovaného vyřazení z provozu, ale neurčuje, kdy ji bude moci poprvé nasadit nové předplatné budoucího studenta.

• **Zkontrolujte své nasazení**: Prověřte `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` a skladovou položku každého SKU v `deprecationDate` rozhraní [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Úplné mapování rozhraní API v zásadách životního cyklu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) výslovně definuje `GenerallyAvailable` jako obecně dostupné, `Deprecating` jako zastaralé, ale stále dostupné stávajícím zákazníkům, a `Deprecated` jako vyřazené z provozu. Čtěte stav a data společně: `deprecation.inference` představuje hranici vyřazení inference z provozu, nikoli počátek ukončování podpory pro nové zákazníky. Porovnejte údaje s aktuálním harmonogramem a rozlišujte zveřejněná data, hranice odvozené ze zásad a nevyřešená data.
• **Zkontrolujte požadavek**: Ověřte [podporu Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametry usuzování a vzorkování](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)a [pokyny k migraci GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Naše krátké příklady s omezeným počtem tokenů vypínají usuzování, aby malý rozpočet mohl vytvořit viditelný text. Nenahrazujte `max_tokens` za `max_output_tokens`.
• **Vyzkoušejte malý příklad**: Než spustíte celou lekci, ověřte reprezentativní výzvy, volání funkcí, vkládání a výstupy obrázků ve vlastním nasazení. Testy místní syntaxe nebo simulovaných požadavků nedokážou prokázat dostupnost služby, kvalitu odpovědí ani náklady. Karta modelu [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) ho popisuje jako cenově výhodnou možnost; ověřte si skutečné ceny a kvóty svého poskytovatele.
• **Uchovávejte konfiguraci v soukromí**: Skutečné klíče a koncové body ukládejte pouze do souboru ignorovaného systémem správy verzí `.env`. Ve zdrojovém kódu, snímcích obrazovky a výstupech notebooků sdílejte zástupné hodnoty. Před každým spuštěním kurzu znovu ověřte data životního cyklu a sledujte oznámení poskytovatele.

## Vytvořte `.env` soubor

Předpokládáme, že jste si již přečetli výše uvedené pokyny, zaregistrovali se u příslušného poskytovatele a získali požadované ověřovací údaje (API_KEY nebo token). V případě Azure OpenAI předpokládáme také, že máte platné nasazení služby Azure OpenAI (koncový bod) s nasazeným alespoň jedním modelem GPT pro dokončování chatu.

Dalším krokem je nakonfigurovat vaše **místní proměnné prostředí** takto:

1. V kořenové složce vyhledejte `.env.copy` soubor, který by měl obsahovat něco jako toto:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Zkopírujte tento soubor do `.env` pomocí níže uvedeného příkazu. Tento soubor je _ignorován Gitem_, a chrání tak tajné údaje.

   ```bash
   cp .env.copy .env
   ```

3. Vyplňte hodnoty (nahraďte zástupné hodnoty na pravé straně `=`) podle pokynů v následující části.

4. (Možnost) Pokud používáte GitHub Codespaces, můžete proměnné prostředí uložit jako _tajné údaje Codespaces_ přidružené k tomuto úložišti. V takovém případě nemusíte nastavovat místní soubor .env. **Upozorňujeme však, že tato možnost funguje pouze při použití GitHub Codespaces.** Pokud místo toho používáte Docker Desktop, budete stále muset nastavit soubor .env.

## Vyplnění souboru `.env` soubor

Pojďme se krátce podívat na názvy proměnných a zjistit, co představují:

| Proměnná  | Popis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Jde o přístupový token uživatele, který jste nastavili ve svém profilu |
| OPENAI_API_KEY | Jde o autorizační klíč pro použití služby u koncových bodů, které nejsou Azure OpenAI |
| OPENAI_IMAGE_MODEL | Volitelné přepsání snímku obrazu pro přímý skript OpenAI; jeho životní cyklus posuzujte odděleně od Azure |
| AZURE_OPENAI_API_KEY | Jde o autorizační klíč pro použití této služby |
| AZURE_OPENAI_ENDPOINT | Jde o nasazený koncový bod prostředku Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Jde o koncový bod nasazení modelu pro _generování textu_ Jde o koncový bod nasazení modelu |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Jde o koncový bod nasazení modelu pro _vkládání textu_ Jde o koncový bod nasazení modelu |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Jde o samostatný název nasazení pro _generování obrázků_ používaný v lekci 09 |
| AZURE_INFERENCE_ENDPOINT | Jde o základní koncový bod vašeho prostředku Microsoft Foundry (např. `https://<resource-name>.services.ai.azure.com`), používaný pro Microsoft Foundry Models. Ukázky k němu připojují `/openai/v1/` k němu |
| AZURE_INFERENCE_CREDENTIAL | Klíč rozhraní API prostředku pro ukázky Microsoft Foundry založené na klíči, pouze tam, kde je to povoleno |
| AZURE_INFERENCE_AUTH | Tento volitelný přepínač čte pouze samostatná ukázka Pythonu z lekce 06: `key` (výchozí) nebo `entra`. Nemění ostatní poznámkové bloky ani aplikace. |
| AZURE_INFERENCE_CHAT_MODEL | Název nasazení pro cvičení s teplotou a samostatný skript receptu v lekci 06, který používá `gpt-6-luna` s vypnutým uvažováním |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Název nasazení pro vkládání v lekci 20; pro dokumenty i dotazy použijte stejný model |
| | |

Poznámka: Proměnné nasazení Azure OpenAI rozlišují textové modely, modely pro vkládání a obrazové modely. Při jejich nastavování se řiďte pokyny pro model a jeho životní cyklus uvedenými v jednotlivých úlohách; textové nasazení nedokáže generovat obrázky.

## Konfigurace Azure OpenAI: z portálu

> **Poznámka:** Azure OpenAI Service je nyní součástí [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Prostředky a nasazení se stále zobrazují v Azure Portal, ale každodenní správa modelů (nasazení, testovací prostředí, monitorování) nyní probíhá na portálu Foundry namísto dřívější samostatné aplikace „Azure OpenAI Studio“.

Hodnoty koncového bodu a klíče Azure OpenAI najdete na portálu [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) , takže začněme tam.

1. Přejděte na [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klikněte na možnost **Keys and Endpoint** v nabídce na postranním panelu (vlevo).
1. Klikněte na **Show Keys** – měly by se zobrazit následující údaje: KEY 1, KEY 2 a Endpoint.
1. Hodnotu KEY 1 použijte pro AZURE_OPENAI_API_KEY
1. Hodnotu Endpoint použijte pro AZURE_OPENAI_ENDPOINT

Dále potřebujeme koncové body konkrétních modelů, které jsme nasadili.

1. Klikněte na možnost **Model deployments** v nabídce postranního panelu (vlevo) pro prostředek Azure OpenAI.
1. Na cílové stránce klikněte na **Go to Microsoft Foundry portal** (nebo **Manage Deployments**, podle typu vašeho prostředku)

Tím přejdete na portál Microsoft Foundry, kde najdeme další hodnoty popsané níže.

## Konfigurace Azure OpenAI: z portálu Microsoft Foundry

1. Přejděte na [portál Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ze svého prostředku** podle výše uvedeného popisu.
1. Klikněte na kartu **Deployments** na (postranním panelu vlevo) a zobrazte aktuálně nasazené modely.
1. Pokud požadovaný model není nasazen, použijte možnost **Deploy model** a nasaďte jej z [katalogu modelů](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Budete potřebovat model pro _generování textu_ – použijte **gpt-6-luna**, verze **2026-09-22**, po dokončení výše uvedených kontrol životního cyklu.
1. Budete potřebovat model pro _vkládání textu_ – doporučujeme **text-embedding-3-small**

Nyní aktualizujte proměnné prostředí tak, aby odpovídaly použitému _názvu nasazení_ . Obvykle bude stejný jako název modelu, pokud jste jej výslovně nezměnili. Například můžete mít:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Nezapomeňte po dokončení soubor .env uložit**. Nyní můžete soubor zavřít a vrátit se k pokynům ke spuštění poznámkového bloku.

## Konfigurace OpenAI: z profilu

Klíč OpenAI API najdete ve svém [účtu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Pokud účet nemáte, můžete se zaregistrovat a vytvořit klíč API. Jakmile klíč získáte, můžete jej použít k vyplnění proměnné `OPENAI_API_KEY` v souboru `.env` .

## Konfigurace Hugging Face: z profilu

Token Hugging Face najdete ve svém profilu v části [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nezveřejňujte jej ani nesdílejte. Místo toho vytvořte nový token pro tento projekt a zkopírujte jej do souboru `.env` pod proměnnou `HUGGING_FACE_API_KEY` . _Poznámka:_ Technicky nejde o klíč API, ale používá se k ověřování, proto kvůli jednotnosti zachováváme toto pojmenování.

## Konfigurace Microsoft Foundry Models: z portálu

> **Poznámka:** Microsoft Foundry Models nabízí katalog modelů od více poskytovatelů. Použití nemusí být bezplatné: zkontrolujte fakturaci předplatného, ceny modelů a kvóty. Stávající ukázky kurzu používají standardní sadu SDK OpenAI prostřednictvím koncového bodu prostředku `/openai/v1/` .

1. Přejděte na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) a vytvořte (nebo otevřete) projekt Foundry.
1. Projděte si [katalog modelů](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a nasaďte `gpt-6-luna` verzi `2026-09-22` v podporované oblasti a typu nasazení.
1. Zkopírujte **základní adresu URL prostředku** pro `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, bez `/models` nebo `/api/projects/...`.
1. U ukázky založené na klíči získejte klíč prostředku pouze tehdy, pokud vaše organizace povoluje místní ověřování/pomocí klíče, a nastavte `AZURE_INFERENCE_CREDENTIAL`. Pokud jsou klíče zakázané, použijte níže uvedenou ukázku bez klíče namísto změny nastavení zabezpečení prostředku. Ukázky připojují `/openai/v1/`; každý model stále potřebuje vlastní nasazení a kontrolu kompatibility.

### Lekce 06: generování textu bez klíče

Samostatná ukázka receptu [samostatná ukázka receptu](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podporuje **Microsoft Entra ID**, které používá vaši přihlášenou identitu namísto
uloženého klíče modelu. Díky tomu lze cvičení s receptem používat i u prostředku, kde jsou klíče
zakázané. Jiné `githubmodels-*` ukázky stále vyžadují zdokumentované klíče;
tento přepínač je na ně tiše nepřevede.

Použijte identitu s oprávněním vyvolat model, například roli **Cognitive Services
OpenAI User** v příslušném rozsahu prostředku, a postupujte podle
[příkladu požadavku bez klíče](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
V případě potřeby se přihlaste pomocí `az login` a vyberte své předplatné. Správce
musí vyřešit případný chybějící přístup; tato ukázka nevytváří role, prostředky ani
nasazení.

V ignorovaném souboru úložiště `.env`, nastavte:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

První hodnota určuje ověřování. Druhá je adresa prostředku, nikoli adresa
projektu. Třetí je název **existujícího nasazení**, který se může lišit
od názvu modelu v katalogu. `AZURE_INFERENCE_CREDENTIAL` se v režimu Entra ignoruje.

Vytvořte samostatné prostředí Pythonu pro lekci 06 podle pokynů k místnímu nastavení
a spusťte tyto příkazy z kořenové složky úložiště:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Ukázka používá `AzureCliCredential` a poskytovatele obnovitelných tokenů pro obor
`https://cognitiveservices.azure.com/.default` . Odešle jeden fakturovaný požadavek Responses s omezeným rozpočtem výstupu. Při
použití stávajícího povoleného nastavení založeného na klíči ponechte výchozí hodnotu. Neplatné volby ověřování skončí
výslovnou chybou, místo aby se použila jiná identita.
výslovnou chybou, místo aby se použila jiná identita.

### Lekce 17: nastavení agenta bez klíče

[Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá **koncový bod projektu
nikoli výše uvedenou základní adresu URL prostředku. Vyžaduje Python 3.12+**, nebo (SDK pro .NET 8
SDK), nasazení modelu a identitu Entra s rolí **Foundry User** v předchozím případě
(dřívější **Azure AI User**) v
příslušném rozsahu. Vytváření prostředků a/nasazení vyžaduje další oprávnění.
Postupujte podle [stručného průvodce prostředkem Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Spusťte `az login`, vyberte své předplatné a zkopírujte hodnotu pro lekci 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` v adresáři dané lekce:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Nainstalujte připnuté závislosti lekce, místo abyste přidávali Agent Framework do
prostředí pro celý kurz. Ukázky používají `AzureCliCredential` v Pythonu a
`DefaultAzureCredential` v .NET. U nasazených aplikací výslovně nakonfigurujte spravovanou
identitu. Není potřeba klíč API modelu ani přihlašovací údaj GitHubu.

## Offline / Místní poskytovatelé

Při inferenci v zařízení model zpracovává výzvu ve vašem počítači, nikoli tak, že ji odešle do cloudového prostředku. To může být užitečné při zkoumání malých
jazykových modelů, ale instalace místního běhového prostředí neznamená, že je s ním kompatibilní každá úloha kurzu.
jazykových modelů, ale instalace místního běhového prostředí neznamená, že je s ním kompatibilní každá úloha kurzu.
jazykových modelů, ale instalace místního běhového prostředí neznamená, že je s ním kompatibilní každá úloha kurzu.

Začněte [textovou diagnostikou lekce 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na svém nativním počítači. Foundry Local potřebuje přístup k internetu pro počáteční stažení modelu a poskytovatele provádění. Jeho
rozhraní příkazového řádku [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
jsou stále ve verzi Preview; šestiměsíční období podpory zatím nebylo stanoveno.

| Cíl kurzu | Stav Foundry Local podle tohoto posouzení |
| --- | --- |
| Základní generování textu a jednoduchá výzva | Uložená textová diagnostika Phi úspěšně proběhla přes CLI a Chat Completions OpenAI; jde pouze o volitelnou cestu ve verzi Preview. |
| Porovnání teplot v lekcích 04/06 | Jedna místní odpověď není srovnávacím cvičením ani ověřením kvality modelu. Cloudová cesta vzorkování GPT-6 zůstává samostatná. |
| Vkládání a RAG v lekcích 07/08/15/20 | Místní použití nebylo ověřeno. Zkontrolujte skutečný model pro vkládání a znovu vytvořte všechny uložené vektory; podpora generování textu nestačí. |
| Generování obrázků/a úpravy v lekci 09 | Nebyla ověřena žádná odpovídající místní laboratoř pro generování obrázků. Vstupní obrázek pro model s viděním není totéž co výstupní obrázek. |
| Funkční nástroje a hostovaní agenti v lekcích 11/17 | Místní použití nebylo ověřeno. Příznak v katalogu `supportsToolCalling` nedokazuje, že volání nástrojů funguje. Při tomto posouzení měl příznak `mistral-nemo-12b-instruct-generic-cpu:1` ale Foundry Local vrátil chybu serveru, když požadavek nabízel funkční nástroj. Nebyl úspěšně ověřen žádný místní cyklus nástrojů, hostovaná služba ani správa stavu. |
| SFT v lekci 18 | Místní textová diagnostika tuto možnost nenabízí; nenahrazujte trénování inferencí. |
| Generování pomocí Mistral v lekci 20 | Stažená varianta `mistral-nemo-12b-instruct-generic-cpu:1` varianta (o velikosti přibližně 7 GB) odpověděla na jednu krátkou výzvu a jeden požadavek na překlad do španělštiny. Požadavek na funkční nástroj selhal. Tyto kontroly nepotvrzují vhodnost variant Large/Small pro srovnávací úlohu nebo cvičení RAG. |
| Nástroje Meta/a vidění v lekci 21 | V kontrolovaném místním katalogu nebyla nalezena žádná položka Meta/Llama. Netvrdíme, že Foundry Local představuje náhradu. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je samostatné místní běhové prostředí
popsané v lekci 19. Podpora modelů a životní cyklus vyžadují vlastní
ověření; nejde o automaticky schválenou náhradní možnost pro blokované laboratoře Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->