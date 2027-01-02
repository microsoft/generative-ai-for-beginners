[![Nyílt forráskódú modellek](../../../translated_images/hu/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Bevezetés

A nyílt forráskódú LLM-ek világa izgalmas és folyamatosan fejlődik. Ez a lecke részletes betekintést nyújt a nyílt forráskódú modellekbe. Ha arra kíváncsi, hogyan viszonyulnak a saját fejlesztésű modellek a nyílt forráskódú modellekhez, tekintse meg az [„Különböző LLM-ek felfedezése és összehasonlítása” című leckét](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)leckét. Ez a lecke a finomhangolás témakörét is érinti, de részletesebb magyarázatot a [„LLM-ek finomhangolása” című leckében talál](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Tanulási célok

- A nyílt forráskódú modellek megismerése
- A nyílt forráskódú modellekkel való munka előnyeinek megértése
- A Hugging Face-en és a Microsoft Foundry modellkatalógusában elérhető nyílt modellek felfedezése

## Mik azok a nyílt forráskódú modellek?

A nyílt forráskódú szoftverek kulcsszerepet játszottak a technológia fejlődésében számos területen. Az Open Source Initiative (OSI) meghatározta a [szoftverekre vonatkozó 10 kritériumot](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) ahhoz, hogy egy szoftvert nyílt forráskódúnak lehessen minősíteni. A forráskódot nyilvánosan, az OSI által jóváhagyott licenc alatt kell közzétenni.

Bár az LLM-ek fejlesztése a szoftverfejlesztéshez hasonló elemeket tartalmaz, a folyamat nem teljesen azonos. Emiatt a közösségben sok vita alakult ki arról, mit jelent a nyílt forráskód az LLM-ek kontextusában. Ahhoz, hogy egy modell megfeleljen a nyílt forráskód hagyományos meghatározásának, az alábbi információknak nyilvánosan elérhetőnek kell lenniük:

- A modell betanításához használt adatkészletek.
- A teljes modell-súlyok a betanítás részeként.
- Az értékelő kód.
- A finomhangolási kód.
- A teljes modell-súlyok és a betanítási mutatók.

Jelenleg csak néhány modell felel meg ezeknek a kritériumoknak. Az [Allen Institute for Artificial Intelligence által létrehozott OLMo modell (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) is ebbe a kategóriába tartozik.

Ebben a leckében a továbbiakban „nyílt modelleknek” nevezzük ezeket a modelleket, mivel az írás időpontjában nem feltétlenül felelnek meg a fenti kritériumoknak.

## A nyílt modellek előnyei

**Nagymértékben testreszabható** - Mivel a nyílt modelleket részletes betanítási információkkal együtt teszik közzé, a kutatók és fejlesztők módosíthatják a modellek belső működését. Ez lehetővé teszi speciális, adott feladatra vagy kutatási területre finomhangolt modellek létrehozását. Ilyen például a kódgenerálás, a matematikai műveletek és a biológia.

**Költség** - E modellek használatának és üzembe helyezésének tokenenkénti költsége alacsonyabb, mint a saját fejlesztésű modelleké. Generatív MI-alkalmazások fejlesztésekor érdemes mérlegelni e modellek teljesítményét és árát az adott felhasználási esetben.

![Modellköltség](../../../translated_images/hu/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Forrás: Artificial Analysis

**Rugalmasság** - A nyílt modellekkel való munka rugalmasságot biztosít: különböző modelleket használhat, vagy akár kombinálhatja is őket. Erre példa a [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) szolgáltatás, ahol a felhasználó közvetlenül a felhasználói felületen választhatja ki a használni kívánt modellt:

![Modell kiválasztása](../../../translated_images/hu/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Különböző nyílt modellek felfedezése

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), amelyet a Meta fejlesztett ki, egy csevegésalapú alkalmazásokra optimalizált nyílt modell. Ez a finomhangolási módszerének köszönhető, amely nagy mennyiségű párbeszédet és emberi visszajelzést használt fel. Ezzel a módszerrel a modell több, az emberi elvárásoknak megfelelő választ ad, ami jobb felhasználói élményt eredményez.

A Llama néhány finomhangolt változata például a [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), amely japán nyelvre specializálódott, valamint a [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), amely az alapmodell továbbfejlesztett változata.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) egy olyan nyílt modell, amely nagy hangsúlyt fektet a magas teljesítményre és hatékonyságra. A szakértők keveréke (Mixture-of-Experts) megközelítést alkalmazza, amely több speciális szakértői modellt egyesít egyetlen rendszerben; a bemenettől függően a rendszer kiválasztja a használni kívánt modelleket. Ez hatékonyabbá teszi a számításokat, mivel az egyes modellek csak azokkal a bemenetekkel foglalkoznak, amelyekre specializálódtak.

A Mistral néhány finomhangolt változata például a [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), amely az orvosi területre összpontosít, valamint az [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), amely matematikai számításokat végez.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) a Technology Innovation Institute által létrehozott LLM (**TII**). A Falcon-40B-t 40 milliárd paraméterrel tanították be, és a mérések szerint kisebb számítási keret mellett is jobban teljesít a GPT-3-nál. Ezt a FlashAttention algoritmusnak és a multiquery attention mechanizmusnak köszönheti, amelyek csökkentik a következtetéskori memóriaigényt. A rövidebb következtetési időnek köszönhetően a Falcon-40B jól használható csevegőalkalmazásokhoz.

A Falcon néhány finomhangolt változata például az [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), egy nyílt modellekre épülő asszisztens, valamint a [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), amely az alapmodellnél nagyobb teljesítményt nyújt.

## Hogyan válasszunk?

Nincs egyetlen helyes válasz arra, hogyan válasszunk nyílt modellt. Jó kiindulópont a Microsoft Foundry modellkatalógusának feladat szerinti szűrője. Ez segít megérteni, milyen típusú feladatokra tanították be a modellt. A Hugging Face emellett LLM-ranglistát is vezet, amely bizonyos mutatók alapján megmutatja a legjobban teljesítő modelleket.

Ha különböző típusú LLM-eket szeretne összehasonlítani, az [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) is nagyszerű forrás:

![Modellminőség](../../../translated_images/hu/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Forrás: Artificial Analysis

Ha egy konkrét felhasználási eseten dolgozik, hasznos lehet olyan finomhangolt változatokat keresni, amelyek ugyanarra a területre összpontosítanak. Az is jó gyakorlat, ha több nyílt modellt kipróbál, és megnézi, hogyan teljesítenek az Ön és a felhasználói elvárásai szerint.

## Következő lépések

A nyílt modellek egyik legjobb tulajdonsága, hogy gyorsan elkezdhet velük dolgozni. Tekintse meg a [Microsoft Foundry modellkatalógusát](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), amely külön Hugging Face-gyűjteményt kínál az itt bemutatott modellekből.

## A tanulás itt nem ér véget, folytassa az utat

A lecke elvégzése után tekintse meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítse a generatív MI-vel kapcsolatos ismereteit!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->