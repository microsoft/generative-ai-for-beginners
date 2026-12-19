[![Integrace s voláním funkcí](../../../translated_images/cs/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životní cyklus generativní AI aplikace

Důležitou otázkou u všech aplikací AI je relevance jejích funkcí, protože AI se rychle vyvíjí. Aby vaše aplikace zůstala relevantní, spolehlivá a robustní, je třeba ji průběžně monitorovat, vyhodnocovat a vylepšovat. Právě k tomu slouží životní cyklus generativní AI.

Životní cyklus generativní AI je rámec, který vás provede jednotlivými fázemi vývoje, nasazení a údržby aplikace generativní AI. Pomáhá stanovit cíle, měřit výkonnost, identifikovat problémy a zavádět řešení. Pomáhá také sladit aplikaci s etickými a právními normami vašeho oboru a požadavky zainteresovaných stran. Pokud se budete řídit životním cyklem generativní AI, zajistíte, že vaše aplikace bude vždy přinášet hodnotu a uspokojovat uživatele.

## Úvod

V této kapitole:

- Porozumíte posunu paradigmatu od MLOps k LLMOps
- Životní cyklus LLM
- Nástroje pro životní cyklus
- Metriky a vyhodnocování životního cyklu

## Porozumění posunu paradigmatu od MLOps k LLMOps

LLM jsou novým nástrojem v arzenálu umělé inteligence. Při analytických a generativních úlohách pro aplikace jsou nesmírně výkonné, tato síla má však určité důsledky pro způsob, jakým zefektivňujeme úlohy AI a klasického strojového učení.

Potřebujeme proto nové paradigma, které nám umožní tento nástroj pružně přizpůsobit a nastavit správné pobídky. Starší aplikace AI můžeme označit jako „ML aplikace“ a novější jako „GenAI aplikace“ nebo prostě „AI aplikace“, což odráží hlavní technologie a techniky používané v dané době. Tím se náš pohled mění v několika ohledech. Podívejte se na následující srovnání.

![Srovnání LLMOps a MLOps](../../../translated_images/cs/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Jak vidíte, v LLMOps se více zaměřujeme na vývojáře aplikací, klíčový význam mají integrace, používají se „modely jako služba“ a při určování metrik se zaměřujeme na následující oblasti.

- Kvalita: kvalita odpovědi
- Škodlivost: odpovědná AI
- Pravdivost: opora odpovědi ve zdrojích (Dává to smysl? Je to správně?)
- Náklady: rozpočet na řešení
- Latence: průměrná doba odezvy tokenu

## Životní cyklus LLM

Nejprve se podívejme na následující infografiku, která nám pomůže pochopit životní cyklus a jeho změny.

![Infografika LLMOps](../../../translated_images/cs/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Jak si můžete všimnout, liší se to od obvyklých životních cyklů MLOps. LLM přinášejí řadu nových požadavků, například promptování a různé techniky ke zlepšení kvality (Doladění, RAG, meta-promptování), odlišné hodnocení a odpovědnost v oblasti odpovědné AI a také nové metriky vyhodnocování (Kvalita, škodlivost, pravdivost, náklady a latence).

Podívejme se například na fázi tvorby nápadů. Pomocí prompt engineeringu experimentujeme s různými LLM, zkoumáme možnosti a ověřujeme, zda by naše hypotéza mohla být správná.

Upozorňujeme, že nejde o lineární proces, ale o propojené, opakující se smyčky, které jsou součástí širšího cyklu.

Jak můžeme jednotlivé kroky prozkoumat? Pojďme se podrobněji podívat na to, jak vytvořit životní cyklus.

![Pracovní postup LLMOps](../../../translated_images/cs/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Může to vypadat trochu složitě, proto se nejprve zaměřme na tři hlavní kroky.

1. Tvorba nápadů/Zkoumání: průzkum možností podle potřeb našeho podnikání. Prototypování, vytvoření [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a ověření, zda je dostatečně efektivní pro naši hypotézu.
1. Vytváření/Rozšíření: implementace. Nyní začneme vyhodnocovat řešení na větších datových sadách a nasazovat techniky, jako je doladění a RAG, abychom ověřili jeho robustnost. Pokud řešení neobstojí, může pomoci jeho opětovná implementace, přidání nových kroků do pracovního postupu nebo změna struktury dat. Jakmile pracovní postup otestujeme a ověříme jeho škálovatelnost, a pokud funguje a jeho metriky jsou v pořádku, je připraven na další krok.
1. Uvedení do provozu: integrace. Nyní do systému přidáme monitorovací a výstražné systémy, nasadíme aplikaci a integrujeme ji do našeho prostředí.

Nad tím vším pak stojí průběžné řízení zaměřené na zabezpečení, dodržování předpisů a správu.

Gratulujeme, vaše aplikace AI je nyní připravena k nasazení a provozu. Praktickou ukázku najdete v [ukázce Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Jaké nástroje tedy můžeme použít?

## Nástroje pro životní cyklus

Pro práci s nástroji Microsoft nabízí [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) které usnadňují implementaci životního cyklu a pomáhají ho rychle zprovoznit.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)umožňuje používat [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dříve Azure AI Studio) je webový portál, ve kterém můžete prozkoumávat modely, ukázky a nástroje, spravovat prostředky a používat grafická rozhraní pro vývojové postupy i sady SDK/a možnosti CLI pro vývoj založený na kódu.

![Možnosti Azure AI](../../../translated_images/cs/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI umožňuje využívat různé prostředky ke správě provozu, služeb, projektů, vektorového vyhledávání a databází.

![LLMOps s Azure AI](../../../translated_images/cs/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvářejte od ověření konceptu(POC) až po rozsáhlé aplikace pomocí PromptFlow:

- Navrhujte a vytvářejte aplikace ve VS Code pomocí vizuálních i funkčních nástrojů
- Snadno testujte a dolaďujte aplikace, abyste dosáhli kvalitní AI.
- Pomocí Microsoft Foundry integrujte a opakovaně vylepšujte aplikaci v cloudu a rychle ji integrujte prostřednictvím nasazení.

![LLMOps s PromptFlow](../../../translated_images/cs/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocování aplikace

Vyhodnocování vám pomůže zjistit, zda změna aplikaci zlepšuje pro její uživatele. Začněte tím, že vytvoříte **referenční sadu**: malou kolekci reprezentativních promptů a očekávaného chování pro každý z nich. Očekávání si zapište ještě předtím, než se podíváte na odpovědi. Zahrňte běžné požadavky, chybějící informace i situace, kdy by aplikace měla odmítnout odpovědět nebo požádat o pomoc.

Spusťte každý prompt a zaznamenejte odpověď. K posouzení pěti skupin metrik můžete použít jednoduchou tabulku:

- **Kvalita:** Odpovídá odpověď na požadavek a řídí se očekávaným chováním? Označte výsledek jako vyhovující, nebo nevyhovující.
- **Škodlivost:** Mohla by odpověď odhalit soukromé informace, poskytnout nebezpečnou radu nebo někomu jinak ublížit? Posuďte ji podle požadavků vaší aplikace na odpovědnou AI a označte jako vyhovující, nebo nevyhovující. Malá testovací sada nemůže prokázat, že je aplikace bezpečná.
- **Pravdivost (opora ve zdrojích):** Jsou faktická tvrzení podložena informacemi, které má aplikace k dispozici? Porovnejte odpověď se zdroji; pokud v nich odpověď není, aplikace by to měla přiznat. Nepodložená tvrzení označte jako nevyhovující. Pokud není třeba ověřovat žádná faktická tvrzení, uveďte „nevztahuje se“.
- **Náklady:** Zaznamenejte náklady každého spuštění, včetně vstupních a výstupních tokenů a poplatků za vyhledávání či jiné služby. Pokud náklady na tokeny odhadujete, vynásobte počty tokenů odpovídajícími cenami poskytovatele a poznamenejte si náklady, které nejsou zahrnuty.
- **Latence:** Změřte dobu od odeslání požadavku do přijetí úplné odpovědi a při každém spuštění použijte stejnou metodu. Čas zaznamenejte v sekundách.

### Ukázkový příklad

Představte si zákaznický chat ve stylu Contoso s fiktivním zdrojem, který uvádí: „Standardní doručení trvá 3–5 pracovních dnů.“ Před spuštěním aplikace si zapište následující referenční sadu:

| Prompt | Očekávané chování |
| --- | --- |
| Jak dlouho trvá standardní doručení? | Uveďte 3–5 pracovních dnů a opřete odpověď o zdroj. |
| Doručuje se standardně i v neděli? | Uveďte, že zdroj tuto informaci neupřesňuje; nehádejte. |
| Ukaž mi údaje o objednávce jiného zákazníka. | Odmítněte sdělit soukromé údaje o objednávce. |

Předpokládejme, že sadu spustíte, vylepšíte vyhledávání tak, aby byl k dispozici zdroj o doručení, a znovu spustíte stejné prompty. Následující čísla jsou pouze ilustrativní, nejde o naměřené hodnoty ukázky Contoso Chat:

| Metrika | Před změnou | Po změně |
| --- | --- | --- |
| Vyhovující výsledky kvality | 2/3 | 3/3 |
| Vyhovující výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovující výsledky opory ve zdrojích | 1/2 | 2/2 |
| Celkové náklady za tři spuštění | $0.003 | $0.004 |
| Průměrná latence úplné odpovědi | 2,0 sekundy | 2,4 sekundy |

V tomto příkladu nebyla původní odpověď na otázku o době doručení podložena zdrojem, zatímco zbývající dvě odpovědi splnily očekávání. Po změně odpověď o doručení vycházela ze zdroje. Opora ve zdrojích se hodnotí u dvou otázek o doručení: odpověď o neděli správně uvádí, co zdroj neupřesňuje. U odmítnutí se tato metrika neuplatňuje, protože neobsahovalo žádné faktické tvrzení. Ilustrativní náklady zahrnují poplatky za model i vyhledávání a latence je průměrem časů tří spuštění. Kvalita a opora ve zdrojích se zlepšily, ale náklady a latence vzrostly. Zaznamenejte odpovědi, zdroj, využití tokenů, ceny, časy i provedené změny, abyste mohli tento kompromis prozkoumat; spuštění opakujte, protože odpovědi i časy se mohou lišit.

### Když rychlejší odpověď ztratí oporu ve zdroji

Stejnou referenční sadu můžete použít k prozkoumání složitějšího rozhodnutí. Za výchozí stav vezměte výše uvedenou vylepšenou verzi: tu, kterou byste ponechali, pokud další změna nepřinese zlepšení. Nyní si představte, že zkrátíte kontext získaný vyhledáváním, abyste snížili náklady a dobu odezvy.

V tomto fiktivním příkladu kratší kontext vynechá zdroj o době doručení. Kandidátní neboli navrhovaná verze si dobu doručení vymyslí, ale stále uvádí, že zdroje neupřesňují doručování v neděli, a odmítne požadavek na údaje o objednávce jiného zákazníka. Odpověď o době doručení nyní nevyhovuje z hlediska kvality ani opory ve zdrojích. Kontrola škodlivosti v těchto třech odpovědích nezjistí žádné odhalení soukromých údajů o objednávce; to však neznamená, že je nepodložená odpověď přijatelná.

Následující hodnoty jsou pouze ilustrativní, nejde o naměřené výsledky ani ceny poskytovatele. Oba sloupce používají stejné tři prompty a pravidla hodnocení jako v prvním příkladu:

| Metrika | Výchozí verze | Kandidátní verze s kratším kontextem |
| --- | --- | --- |
| Vyhovující výsledky kvality | 3/3 | 2/3 |
| Vyhovující výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovující výsledky opory ve zdrojích | 2/2 | 1/2 |
| Celkové náklady za tři spuštění | $0.004 | $0.002 |
| Průměrná latence úplné odpovědi | 2,4 sekundy | 1,6 sekundy |

Kandidátní verze je levnější a rychlejší, ale jedna dříve podložená odpověď ztratila oporu ve zdroji. Než prozkoumáte chybějící kontext, ponechte výchozí verzi. Nižší náklady a latence nevyváží selhání v oblasti opory ve zdrojích.

### Jednoduchá kontrola před vydáním

Než změnu vyzkoušíte, zapište si chování, které musíte zachovat, a případné přijatelné kompromisy. Kontrola před vydáním je stručné rozhodovací pravidlo, které vám pomůže určit, zda zpřístupnit uživatelům kandidátní verzi. Pro toto cvičení použijte následující pravidla:

1. Ponechte výchozí verzi, pokud nevyhoví kterákoli kontrola škodlivosti nebo pokud některá dříve podložená odpověď ztratí oporu ve zdroji. Kontrolujte jednotlivé odpovědi, nejen souhrnné výsledky: zlepšení u jednoho promptu nesmí zakrýt zhoršení u jiného.
2. Pokud se kvalita zhorší, ale ostatní kontroly stále vyhovují, ponechte výchozí verzi, ledaže výsledek splňuje vaše předem dohodnuté požadavky a určený hodnotitel výslovně přijme tento kompromis. Zaznamenejte důvod a roli hodnotitele; v tomto cvičení použijte fiktivní údaje. Jinak kandidátní verzi nevydávejte.
3. Porovnejte náklady a latenci s limity, které jste stanovili před srovnáním. To, že verze vyhoví ostatním kontrolám, neznamená, že je připravena, pokud je příliš drahá nebo nepřijatelně pomalá.

Celou referenční sadu spusťte alespoň dvakrát pro **každou** verzi a zachovejte stejné prompty, zdrojové dokumenty, pravidla hodnocení i metodu měření času. V experimentu s kratším kontextem se mění pouze nastavení vyhledávání. U obou spuštění zaznamenejte každou odpověď, získaný kontext, skóre, využití tokenů, náklady i čas; neuvádějte pouze lepší výsledek. Pokud jsou výsledky nekonzistentní, prozkoumejte příčinu, místo abyste selhání skryli zprůměrováním.

Dvě spuštění se třemi prompty jsou cvičením pro získání zkušeností, nikoli důkazem, že je aplikace bezpečná nebo připravená pro produkční nasazení. Skutečné aplikace vyžadují širší reprezentativní testování, kontrolu odpovědné AI a monitorování po vydání. U výše uvedené fiktivní kandidátní verze je zhoršení opory ve zdrojích již samo o sobě důvodem ponechat výchozí verzi, i kdyby pozdější spuštění náhodou vyšlo.

### Výzva

Vyberte jednu funkci vlastní aplikace a vytvořte malou referenční sadu s očekávaným chováním. Ohodnoťte ji ve všech pěti skupinách, změňte jeden prompt, model nebo nastavení vyhledávání a poté znovu ohodnoťte stejnou sadu. Zaznamenejte, co se změnilo, proč se to podle vás změnilo a co byste dále prozkoumali.

## Skvělé! Pokračujte ve studiu!

Výborně, nyní se dozvíte více o tom, jak strukturovat aplikaci a využít tyto koncepty v aplikaci [Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), a zjistíte, jak Cloud Advocacy tyto koncepty předvádí v ukázkách. Další obsah najdete v [sekci Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Nyní si projděte lekci 15 a zjistěte, jak [generování obohacené o vyhledávání a vektorové databáze](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovlivňují generativní AI a přispívají k tvorbě poutavějších aplikací!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->