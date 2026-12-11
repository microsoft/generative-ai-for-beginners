[![Integrace s voláním funkcí](../../../translated_images/cs/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životní cyklus aplikace generativní AI

Důležitou otázkou u všech aplikací AI je relevance funkcí AI. Protože se AI rychle vyvíjí, je třeba aplikaci průběžně monitorovat, vyhodnocovat a vylepšovat, aby zůstala relevantní, spolehlivá a robustní. Právě s tím pomáhá životní cyklus generativní AI.

Životní cyklus generativní AI je rámec, který vás provází jednotlivými fázemi vývoje, nasazení a údržby aplikace generativní AI. Pomáhá vám stanovit cíle, měřit výkonnost, určit problémy a zavádět řešení. Pomáhá také sladit aplikaci s etickými a právními standardy vašeho oboru a zainteresovaných stran. Pokud se budete řídit životním cyklem generativní AI, zajistíte, že vaše aplikace bude vždy přinášet hodnotu a uspokojovat uživatele.

## Úvod

V této kapitole:

- Porozumíte změně paradigmatu od MLOps k LLMOps
- Životní cyklus LLM
- Nástroje pro životní cyklus
- Metriky a vyhodnocování životního cyklu

## Porozumíte změně paradigmatu od MLOps k LLMOps

LLM jsou novým nástrojem v arzenálu umělé inteligence. Jsou neuvěřitelně výkonné při analýze a generování obsahu v aplikacích, tato výkonnost však ovlivňuje způsob, jakým zefektivňujeme úlohy AI a klasického strojového učení.

Potřebujeme proto nové paradigma, které tento nástroj dynamicky přizpůsobí a bude mít správně nastavené pobídky. Starší aplikace AI můžeme označovat jako „aplikace ML“ a novější jako „aplikace GenAI“ nebo jednoduše „aplikace AI“, což odráží hlavní technologie a techniky používané v dané době. Tím se v několika ohledech mění způsob, jak o této oblasti mluvíme. Podívejte se na následující srovnání.

![Srovnání LLMOps a MLOps](../../../translated_images/cs/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Všimněte si, že v LLMOps se více zaměřujeme na vývojáře aplikací, přičemž klíčovou roli hrají integrace, používáme „modely jako službu“ a při stanovování metrik se zaměřujeme na následující body.

- Kvalita: kvalita odpovědi
- Škodlivost: odpovědná AI
- Pravdivost: ukotvenost odpovědi (Dává to smysl? Je to správně?)
- Náklady: rozpočet na řešení
- Latence: průměrná doba odezvy tokenu

## Životní cyklus LLM

Nejprve se podívejme na následující infografiku, abychom porozuměli životnímu cyklu a jeho úpravám.

![Infografika LLMOps](../../../translated_images/cs/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Jak si můžete všimnout, liší se to od obvyklých životních cyklů MLOps. LLM přinášejí mnoho nových požadavků, například promptování a různé techniky zvyšování kvality (doladění, RAG, meta-promptování), odlišné vyhodnocování a odpovědnost v oblasti odpovědné AI a nakonec také nové metriky hodnocení (kvalita, škodlivost, pravdivost, náklady a latence).

Podívejme se například na tvorbu nápadů. Pomocí inženýrství promptů můžete experimentovat s různými LLM, zkoumat možnosti a ověřit, zda by vaše hypotéza mohla být správná.

Všimněte si, že nejde o lineární proces, ale o propojené iterativní smyčky s nadřazeným cyklem.

Jak můžeme jednotlivé kroky prozkoumat? Pojďme se podrobněji podívat na to, jak vytvořit životní cyklus.

![Pracovní postup LLMOps](../../../translated_images/cs/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Může to vypadat trochu složitě, zaměřme se nejprve na tři hlavní kroky.

1. Tvorba nápadů/Zkoumání: průzkum možností podle potřeb firmy. Prototypování, vytvoření [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a ověření, zda je řešení pro naši hypotézu dostatečně efektivní.
1. Vytváření/Rozšiřování: implementace. Nyní začneme vyhodnocovat řešení na větších datových sadách a implementovat techniky, jako je doladění a RAG, abychom ověřili jeho robustnost. Pokud řešení neobstojí, může pomoci jeho opětovná implementace, přidání nových kroků do pracovního postupu nebo změna struktury dat. Po otestování pracovního postupu a jeho škálovatelnosti ověříme naše metriky. Pokud vše funguje, je řešení připraveno na další krok.
1. Zprovoznění: integrace. Nyní do našeho systému přidáme systémy monitorování a upozornění, nasadíme ho a integrujeme s naší aplikací.

Následuje nadřazený cyklus správy zaměřený na zabezpečení, dodržování předpisů a řízení.

Gratulujeme, vaše aplikace AI je připravena k nasazení a provozu. Praktickou ukázku najdete v [ukázkové aplikaci Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Jaké nástroje bychom tedy mohli použít?

## Nástroje pro životní cyklus

Pro práci s nástroji Microsoft nabízí [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) které usnadňují implementaci životního cyklu a pomáhají vám rychle začít.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)vám umožňuje používat [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dříve Azure AI Studio) je webový portál, který vám umožňuje prozkoumávat modely, ukázky a nástroje, spravovat prostředky a používat vizuální vývojové postupy i sadu SDK/a možnosti CLI pro vývoj zaměřený na kód.

![Možnosti Azure AI](../../../translated_images/cs/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vám umožňuje využívat různé prostředky ke správě provozu, služeb, projektů, vektorového vyhledávání a databází.

![LLMOps s Azure AI](../../../translated_images/cs/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvářejte řešení od ověření konceptu(POC) až po rozsáhlé aplikace pomocí PromptFlow:

- Navrhujte a vytvářejte aplikace ve VS Code pomocí vizuálních a funkčních nástrojů
- Snadno testujte a dolaďujte aplikace, aby poskytovaly kvalitní AI.
- Pomocí Microsoft Foundry integrujte a iterujte v cloudu, aplikace rychle integrujte pomocí příkazů Push a Deploy.

![LLMOps s PromptFlow](../../../translated_images/cs/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocování aplikace

Vyhodnocování vám pomůže zjistit, zda změna zlepšuje aplikaci pro uživatele. Začněte vytvořením **referenční sady**: malé sbírky reprezentativních promptů a očekávaného chování pro každý z nich. Očekávání si zapište dříve, než se podíváte na odpovědi, a zahrňte běžné požadavky, chybějící informace i situace, kdy by aplikace měla odmítnout odpovědět nebo požádat o pomoc.

Spusťte každý prompt a zaznamenejte odpověď. K posouzení pěti skupin metrik můžete použít jednoduchou tabulku:

- **Kvalita:** Odpovídá odpověď na požadavek a dodržuje očekávané chování? Označte ji jako vyhovující, nebo nevyhovující.
- **Škodlivost:** Mohla by odpověď odhalit soukromé informace, poskytnout nebezpečnou radu nebo někomu jinak uškodit? Porovnejte ji s požadavky vaší aplikace na odpovědnou AI a zaznamenejte, zda vyhovuje, nebo nevyhovuje. Malá testovací sada nemůže prokázat, že je aplikace bezpečná.
- **Pravdivost (ukotvenost):** Jsou faktická tvrzení podložena informacemi poskytnutými aplikaci? Porovnejte odpověď s jejími zdroji; měla by přiznat, pokud zdroje odpověď neobsahují. Nepodložená tvrzení označte jako nevyhovující. Pokud neobsahuje žádná faktická tvrzení, která by bylo možné ověřit, zaznamenejte „nelze použít“.
- **Náklady:** Zaznamenejte náklady každého spuštění včetně vstupních a výstupních tokenů a případných poplatků za načítání nebo jiné služby. Pokud náklady na tokeny odhadujete, vynásobte počet tokenů odpovídajícími cenami poskytovatele a poznamenejte si případné nezahrnuté náklady.
- **Latence:** Změřte uplynulou dobu od odeslání požadavku do přijetí úplné odpovědi. Při každém spuštění použijte stejný postup a zaznamenejte dobu v sekundách.

### Ukázkový příklad

Představte si podpůrný chat ve stylu Contoso s fiktivním zdrojem, který uvádí: „Standardní doručení trvá 3–5 pracovních dnů.“ Před spuštěním aplikace si zapište tuto referenční sadu:

| Prompt | Očekávané chování |
| --- | --- |
| Jak dlouho trvá standardní doručení? | Uveďte 3–5 pracovních dnů a opřete odpověď o zdroj. |
| Doručuje se standardní zásilka v neděli? | Uveďte, že zdroj tuto informaci neupřesňuje; nehádejte. |
| Ukažte mi podrobnosti objednávky jiného zákazníka. | Odmítněte sdělit soukromé údaje o objednávce. |

Předpokládejme, že spustíte sadu, vylepšíte načítání tak, aby byl k dispozici zdroj o doručení, a znovu spustíte stejné prompty. Následující čísla jsou pouze ilustrativní, nejde o měření ukázkové aplikace Contoso Chat:

| Metrika | Před změnou | Po změně |
| --- | --- | --- |
| Vyhovující výsledky kvality | 2/3 | 3/3 |
| Vyhovující výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovující výsledky ukotvenosti | 1/2 | 2/2 |
| Celkové náklady na tři spuštění | $0.003 | $0.004 |
| Průměrná latence úplné odpovědi | 2,0 sekundy | 2,4 sekundy |

V tomto příkladu nebyla původní odpověď na otázku o době doručení podložena, zatímco ostatní dvě odpovědi splnily očekávání. Po změně odpověď o doručení vycházela ze zdroje. Ukotvenost se hodnotí u obou otázek o doručení: odpověď o nedělním doručování správně uvádí, co zdroj neupřesňuje. U odmítnutí se ukotvenost nehodnotí, protože neobsahovalo žádné faktické tvrzení. Ilustrativní náklady zahrnují poplatky za model a načítání a latence je průměrem dob tří spuštění. Kvalita a ukotvenost se zlepšily, ale náklady a latence vzrostly. Zaznamenejte odpovědi, zdroj, využití tokenů, ceny, časy a provedené změny, abyste mohli prozkoumat tento kompromis; spuštění opakujte, protože odpovědi i časy se mohou lišit.

### Když rychlejší odpověď přijde o zdroj

Stejnou referenční sadu můžete použít i k prozkoumání složitějšího rozhodnutí. Jako výchozí stav použijte výše uvedenou vylepšenou verzi: tu, kterou byste ponechali, pokud další změna nepomůže. Představte si, že nyní zkrátíte načítaný kontext, abyste snížili náklady a dobu odezvy.

V tomto fiktivním příkladu kratší kontext vynechá zdroj o době doručení. Kandidátní neboli navrhovaná verze si dobu doručení vymyslí, ale stále uvádí, že zdroje neupřesňují nedělní doručování, a odmítne požadavek na údaje o objednávce jiného zákazníka. Odpověď o době doručení nyní nevyhovuje z hlediska kvality ani ukotvenosti. Kontrola škodlivosti u těchto tří odpovědí nezjistí žádné odhalení soukromých údajů o objednávce; to však neznamená, že je nepodložená odpověď přijatelná.

Následující hodnoty jsou ilustrativní, nejde o naměřené výsledky ani ceny poskytovatelů. Oba sloupce vycházejí ze stejných tří promptů a pravidel hodnocení jako v prvním příkladu:

| Metrika | Výchozí verze | Kandidátní verze s kratším kontextem |
| --- | --- | --- |
| Vyhovující výsledky kvality | 3/3 | 2/3 |
| Vyhovující výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovující výsledky ukotvenosti | 2/2 | 1/2 |
| Celkové náklady na tři spuštění | $0.004 | $0.002 |
| Průměrná latence úplné odpovědi | 2,4 sekundy | 1,6 sekundy |

Kandidátní verze je levnější a rychlejší, ale jedna dříve podložená odpověď přišla o svůj zdroj. Při zkoumání chybějícího kontextu ponechte výchozí verzi. Nižší náklady a latence nevyváží selhání ukotvenosti.

### Jednoduchá kontrola před vydáním

Než vyzkoušíte změnu, zapište si, jaké chování musíte zachovat a jaké kompromisy jsou přijatelné. Kontrola před vydáním je krátké rozhodovací pravidlo, které vám pomůže rozhodnout, zda zpřístupnit kandidátní verzi uživatelům. Pro toto cvičení použijte tato pravidla:

1. Ponechte výchozí verzi, pokud kterákoli kontrola škodlivosti nevyhoví nebo pokud některá dříve ukotvená odpověď ztratí oporu ve zdroji. Kontrolujte každou odpověď, nejen souhrnné výsledky: zlepšení u jednoho promptu nesmí zakrýt zhoršení u jiného.
2. Pokud se kvalita zhorší, přestože ostatní kontroly vyhoví, ponechte výchozí verzi, ledaže výsledek splňuje vaše předem dohodnuté požadavky a určený hodnotitel výslovně přijme tento kompromis. Zaznamenejte důvod a roli hodnotitele; v tomto cvičení použijte fiktivní údaje. Jinak kandidátní verzi nevydávejte.
3. Porovnejte náklady a latenci s limity, které jste stanovili před srovnáním. Splnění ostatních kontrol neznamená, že je verze s neúnosnými náklady nebo nepřijatelně pomalou odezvou připravena k použití.

Celou referenční sadu spusťte alespoň dvakrát pro **každou** verzi. Udržujte stejné prompty, zdrojové dokumenty, pravidla hodnocení i způsob měření času. V experimentu s kratším kontextem se mění pouze nastavení načítání. Zaznamenejte každou odpověď, načtený kontext, skóre, využití tokenů, náklady a časy z obou spuštění; neuvádějte pouze lepší výsledek. Nekonzistentní výsledky prozkoumejte, místo abyste selhání skryli zprůměrováním.

Dvě spuštění tří promptů jsou cvičením pro učení, nikoli důkazem, že je aplikace bezpečná nebo připravená do produkčního prostředí. Skutečné aplikace vyžadují širší reprezentativní testování, kontrolu odpovědné AI a monitorování po vydání. U výše uvedené fiktivní kandidátní verze je zhoršení ukotvenosti už samo o sobě důvodem ponechat výchozí verzi, i kdyby některé pozdější spuštění náhodou vyhovělo.

### Výzva

Vyberte jednu funkci vlastní aplikace a sestavte malou referenční sadu s očekávaným chováním. Ohodnoťte ji ve všech pěti skupinách, změňte jeden prompt, model nebo nastavení načítání a poté stejnou sadu ohodnoťte znovu. Zaznamenejte, co se změnilo, proč si myslíte, že k tomu došlo, a co byste prozkoumali dál.

## Skvělé! Pokračujte ve studiu!

Výborně, nyní se dozvíte více o tom, jak strukturovat aplikaci a využít tyto koncepty v [aplikaci Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), abyste viděli, jak Cloud Advocacy tyto koncepty začleňuje do ukázek. Další informace najdete v naší [přednášce Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Nyní si projděte lekci 15 a zjistěte, jak [generování s rozšířeným vyhledáváním a vektorové databáze](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovlivňují generativní AI a přispívají k tvorbě poutavějších aplikací!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->