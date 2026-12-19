[![Modely s otevřeným zdrojovým kódem](../../../translated_images/cs/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Úvod

Svět otevřených LLM je vzrušující a neustále se vyvíjí. Tato lekce nabízí podrobný pohled na modely s otevřeným zdrojovým kódem. Pokud hledáte informace o tom, jak si proprietární modely stojí ve srovnání s modely s otevřeným zdrojovým kódem, přejděte na lekci [„Zkoumání a porovnávání různých LLM“](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Tato lekce se věnuje také dolaďování, podrobnější vysvětlení však najdete v lekci [„Dolaďování LLM“](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Cíle výuky

- Porozumět modelům s otevřeným zdrojovým kódem
- Porozumět výhodám práce s modely s otevřeným zdrojovým kódem
- Prozkoumat dostupné otevřené modely na Hugging Face a v katalogu modelů Microsoft Foundry

## Co jsou modely s otevřeným zdrojovým kódem?

Software s otevřeným zdrojovým kódem sehrál zásadní roli v rozvoji technologií v různých oblastech. Iniciativa Open Source (OSI) definovala [10 kritérií pro software](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) který má být klasifikován jako software s otevřeným zdrojovým kódem. Zdrojový kód musí být veřejně sdílen pod licencí schválenou organizací OSI.

Vývoj LLM má sice podobné prvky jako vývoj softwaru, ale postup není úplně stejný. To v komunitě vyvolalo rozsáhlou diskusi o definici otevřeného zdrojového kódu v kontextu LLM. Aby model odpovídal tradiční definici otevřeného zdrojového kódu, měly by být veřejně dostupné tyto informace:

- Datové sady použité k trénování modelu.
- Kompletní váhy modelu v rámci trénování.
- Kód pro vyhodnocování.
- Kód pro dolaďování.
- Kompletní váhy modelu a metriky trénování.

V současnosti těmto kritériím odpovídá jen několik modelů. Jedním z nich je model [OLMo vytvořený Allenovým institutem pro umělou inteligenci (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) .

V této lekci budeme dále používat označení „otevřené modely“, protože v době vzniku textu nemusejí splňovat výše uvedená kritéria.

## Výhody otevřených modelů

**Vysoce přizpůsobitelné** – Protože jsou otevřené modely vydávány spolu s podrobnými informacemi o trénování, mohou výzkumníci a vývojáři upravovat jejich vnitřní fungování. Díky tomu lze vytvářet vysoce specializované modely dolaďované pro konkrétní úkol nebo oblast studia. Příkladem je generování kódu, matematické operace nebo biologie.

**Cena** – Cena za token při používání a nasazování těchto modelů je nižší než u proprietárních modelů. Při vytváření aplikací generativní AI je vhodné při práci s těmito modely pro váš konkrétní případ použití zvážit poměr výkonu a ceny.

![Cena modelu](../../../translated_images/cs/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Zdroj: Artificial Analysis

**Flexibilita** – Práce s otevřenými modely vám umožňuje flexibilně používat různé modely nebo je kombinovat. Příkladem jsou [asistenti HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) , kde si uživatel může přímo v uživatelském rozhraní vybrat používaný model:

![Výběr modelu](../../../translated_images/cs/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Představení různých otevřených modelů

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), vyvinutý společností Meta, je otevřený model optimalizovaný pro chatovací aplikace. Je to díky metodě dolaďování, která zahrnovala velké množství dialogů a lidské zpětné vazby. Díky této metodě model vytváří více výstupů odpovídajících lidským očekáváním, což přispívá k lepšímu uživatelskému prostředí.

Mezi příklady doladěných verzí modelu Llama patří [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), který se specializuje na japonštinu, a [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), což je vylepšená verze základního modelu.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) je otevřený model se silným zaměřením na vysoký výkon a efektivitu. Využívá přístup Mixture-of-Experts, který kombinuje skupinu specializovaných expertních modelů do jednoho systému. Podle vstupu se v něm vybírají konkrétní modely. Výpočty jsou tak efektivnější, protože se modely zabývají pouze vstupy, na které se specializují.

Mezi příklady doladěných verzí modelu Mistral patří [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), který se zaměřuje na oblast medicíny, a [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), který provádí matematické výpočty.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) je LLM vytvořený institutem Technology Innovation Institute (**TII**). Model Falcon-40B byl natrénován na 40 miliardách parametrů a ukázalo se, že při nižším výpočetním rozpočtu dosahuje lepších výsledků než GPT-3. Je to díky využití algoritmu FlashAttention a pozornosti multiquery, které snižují nároky na paměť při inferenci. Díky kratší době inference se Falcon-40B hodí pro chatovací aplikace.

Mezi příklady doladěných verzí modelu Falcon patří [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), asistent postavený na otevřených modelech, a [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), který nabízí vyšší výkon než základní model.

## Jak vybrat

Na výběr otevřeného modelu neexistuje jediná správná odpověď. Dobrým začátkem je využít funkci filtrování podle úlohy v katalogu modelů Microsoft Foundry. Pomůže vám zjistit, pro jaké typy úloh byl model natrénován. Hugging Face také spravuje žebříček LLM, který ukazuje nejvýkonnější modely na základě určitých metrik.

Pokud chcete porovnat různé typy LLM, skvělým zdrojem je také [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) :

![Kvalita modelu](../../../translated_images/cs/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Zdroj: Artificial Analysis

Pokud pracujete na konkrétním případu použití, může být efektivní vyhledat doladěné verze zaměřené na stejnou oblast. Dalším dobrým postupem je vyzkoušet několik otevřených modelů a zjistit, jak odpovídají vašim očekáváním a očekáváním vašich uživatelů

## Další kroky

Nejlepší na otevřených modelech je, že s nimi můžete začít pracovat poměrně rychle. Podívejte se do [katalogu modelů Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), který obsahuje samostatnou kolekci Hugging Face s modely, o nichž jsme zde hovořili.

## Učení zde nekončí, pokračujte ve své cestě

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále si rozšiřujte znalosti o generativní AI.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->