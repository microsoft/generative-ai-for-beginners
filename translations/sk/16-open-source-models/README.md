[![Modely s otvoreným zdrojovým kódom](../../../translated_images/sk/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Úvod

Svet LLM s otvoreným zdrojovým kódom je vzrušujúci a neustále sa vyvíja. Cieľom tejto lekcie je podrobne predstaviť modely s otvoreným zdrojovým kódom. Ak hľadáte informácie o tom, ako si proprietárne modely vedú v porovnaní s modelmi s otvoreným zdrojovým kódom, prejdite na lekciu [„Skúmanie a porovnávanie rôznych LLM“](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Táto lekcia sa bude venovať aj téme dolaďovania, podrobnejšie vysvetlenie však nájdete v lekcii [„Dolaďovanie LLM“](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Ciele vzdelávania

- Porozumieť modelom s otvoreným zdrojovým kódom
- Porozumieť výhodám práce s modelmi s otvoreným zdrojovým kódom
- Preskúmať dostupné otvorené modely na Hugging Face a v katalógu modelov Microsoft Foundry

## Čo sú modely s otvoreným zdrojovým kódom?

Softvér s otvoreným zdrojovým kódom zohral kľúčovú úlohu v rozvoji technológií v rôznych oblastiach. Iniciatíva Open Source (OSI) definovala [10 kritérií pre softvér](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) ktoré musí spĺňať, aby sa klasifikoval ako softvér s otvoreným zdrojovým kódom. Zdrojový kód musí byť verejne dostupný na základe licencie schválenej organizáciou OSI.

Hoci má vývoj LLM podobné prvky ako vývoj softvéru, postup nie je úplne rovnaký. V komunite sa preto veľa diskutuje o definícii otvoreného zdrojového kódu v kontexte LLM. Aby model zodpovedal tradičnej definícii otvoreného zdrojového kódu, mali by byť verejne dostupné tieto informácie:

- Množiny údajov použité na trénovanie modelu.
- Úplné váhy modelu použité pri trénovaní.
- Kód na vyhodnocovanie.
- Kód na dolaďovanie.
- Úplné váhy modelu a metriky trénovania.

V súčasnosti existuje len niekoľko modelov, ktoré spĺňajú tieto kritériá. Model [OLMo vytvorený Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) je jedným z modelov, ktoré do tejto kategórie patria.

V tejto lekcii budeme ďalej hovoriť o „otvorených modeloch“, pretože v čase písania nemusia spĺňať vyššie uvedené kritériá.

## Výhody otvorených modelov

**Vysoká prispôsobiteľnosť** – Keďže sa otvorené modely vydávajú spolu s podrobnými informáciami o trénovaní, výskumníci a vývojári môžu upravovať ich vnútorné fungovanie. Vďaka tomu možno vytvárať vysoko špecializované modely doladené na konkrétnu úlohu alebo oblasť štúdia. Príkladmi sú generovanie kódu, matematické operácie a biológia.

**Náklady** – Cena za token pri používaní a nasadzovaní týchto modelov je nižšia než pri proprietárnych modeloch. Pri tvorbe aplikácií generatívnej AI by ste pri práci s týmito modelmi mali pre svoj konkrétny prípad použitia zvážiť pomer výkonu a ceny.

![Náklady na model](../../../translated_images/sk/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Zdroj: Artificial Analysis

**Flexibilita** – Práca s otvorenými modelmi vám umožňuje flexibilne používať rôzne modely alebo ich kombinovať. Príkladom sú [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) kde si používateľ môže vybrať používaný model priamo v používateľskom rozhraní:

![Vybrať model](../../../translated_images/sk/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Skúmanie rôznych otvorených modelov

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), ktorý vyvinula spoločnosť Meta, je otvorený model optimalizovaný na chatovacie aplikácie. Dosahuje to vďaka metóde dolaďovania, ktorá využívala veľké množstvo dialógov a ľudskú spätnú väzbu. Vďaka tejto metóde model vytvára viac výsledkov zodpovedajúcich ľudským očakávaniam, čo prináša lepší používateľský zážitok.

Medzi príklady doladených verzií modelu Llama patria [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), ktorý sa špecializuje na japončinu, a [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), čo je vylepšená verzia základného modelu.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) je otvorený model, ktorý kladie veľký dôraz na vysoký výkon a efektivitu. Využíva prístup Mixture-of-Experts, ktorý spája skupinu špecializovaných expertných modelov do jedného systému. V závislosti od vstupu sa vyberú modely, ktoré sa použijú. Výpočty sú tak efektívnejšie, pretože modely spracúvajú len vstupy, na ktoré sa špecializujú.

Medzi príklady doladených verzií modelu Mistral patria [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), ktorý sa zameriava na oblasť medicíny, a [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), ktorý vykonáva matematické výpočty.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) je LLM vytvorený inštitútom Technology Innovation Institute (**TII**). Model Falcon-40B bol trénovaný na 40 miliardách parametrov a podľa výsledkov dosahuje lepší výkon než GPT-3 pri nižšom výpočtovom rozpočte. Vďačí za to použitiu algoritmu FlashAttention a viacnásobnej pozornosti na dotazy, ktoré znižujú nároky na pamäť počas inferencie. Vďaka kratšiemu času inferencie je Falcon-40B vhodný na chatovacie aplikácie.

Medzi príklady doladených verzií modelu Falcon patria [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), asistent postavený na otvorených modeloch, a [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), ktorý dosahuje vyšší výkon než základný model.

## Ako si vybrať

Pri výbere otvoreného modelu neexistuje jediná správna odpoveď. Dobrým začiatkom je použiť funkciu filtrovania podľa úloh v katalógu modelov Microsoft Foundry. Pomôže vám zistiť, na aké typy úloh bol model trénovaný. Hugging Face tiež spravuje rebríček LLM, ktorý na základe určitých metrík zobrazuje modely s najlepším výkonom.

Ak chcete porovnať rôzne typy LLM, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) je ďalším skvelým zdrojom:

![Kvalita modelu](../../../translated_images/sk/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Zdroj: Artificial Analysis

Ak pracujete na konkrétnom prípade použitia, môže byť účinné vyhľadať doladené verzie zamerané na rovnakú oblasť. Ďalším dobrým postupom je experimentovať s viacerými otvorenými modelmi a zistiť, ako vyhovujú vašim očakávaniam a očakávaniam vašich používateľov.

## Ďalšie kroky

Najlepšie na otvorených modeloch je, že s nimi môžete začať pracovať pomerne rýchlo. Pozrite si [katalóg modelov Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), ktorý obsahuje špeciálnu kolekciu Hugging Face s modelmi, o ktorých sme tu hovorili.

## Učenie sa tu nekončí, pokračujte v ceste

Po dokončení tejto lekcie si pozrite našu kolekciu [Vzdelávacia kolekcia o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v prehlbovaní svojich znalostí o generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->