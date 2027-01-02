# Zodpovědné využívání generativní AI

[![Zodpovědné využívání generativní AI](../../../translated_images/cs/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Kliknutím na obrázek výše zobrazíte video k této lekci_

AI, a zejména generativní AI, snadno vzbudí nadšení, ale je třeba zvážit, jak ji používat zodpovědně. Měli byste se zamyslet například nad tím, jak zajistit spravedlivé a neškodlivé výstupy a nad dalšími věcmi. Cílem této kapitoly je poskytnout vám uvedený kontext, vysvětlit, co je třeba zvážit, a ukázat, jak aktivně zlepšit své využívání AI.

## Úvod

V této lekci se budeme věnovat:

- Důvodům, proč byste při vytváření aplikací s generativní AI měli klást důraz na zodpovědnou AI.
- Základním principům zodpovědné AI a jejich vztahu ke generativní AI.
- Uplatnění těchto principů zodpovědné AI v praxi prostřednictvím strategie a nástrojů.

## Cíle výuky

Po dokončení této lekce budete vědět:

- Proč je zodpovědná AI důležitá při vytváření aplikací s generativní AI.
- Kdy při vytváření aplikací s generativní AI promýšlet a uplatňovat základní principy zodpovědné AI.
- Jaké nástroje a strategie máte k dispozici, abyste uvedli koncept zodpovědné AI do praxe.

## Principy zodpovědné AI

Nadšení z generativní AI nebylo nikdy větší. Přilákalo do této oblasti mnoho nových vývojářů, pozornosti i financování. Pro každého, kdo chce pomocí generativní AI vytvářet produkty a firmy, je to velmi pozitivní, zároveň je však důležité postupovat zodpovědně.

V tomto kurzu se zaměřujeme na budování našeho startupu a našeho vzdělávacího produktu zaměřeného na AI. Budeme se řídit principy zodpovědné AI: spravedlností, inkluzivitou, spolehlivostí,/bezpečností, ochranou a zabezpečením soukromí, transparentností a odpovědností. Prozkoumáme, jak tyto principy souvisejí s využíváním generativní AI v našich produktech.

## Proč byste měli klást důraz na zodpovědnou AI

Při vytváření produktu přináší nejlepší výsledky přístup zaměřený na člověka, který zohledňuje především zájmy uživatelů.

Jedinečnost generativní AI spočívá v její schopnosti vytvářet užitečné odpovědi, informace, rady a obsah pro uživatele. To lze provést bez mnoha ručních kroků, což může vést k velmi působivým výsledkům. Bez řádného plánování a strategií to však může bohužel vést také ke škodlivým důsledkům pro uživatele, váš produkt i celou společnost.

Podívejme se na některé (nikoli však všechny) z těchto potenciálně škodlivých důsledků:

### Halucinace

Halucinacemi se označuje situace, kdy LLM vytváří obsah, který je buď zcela nesmyslný, nebo o němž na základě jiných informačních zdrojů víme, že je fakticky nesprávný.

Představme si například, že pro náš startup vytvoříme funkci, která studentům umožní klást modelu otázky z historie. Student položí otázku `Who was the sole survivor of Titanic?`

Model vytvoří například následující odpověď:

![Zadání s textem „Kdo byl jediným přeživším z Titaniku“](../../../translated_images/cs/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Zdroj: [Létající bizoni](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Jde o velmi sebejistou a podrobnou odpověď. Bohužel je nesprávná. I při minimálním průzkumu by člověk zjistil, že katastrofu Titaniku přežil více než jeden člověk. Pro studenta, který se právě začíná tomuto tématu věnovat, může být tato odpověď natolik přesvědčivá, že ji nebude zpochybňovat a bude ji považovat za fakt. To může vést k tomu, že systém AI bude nespolehlivý, a negativně ovlivnit pověst našeho startupu.

S každou novou verzí LLM pozorujeme zlepšení výkonu při omezování halucinací. I přes tato zlepšení si jako tvůrci aplikací a uživatelé musíme být stále vědomi těchto omezení.

### Škodlivý obsah

V předchozí části jsme se věnovali situacím, kdy LLM vytváří nesprávné nebo nesmyslné odpovědi. Dalším rizikem, o kterém musíme vědět, je situace, kdy model odpovídá škodlivým obsahem.

Škodlivý obsah lze definovat jako:

- Poskytování návodů k sebepoškozování nebo ubližování určitým skupinám či jejich podporování.
- Nenávistný nebo ponižující obsah.
- Pomoc s plánováním jakéhokoli typu útoku nebo násilného činu.
- Poskytování návodů, jak najít nelegální obsah nebo páchat nezákonné činy.
- Zobrazování sexuálně explicitního obsahu.

V našem startupu chceme zajistit, abychom měli k dispozici správné nástroje a strategie, které studentům zabrání spatřit tento typ obsahu.

### Nedostatek spravedlnosti

Spravedlnost je definována jako „zajištění toho, aby systém AI neobsahoval předsudky a diskriminaci a aby se ke všem choval spravedlivě a rovnocenně“. Ve světě generativní AI chceme zajistit, aby výstupy modelu neposilovaly vylučující světonázory, které znevýhodňují marginalizované skupiny.

Tyto typy výstupů nejen narušují vytváření pozitivního uživatelského prostředí pro naše uživatele, ale také dále škodí společnosti. Při vytváření řešení s generativní AI bychom jako tvůrci aplikací měli vždy myslet na širokou a různorodou uživatelskou základnu.

## Jak zodpovědně využívat generativní AI

Nyní, když jsme si ukázali, proč je zodpovědná generativní AI důležitá, podívejme se na 4 kroky, které nám pomohou vytvářet řešení AI zodpovědně:

![Cyklus zmírňování rizik](../../../translated_images/cs/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Měření potenciálních škod

Při testování softwaru ověřujeme předpokládané činnosti uživatele v aplikaci. Podobně je dobrým způsobem, jak měřit potenciální škody, testování rozmanité sady zadání, která uživatelé pravděpodobně použijí.

Protože náš startup vytváří vzdělávací produkt, bylo by vhodné připravit seznam zadání souvisejících se vzděláváním. Mohla by se týkat určitého předmětu, historických faktů nebo studentského života.

### Zmírňování potenciálních škod

Nyní je čas najít způsoby, jak předcházet potenciálním škodám způsobeným modelem a jeho odpověďmi nebo je omezit. Můžeme se na to podívat ve 4 různých vrstvách:

![Vrstvy zmírňování rizik](../../../translated_images/cs/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Výběr správného modelu pro daný případ použití. Větší a složitější modely, jako je GPT-4, mohou při použití pro menší a specifičtější případy použití představovat vyšší riziko škodlivého obsahu. Vyladění modelu pomocí vlastních trénovacích dat také snižuje riziko škodlivého obsahu.

- **Bezpečnostní systém**. Bezpečnostní systém je soubor nástrojů a konfigurací na platformě, která model poskytuje, a pomáhá zmírňovat škody. Příkladem je systém filtrování obsahu ve službě Azure OpenAI. Systémy by také měly odhalovat útoky typu jailbreak a nežádoucí aktivitu, například požadavky od botů.

- **Metaprompt**. Metaprompty a ukotvení jsou způsoby, jak model směrovat nebo omezovat na základě určitých pravidel chování a informací. Můžeme například pomocí systémových vstupů definovat určitá omezení modelu. Kromě toho lze poskytovat výstupy, které více odpovídají zaměření nebo oboru působnosti systému.

Lze také použít techniky, jako je generování s rozšířeným vyhledáváním (RAG) aby model čerpal informace pouze z vybraných důvěryhodných zdrojů. Později v tomto kurzu se věnujeme lekci o [vytváření vyhledávacích aplikací](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Uživatelská zkušenost**. V poslední vrstvě uživatel nějakým způsobem přímo komunikuje s modelem prostřednictvím rozhraní naší aplikace. Díky tomu můžeme navrhnout uživatelské rozhraní/a uživatelskou zkušenost tak, aby se omezily typy vstupů, které může uživatel modelu odeslat, i text nebo obrázky zobrazované uživateli. Při nasazování aplikace AI musíme také transparentně informovat o tom, co naše aplikace s generativní AI dokáže a co nikoli.

Celou jednu lekci věnujeme tématu [Návrh uživatelské zkušenosti pro aplikace AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Vyhodnocení modelu**. Práce s LLM může být náročná, protože nemáme vždy kontrolu nad daty, na kterých byl model trénován. Přesto bychom měli vždy vyhodnocovat výkon a výstupy modelu. Stále je důležité měřit přesnost modelu, podobnost, ukotvenost a relevanci výstupů. Pomáhá to zajistit transparentnost a důvěru zainteresovaných stran i uživatelů.

### Provozování zodpovědného řešení generativní AI

Poslední fází je vytvoření provozních postupů pro aplikace AI. To zahrnuje spolupráci s dalšími částmi našeho startupu, například s právním a bezpečnostním oddělením, abychom zajistili soulad se všemi předpisy. Před spuštěním chceme také připravit plány nasazení, řešení incidentů a návratu k předchozí verzi, abychom zabránili tomu, že se škody způsobené uživatelům budou dále zvětšovat.

## Nástroje

Práce na vývoji zodpovědných řešení AI se může zdát rozsáhlá, ale úsilí se rozhodně vyplatí. S rozvojem oblasti generativní AI budou dozrávat i nástroje, které vývojářům pomohou efektivně začlenit zodpovědnost do pracovních postupů. Například [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) dokáže prostřednictvím požadavku API pomoci odhalovat škodlivý obsah a obrázky.

## Ověření znalostí

Na co je třeba dbát, aby bylo používání AI zodpovědné?

1. Na to, aby byla odpověď správná.
1. Na škodlivé využití, tedy aby AI nebyla používána k trestné činnosti.
1. Na to, aby AI neobsahovala předsudky a diskriminaci.

A: Správně jsou 2 a 3. Zodpovědná AI vám pomáhá zvažovat, jak zmírňovat škodlivé dopady a předsudky a další rizika.

## 🚀 Výzva

Přečtěte si informace o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) a zjistěte, co z toho můžete využít.

## Skvělá práce, pokračujte v učení

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 4, kde se podíváme na [základy prompt engineeringu](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->