# Výber a konfigurácia poskytovateľa LLM 🔑

Zadania **možno** nastaviť aj na prácu s jedným alebo viacerými veľkými jazykovými modelmi (LLM) nasadeniami prostredníctvom podporovaného poskytovateľa služieb, napríklad OpenAI, Azure alebo Hugging Face. Títo poskytovatelia ponúkajú _hostovaný koncový bod_ (API) ku ktorému môžeme programovo pristupovať pomocou správnych prihlasovacích údajov (kľúč alebo token API). V tomto kurze sa venujeme týmto poskytovateľom:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s rôznymi modelmi vrátane základného radu GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pre modely OpenAI so zameraním na pripravenosť na podnikové použitie
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre modely od OpenAI, Meta, Mistral, Cohere, Microsoft a ďalších, s overovaním pomocou Microsoft Entra ID alebo kľúča rozhrania API zdroja, ak to koncový bod podporuje
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pre modely s otvoreným zdrojovým kódom a inferenčný server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) alebo [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) na inferenciu priamo v zariadení po úvodnom stiahnutí, s osobitnou kontrolou podpory/prostredia modelu

**Na tieto cvičenia budete potrebovať vlastné účty**. Zadania sú voliteľné, takže si môžete nastaviť jedného, všetkých alebo žiadneho z poskytovateľov podľa svojich záujmov. Niekoľko odporúčaní k registrácii:

| Registrácia | Cena | Kľúč API | Testovacie prostredie | Poznámky |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cenník](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Podľa projektu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez kódu, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | K dispozícii je viacero modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cenník](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Rýchly úvod do SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Rýchly úvod do Studia](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [O prístup treba požiadať vopred](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cenník](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavenie projektu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Testovacie prostredie Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vyžaduje sa predplatné Azure; skontrolujte poplatky za/nástroje, oprávnenosť na skúšobnú verziu a kvóty modelu |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cenník](https://huggingface.co/pricing) | [Prístupové tokeny](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ponúka obmedzený výber modelov](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Funguje vo vašom zariadení; vyžaduje sa/úložisko na hardvéri | Nevyžaduje sa | [Lokálne CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Ukážková verzia; inferencia offline po stiahnutí, nie je rovnocenná cloudovému API |
| | | | | |

Podľa pokynov nižšie _nakonfigurujte_ toto úložisko na používanie s rôznymi poskytovateľmi. Zadania, ktoré vyžadujú konkrétneho poskytovateľa, budú v názve súboru označené jedným z týchto štítkov:

- `aoai` - vyžaduje koncový bod a kľúč Azure OpenAI
- `oai` - vyžaduje koncový bod a kľúč OpenAI
- `hf` - vyžaduje token Hugging Face
- `githubmodels` - zastaraný prefix názvu súboru; tieto ukážky používajú Microsoft Foundry Models. Väčšina vyžaduje kľúč; samostatný skript receptu Python v lekcii 06 podporuje aj Entra ID.

Môžete nakonfigurovať jedného, žiadneho alebo všetkých poskytovateľov. Súvisiace zadania jednoducho oznámia chybu, ak chýbajú prihlasovacie údaje.

## Prehľad životného cyklu modelov

Pred nasadením skontrolujte, či bude vybraný model dostupný počas celého obdobia, keď ho budete potrebovať. **Označenie za zastaraný** môže novým študentom znemožniť nasadenie modelu, aj keď existujúce nasadenia stále fungujú; **vyradenie** zastaví inferenciu. Tento prehľad bol overený **11. decembra 2026** pre obdobie výučby končiace sa **11. júna 2027**.

Nižšie uvedené možnosti vychádzajú z aktuálne zverejnených informácií, nie zo záruky, že poskytovatelia nevydajú nové oznámenia. Azure a priame OpenAI majú odlišné harmonogramy. Skontrolujte presnú **verziu modelu**, hostovateľskú službu, oblasť a typ nasadenia (spôsob, akým Azure poskytuje a účtuje váš model), namiesto spoliehania sa iba na názov modelu.

| Ukážková cesta | Možnosť alebo existujúce obmedzenie | Výsledok kontroly |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, verzia `2026-09-22` | **Podporované obdobie životného cyklu podľa štandardných pravidiel; obmedzené živé textové kontroly úspešne prešli.** Jeho overené všeobecne dostupné spustenie dňa **22. septembra 2026** spolu s dvanásťmesačnou politikou Azure dáva **dátum označenia za zastaraný odvodený z politiky: 22. septembra 2027**. Samostatne je plánované vyradenie **11. marca 2028**, potvrdené harmonogramom a Models API. Oba dátumy sú po hraničnom dátume kontroly; dátumy životného cyklu nepotvrdzujú platnosť celého praktického cvičenia. Pozrite si nižšie rozsah rýchlej kontroly. |
| Cvičenia s teplotou, lekcie 04/06 | `gpt-6-luna` cez Chat Completions | Nastavte `reasoning_effort="none"` a použite `max_completion_tokens`. Ovládacie prvky vzorkovania zostávajú súčasťou cvičenia; nejde o všeobecné pravidlo pre všetky modely uvažovania. |
| Priamy text OpenAI, Responses API | `gpt-6-luna` | Aktívny a v kontrolovanom harmonograme bez oznámeného vypnutia; to samo osebe **nepotvrdzuje, že počas šiestich mesiacov nedôjde k označeniu za zastaraný**. Priame OpenAI `gpt-5-mini` sa vypne **11. decembra 2026**, na rozdiel od harmonogramu Azure. |
| Vloženia Azure vrátane lekcie 20 | `text-embedding-3-small`, verzia `1` | Momentálne všeobecne dostupné; plánované vyradenie **9. februára 2028** podporuje obdobie inferencie pre predplatné, ktoré nasadí model v čase, keď je to povolené. **Dostupnosť pre nové predplatné počas celého obdobia výučby nebola overená.** Neskorší dátum vyradenia nepredlžuje prístup pre nových zákazníkov. Pre dokumenty a dotazy použite jedno nasadenie a zodpovedajúce rozmery; pri zmene modelu znova vytvorte všetky uložené vektory a indexy. |
| Generovanie obrázkov, lekcia 09 | Python/TypeScript: `gpt-image-2.5-flare` cez Images API v1 | **Blokované pre prísne obdobie životného cyklu; možná je iba offline migrácia.** Harmonogram Azure uvádza verziu `2026-09-09` a dátum vyradenia **9. septembra 2027**, zatiaľ čo referencia API uvádza snímku `2026-09-08`; tieto údaje nie sú zameniteľné. V regionálnom katalógu kontrolovaného zdroja sa nenašla žiadna položka Flare. Priame OpenAI uvádza snímku `gpt-image-2.5-flare-2026-09-08` bez oznámeného vypnutia, no minimálna lehota na oznámenie vyradenia obrazových modelov je iba tri mesiace. Cesta cez súpravu SDK .NET zostáva neoverená. |
| Tréning SFT, lekcia 18 | Existujúce `gpt-4.1-mini` cvičenie | **Blokované.** Samoobslužné dolaďovanie priamo v OpenAI sa skončí **15. decembra 2026**. Azure uvádza, že vyradenie tréningu nenastane skôr než **14. apríla 2027** (pre existujúcich zákazníkov) a vyradenie nasadenia dolaďovaného modelu **14. októbra 2027**; ide o odlišné záruky. Model určený iba na inferenciu nenahrádza SFT. |
| Generovanie Mistral, lekcia 20 | Existujúce cvičenia s Mistral Small/a Large | **Blokované.** `mistral-small-2503` je zastaraný a vyradí sa **15. februára 2027**. `Mistral-Large-3` je v ukážkovej verzii a nemá zverejnený dátum vyradenia. Navrhovaná náhrada Small používa spravovaný výpočtový výkon a nejde o overenú priamu náhradu. |
| Hostovaná inferencia Meta, lekcia 21 | Existujúce ponuky Llama 3.3/4 | **Blokované.** Tieto hostované ponuky sa vyradia **3. februára 2027**. Nahradením Meta iným vydavateľom by sa zmenil cieľ lekcie. |
| Ďalšie príklady z hostovaného katalógu | Rodina Phi-4; vloženia Cohere v3 | **Nie sú alternatívami pre toto obdobie.** Hostované ponuky Phi-4 sa vyradia **17. januára 2027**; Hostované ponuky vložení Cohere v3 sa vyradia **15. februára 2027**. Tieto dátumy sa nevzťahujú na lokálne stiahnuté váhy. |
| Stiahnuté modely/tokenizéry, lekcia 19 a lokálne časti lekcie 20/21 | Lokálne váhy a súbory tokenizéra | Vyradenie hostovanej ponuky **neznamená** vyradenie týchto stiahnutých súborov. Samostatne overte licenciu, hardvér a lokálne prostredie; ich ďalšia dostupnosť na stiahnutie tu nie je potvrdená. |
| Diagnostika Foundry Local, lekcia 19 | CLI `0.14.0`, uložené do vyrovnávacej pamäte `Phi-4-mini-instruct-generic-cpu:5` | Požiadavky CLI a OpenAI SDK na text vrátili neprázdne odpovede. **Schválenie podpory na šesť mesiacov je naďalej zablokované:** CLI/REST API je v ukážkovej verzii a jeho dokumentácia povoľuje zmeny spôsobujúce nekompatibilitu bez upozornenia. Ide o dôkaz dnešnej funkčnosti textovej cesty, nie o prísľub životného cyklu ani overenie celej lekcie. |

Pre porovnanie: Azure `gpt-5-mini` verzia `2025-08-07` je momentálne všeobecne dostupná a má
plánované ukončenie inferencie **13. júla 2027**. Tento dátum je po hraničnom dátume kontroly,
no neurčuje, kedy sa začne označovanie za zastarané pre nových zákazníkov. Priame OpenAI
oznámilo označenie za zastaraný model `gpt-5-mini` / `gpt-5-mini-2025-08-07` dňa **11. júna 2026**
a uvádza vypnutie dňa **11. decembra 2026**. Jeden harmonogram nemožno zamieňať
za druhý. Pre aktívne univerzálne modely OpenAI platí minimálna šesťmesačná lehota na oznámenie
vyradenia, s výnimkami z dôvodu dodržiavania bezpečnostných/požiadaviek; nejde o prísľub
že nebude oznámené žiadne označenie za zastaraný model.

Počiatočná kontrola iba na čítanie nenašla žiadne nasadené modely. Po samostatnom schválení
**prešlo 7 textových a 4 požiadavky na vkladanie** v rámci obmedzených živých kontrol s použitím dočasných nasadení
Azure `gpt-6-luna` a `text-embedding-3-small` . **Rýchla kontrola** je
malý časovo obmedzený test vybraného správania, nie úplné vykonanie lekcie. Obe
dočasné nasadenia boli po testovaní odstránené.

Tieto kontroly otestovali recept v lekcii 06 bez kľúča, vybrané pomocné funkcie lekcie 04
a porovnanie vložení v lekcii 08, ako aj malé testovacie/volania funkčného API chatu.
Nepotvrdzujú **všetky** cesty v rámci ukážky, celé zápisníky, ukážky v TypeScripte
ani celý kurz. Pri kontrolách pomocných funkcií zápisníka sa použil klient Entra ID
poskytnutý testovacím nástrojom, nie bunky nastavenia založené na kľúči. Nastavenia
založené na kľúči zostávajú nekompatibilné so zdrojmi, v ktorých sú kľúče API zakázané, pokiaľ sa osobitne
neupravia. Pri zdieľaní
výsledkov nezverejňujte skutočné údaje o účte, zdroji ani koncovom bode.

Používajte spoločne [harmonogram vyradenia Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [politiku životného cyklu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)a [oznámenia o zastaraní modelov priamo v OpenAI](https://developers.openai.com/api/docs/deprecations) . Štandardná politika Azure začína označovanie za zastaraný model po 12 mesiacoch a vyradenie po 18 mesiacoch, s výnimkami pre jednotlivých vydavateľov. Nevypočítavajte presný dátum označenia za zastaraný z reťazca verzie modelu a nepredpokladajte, že neskorší dátum vyradenia predlžuje prístup pre nových zákazníkov.

V prípade Azure Luna [oficiálne oznámenie o všeobecnej dostupnosti](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) potvrdzuje dátum **22. septembra 2026** nezávisle od reťazca verzie. Po pripočítaní dvanástich mesiacov podľa politiky dostaneme **22. septembra 2027**. . Ide o hranicu odvodenú z politiky, nie o samostatne zverejnený dátum označenia konkrétneho modelu za zastaraný. Plánovaný dátum vyradenia **11. marca 2028** ponechajte oddelený a neprepočítavajte ho. Záväzky podľa štandardnej politiky poskytujú pre túto kontrolu dostatočný podklad na plánovanie; neodstraňujú však regionálne obmedzenia kapacity ani výnimočné vyradenia z bezpečnostných dôvodov.

Azure definuje existujúceho zákazníka na úrovni **predplatného a presnej verzie modelu** : predplatné musí danú verziu nasadiť vopred. Nové predplatné v tom istom tenantovi nezíska prístup automaticky. Je to dôležité pri vkladaniach: nasadenie aktuálne oprávnenej verzie umožňuje pokračovať v jej používaní až do plánovaného vyradenia, ale neurčuje, kedy ju bude môcť prvýkrát nasadiť nové predplatné budúceho študenta.

• **Skontrolujte svoje nasadenie**: Preskúmajte `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` a SKU každého modelu v `deprecationDate` rozhraní [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Mapovanie v úplnej politike životného cyklu pre API](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) výslovne definuje stav `GenerallyAvailable` ako všeobecne dostupný, `Deprecating` ako zastaraný, no naďalej obsluhujúci existujúcich zákazníkov, a `Deprecated` ako vyradený. Posudzujte stav a dátumy spoločne: `deprecation.inference` je hranica ukončenia inferencie, nie začiatok označovania za zastaraný pre nových zákazníkov. Porovnajte ju s aktuálnym harmonogramom a rozlišujte zverejnené dátumy, hranice odvodené z politiky a nevyriešené dátumy.
• **Skontrolujte požiadavku**: Overte [podporu Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametrov uvažovania a vzorkovania](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)a [pokyny na migráciu GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). V našich krátkych príkladoch s obmedzeným počtom tokenov je uvažovanie vypnuté, aby malý rozpočet umožnil zobraziť text. Nenahrádzajte `max_tokens` za `max_output_tokens`.
• **Vyskúšajte malý príklad**: Pred spustením celej lekcie otestujte reprezentatívne výzvy, volania funkcií, vkladania a výstupy obrázkov vo vlastnom nasadení. Lokálne testy syntaxe alebo simulovaných požiadaviek nedokážu potvrdiť dostupnosť služby, kvalitu odpovedí ani náklady. Karta modelu [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) opisuje ho ako cenovo úspornú možnosť; skontrolujte skutočné ceny a kvóty svojho poskytovateľa.
• **Udržujte konfiguráciu v súkromí**: Skutočné kľúče a koncové body ukladajte iba do ignorovaného súboru `.env`. V zdrojovom kóde, snímkach obrazovky a výstupoch zápisníkov zdieľajte zástupné hodnoty. Pred každým spustením kurzu znova skontrolujte dátumy životného cyklu a sledujte oznámenia poskytovateľov.

## Vytvorte `.env` súbor

Predpokladáme, že ste si už prečítali vyššie uvedené pokyny, zaregistrovali sa u príslušného poskytovateľa a získali potrebné overovacie údaje (API_KEY alebo token). V prípade Azure OpenAI predpokladáme aj to, že máte platné nasadenie služby Azure OpenAI (koncový bod) s nasadeným aspoň jedným modelom GPT na dokončovanie chatu.

Ďalším krokom je nastaviť **premenné lokálneho prostredia** takto:

1. V koreňovom priečinku vyhľadajte súbor `.env.copy` ktorý by mal mať takýto obsah:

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

2. Skopírujte tento súbor do `.env` pomocou nasledujúceho príkazu. Tento súbor je _vylúčený z Gitu_, aby boli tajné údaje v bezpečí.

   ```bash
   cp .env.copy .env
   ```

3. Vyplňte hodnoty (nahraďte zástupné symboly na pravej strane súboru `=`) podľa opisu v nasledujúcej časti.

4. (Možnosť) Ak používate GitHub Codespaces, môžete uložiť premenné prostredia ako _tajné údaje Codespaces_ priradené k tomuto úložisku. V takom prípade nemusíte nastavovať lokálny súbor .env. **Upozorňujeme však, že táto možnosť funguje iba vtedy, ak používate GitHub Codespaces.** Ak namiesto toho používate Docker Desktop, stále budete musieť nastaviť súbor .env.

## Vyplnenie súboru `.env` súboru

Rýchlo sa pozrime na názvy premenných, aby sme pochopili, čo označujú:

| Premenná  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Toto je prístupový token používateľa, ktorý ste nastavili vo svojom profile |
| OPENAI_API_KEY | Toto je autorizačný kľúč na používanie služby pre koncové body iné než Azure OpenAI |
| OPENAI_IMAGE_MODEL | Voliteľné prepísanie snímky obrázka pre priamy skript OpenAI; jeho životný cyklus si overte osobitne od Azure |
| AZURE_OPENAI_API_KEY | Toto je autorizačný kľúč na používanie tejto služby |
| AZURE_OPENAI_ENDPOINT | Toto je nasadený koncový bod prostriedku Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Toto je koncový bod nasadenia modelu na _generovanie textu_ modelu |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Toto je koncový bod nasadenia modelu na _vytváranie textových vektorových reprezentácií_ modelu |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Toto je samostatný názov nasadenia na _generovanie obrázkov_ používaný v lekcii 09 |
| AZURE_INFERENCE_ENDPOINT | Toto je základný koncový bod vášho prostriedku Microsoft Foundry (napr. `https://<resource-name>.services.ai.azure.com`), používaný pre modely Microsoft Foundry. Ukážky k nemu pripájajú `/openai/v1/` k nemu |
| AZURE_INFERENCE_CREDENTIAL | Kľúč rozhrania API prostriedku pre ukážky Microsoft Foundry využívajúce kľúč, iba ak sú povolené |
| AZURE_INFERENCE_AUTH | Tento voliteľný prepínač číta iba samostatná ukážka Pythonu v lekcii 06: `key` (predvolené) alebo `entra`. Nemá vplyv na ostatné poznámkové bloky ani aplikácie. |
| AZURE_INFERENCE_CHAT_MODEL | Názov nasadenia pre cvičenia s teplotou a samostatný receptový skript lekcie 06, ktorý používa `gpt-6-luna` s vypnutým uvažovaním |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Názov nasadenia pre vektorové reprezentácie v lekcii 20; pre dokumenty aj dopyty použite rovnaký model |
| | |

Poznámka: Premenné nasadenia Azure OpenAI oddeľujú modely textu, vektorových reprezentácií a obrázkov. Pri ich nastavovaní postupujte podľa pokynov pre model a jeho životný cyklus v jednotlivých zadaniach; nasadenie textového modelu nedokáže generovať obrázky.

## Konfigurácia Azure OpenAI: cez portál

> **Poznámka:** Služba Azure OpenAI je teraz súčasťou [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Prostriedky a nasadenia sa naďalej zobrazujú v Azure Portal, no každodenná správa modelov (nasadenia, testovacie prostredie, monitorovanie) teraz prebieha na portáli Foundry namiesto starého samostatného prostredia „Azure OpenAI Studio“.

Hodnoty koncového bodu a kľúča Azure OpenAI nájdete v [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) takže začnime tam.

1. Prejdite na [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite na možnosť **Kľúče a koncový bod** na bočnom paneli (vľavo).
1. Kliknite na **Zobraziť kľúče** – mali by ste vidieť nasledujúce položky: KEY 1, KEY 2 a Endpoint.
1. Hodnotu KEY 1 použite pre AZURE_OPENAI_API_KEY
1. Hodnotu Endpoint použite pre AZURE_OPENAI_ENDPOINT

Ďalej potrebujeme koncové body pre konkrétne nasadené modely.

1. Kliknite na možnosť **Nasadenia modelov** na bočnom paneli (vľavej ponuke) prostriedku Azure OpenAI.
1. Na cieľovej stránke kliknite na **Prejsť na portál Microsoft Foundry** (alebo **Spravovať nasadenia**, v závislosti od typu prostriedku)

Tým sa otvorí portál Microsoft Foundry, kde nájdeme ostatné hodnoty podľa opisu nižšie.

## Konfigurácia Azure OpenAI: cez portál Microsoft Foundry

1. Prejdite na [portál Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **zo svojho prostriedku** podľa vyššie uvedeného opisu.
1. Kliknutím na kartu **Nasadenia** na (ľavom bočnom paneli) zobrazíte aktuálne nasadené modely.
1. Ak požadovaný model nie je nasadený, použite možnosť **Nasadiť model** a nasaďte ho z [katalógu modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Budete potrebovať model na _generovanie textu_ – po dokončení vyššie uvedených kontrol životného cyklu použite **gpt-6-luna**, vo verzii **2026-09-22**, .
1. Budete potrebovať model na _vytváranie textových vektorových reprezentácií_ – odporúčame **text-embedding-3-small**

Teraz aktualizujte premenné prostredia tak, aby zodpovedali použitému _názvu nasadenia_ . Zvyčajne bude rovnaký ako názov modelu, ak ste ho výslovne nezmenili. Napríklad môžete mať:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Po dokončení nezabudnite súbor .env uložiť**. Teraz môžete súbor zavrieť a vrátiť sa k pokynom na spustenie poznámkového bloku.

## Konfigurácia OpenAI: cez profil

Kľúč API OpenAI nájdete vo svojom [účte OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ak ho nemáte, môžete si vytvoriť účet a vygenerovať kľúč API. Keď už kľúč máte, môžete ho použiť na vyplnenie premennej `OPENAI_API_KEY` v súbore `.env` .

## Konfigurácia Hugging Face: cez profil

Token Hugging Face nájdete vo svojom profile v časti [Prístupové tokeny](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nezverejňujte ho ani ho s nikým nezdieľajte. Namiesto toho vytvorte nový token pre tento projekt a skopírujte ho do `.env` súboru do premennej `HUGGING_FACE_API_KEY` . _Poznámka:_ Technicky nejde o kľúč API, ale používa sa na overovanie, preto kvôli jednotnosti zachovávame toto pomenovanie.

## Konfigurácia modelov Microsoft Foundry: cez portál

> **Poznámka:** Microsoft Foundry Models ponúka katalóg modelov od viacerých poskytovateľov. Používanie nemusí byť bezplatné: skontrolujte fakturáciu predplatného, ceny modelov a kvóty. Existujúce ukážky kurzu používajú štandardnú súpravu OpenAI SDK cez koncový bod `/openai/v1/` prostriedku.

1. Prejdite na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) a vytvorte (alebo otvorte) projekt Foundry.
1. Prezrite si [katalóg modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a nasaďte `gpt-6-luna` verziu `2026-09-22` v podporovanej oblasti a type nasadenia.
1. Skopírujte **základnú adresu URL prostriedku** pre `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, bez `/models` alebo `/api/projects/...`.
1. V ukážke s použitím kľúča získajte kľúč prostriedku iba vtedy, ak vaša organizácia povoľuje lokálne overovanie/pomocou kľúča, a nastavte `AZURE_INFERENCE_CREDENTIAL`. Ak sú kľúče vypnuté, namiesto zmeny nastavení zabezpečenia prostriedku použite nižšie uvedenú ukážku bez kľúča. Ukážky pripájajú `/openai/v1/`; každý model stále potrebuje vlastné nasadenie a kontrolu kompatibility.

### Lekcia 06: generovanie textu bez kľúča

Samostatná [ukážka receptu](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podporuje **Microsoft Entra ID**, ktoré používa vašu prihlásenú identitu namiesto
uloženého kľúča modelu. Vďaka tomu možno pokračovať v cvičení s receptom aj pri prostriedku, v ktorom sú kľúče
vypnuté. Ostatné `githubmodels-*` ukážky stále vyžadujú zdokumentované kľúče;
tento prepínač ich potichu nenahrádza.

Použite identitu s povolením vyvolať model, napríklad rolu **Cognitive Services
OpenAI User** na príslušnej úrovni prostriedku a postupujte podľa
[príkladu požiadavky bez kľúča](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
V prípade potreby sa prihláste pomocou `az login` a potom vyberte svoje predplatné. Správca
musí vyriešiť prípadný nedostatok prístupu; táto ukážka nevytvára roly, prostriedky ani
nasadenia.

V súbore vylúčenom z Gitu v úložisku `.env`, nastavte:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Prvá hodnota vyberá spôsob overovania. Druhá je adresa prostriedku, nie
adresa projektu. Tretia je názov **existujúceho nasadenia**, ktorý sa môže líšiť
od názvu modelu v katalógu. `AZURE_INFERENCE_CREDENTIAL` V režime Entra sa ignoruje.

Vytvorte samostatné prostredie Pythonu pre lekciu 06 podľa pokynov na lokálne nastavenie
a potom spustite tieto príkazy z koreňového priečinka úložiska:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Ukážka používa `AzureCliCredential` a obnoviteľného poskytovateľa tokenov pre rozsah
`https://cognitiveservices.azure.com/.default` . Vykoná jednu spoplatnenú požiadavku
Responses s obmedzeným rozpočtom výstupu. Ak používate existujúce povolené nastavenie s kľúčom, ponechajte predvolenú možnosť. Nesprávne voľby overovania spôsobia
explicitnú chybu namiesto prechodu na inú identitu.
Lekcia 17: nastavenie agenta bez kľúča

### Lekcia 17

[Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa **koncový bod
projektu**, , nie vyššie uvedenú základnú adresu URL prostriedku. Vyžaduje Python 3.12+ (alebo
SDK .NET 8), nasadenie modelu a identitu Entra s rolou **Foundry User** rolou
(predtým **Azure AI User**) na
príslušnej úrovni. Vytvorenie prostriedku/a nasadenia vyžaduje ďalšie povolenia.
Postupujte podľa [stručného sprievodcu prostriedkom Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Spustite `az login`, vyberte svoje predplatné a skopírujte hodnotu
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) lekcie 17 do `.env` v priečinku tejto lekcie:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Nainštalujte pripnuté závislosti danej lekcie namiesto pridania Agent Framework do
prostredia pre celý kurz. Ukážky používajú `AzureCliCredential` v Pythone a
`DefaultAzureCredential` v .NET. V nasadených aplikáciách výslovne nakonfigurujte spravovanú
identitu. Nie je potrebný kľúč API modelu ani poverenie GitHubu.

## Offline / Lokálni poskytovatelia

Lokálna inferencia znamená, že model spracúva výzvu vo vašom počítači
namiesto jej odoslania do cloudového prostriedku. Môže to byť užitočné pri skúmaní menších
jazykových modelov, no inštalácia lokálneho prostredia neznamená, že je s ním kompatibilné každé zadanie
v kurze.

Začnite s [textovou diagnostikou lekcie 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na svojom natívnom počítači. Foundry Local potrebuje prístup na internet na prvotné stiahnutie modelov a
poskytovateľov vykonávania. Jeho [rozhranie CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
a [rozhranie REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sú stále vo verzii Preview; šesťmesačné obdobie podpory zatiaľ nebolo stanovené.

| Cieľ kurzu | Stav Foundry Local podľa tejto kontroly |
| --- | --- |
| Základné generovanie textu a jednoduchá výzva | Diagnostika textu vo vyrovnávacej pamäti Phi úspešne prešla cez CLI a OpenAI Chat Completions; ide len o voliteľnú cestu vo verzii Preview. |
| Porovnávanie teploty v lekciách 04/06 | Jedna lokálna odpoveď nie je porovnávacím cvičením ani overením kvality modelu. Cloudová cesta vzorkovania GPT-6 zostáva samostatná. |
| Vektorové reprezentácie a RAG v lekciách 07/08/15/20 | Lokálne neoverené. Skontrolujte skutočný model na tvorbu vektorových reprezentácií a znova vygenerujte všetky uložené vektory; podpora generovania textu nestačí. |
| Generovanie obrázkov/a ich úprava v lekcii 09 | Nebol overený žiadny porovnateľný lokálny laboratórny postup generovania obrázkov. Vstup obrázka do modelu so schopnosťou spracúvať obraz nie je generovanie obrázka. |
| Nástroje funkcií a hostovaní agenti v lekciách 11/17 | Lokálne neoverené. Príznak v katalógu `supportsToolCalling` nedokazuje, že volania nástrojov fungujú. Pri tejto kontrole mal príznak, `mistral-nemo-12b-instruct-generic-cpu:1` ale Foundry Local vrátil chybu servera, keď požiadavka ponúkala nástroj funkcie. Neprešiel žiadny test lokálneho cyklu používania nástrojov, hostovanej služby ani správy stavu. |
| SFT v lekcii 18 | Nie je súčasťou lokálnej diagnostiky textu; nenahrádzajte tréning inferenciou. |
| Generovanie pomocou Mistral v lekcii 20 | Stiahnutý variant `mistral-nemo-12b-instruct-generic-cpu:1` variant (s veľkosťou približne 7 GB) odpovedal na jednu krátku výzvu a jeden preklad do španielčiny. Požiadavka na nástroj funkcie zlyhala. Tieto kontroly nepotvrdzujú, že porovnávacie cvičenie Large/Small alebo cvičenie RAG možno certifikovať. |
| Nástroje Meta/a spracovanie obrazu v lekcii 21 | V kontrolovanom lokálnom katalógu sa nenašla žiadna položka Meta/Llama. Netvrdíme, že existuje náhrada vo Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je samostatné lokálne
prostredie, o ktorom sa hovorí v lekcii 19. Podpora modelov a ich životný cyklus si vyžadujú vlastné
kontroly; nejde o automaticky schválenú náhradnú možnosť pre zablokované laboratórne cvičenia Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->