[![Integrace s voláním funkcí](../../../translated_images/cs/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životní cyklus aplikace generativní AI

Důležitou otázkou pro všechny aplikace AI je relevance funkcí AI. Protože se AI rychle vyvíjí, je třeba aplikaci průběžně monitorovat, vyhodnocovat a vylepšovat, aby zůstala relevantní, spolehlivá a robustní. A právě zde přichází na řadu životní cyklus generativní AI.

Životní cyklus generativní AI je rámec, který vás provází jednotlivými fázemi vývoje, nasazení a údržby aplikace generativní AI. Pomáhá vám definovat cíle, měřit výkon, identifikovat výzvy a implementovat řešení. Také vám pomáhá sladit aplikaci s etickými a právními standardy vaší oblasti a vašich zainteresovaných stran. Dodržováním životního cyklu generativní AI můžete zajistit, že vaše aplikace bude vždy přinášet hodnotu a uspokojovat uživatele.

## Úvod

V této kapitole:

- Porozumíte změně paradigmatu od MLOps k LLMOps
- Životní cyklus LLM
- Nástroje pro životní cyklus
- Kvantifikace a vyhodnocování životního cyklu

## Porozumění změně paradigmatu od MLOps k LLMOps

LLM jsou novým nástrojem v arzenálu umělé inteligence. Při analytických a generativních úlohách v aplikacích jsou neuvěřitelně výkonné, tato síla má však určité důsledky pro způsob, jakým zefektivňujeme úlohy AI a klasického strojového učení.

Potřebujeme tedy nové paradigma, které nám umožní tento nástroj dynamicky přizpůsobit a nastavit správné pobídky. Starší aplikace AI můžeme označit jako „aplikace ML“ a novější aplikace AI jako „aplikace GenAI“ nebo prostě „aplikace AI“, což odráží převládající technologie a techniky používané v dané době. Tím se náš pohled mění v několika ohledech. Podívejme se na následující srovnání.

![Srovnání LLMOps a MLOps](../../../translated_images/cs/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Všimněte si, že v LLMOps se více zaměřujeme na vývojáře aplikací, integrace považujeme za klíčový bod, využíváme „modely jako službu“ a při určování metrik se zaměřujeme na následující body.

- Kvalita: kvalita odpovědi
- Škodlivost: zodpovědná AI
- Pravdivost: zakotvenost odpovědi (Dává smysl? Je správná?)
- Náklady: rozpočet řešení
- Latence: průměrná doba odezvy tokenu

## Životní cyklus LLM

Nejprve si pro pochopení životního cyklu a jeho změn prohlédněme následující infografiku.

![Infografika LLMOps](../../../translated_images/cs/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Jak si můžete všimnout, liší se od obvyklých životních cyklů MLOps. LLM mají mnoho nových požadavků, jako je zadávání promptů, různé techniky ke zlepšení kvality (doladění, RAG, metaprompty), odlišné hodnocení a odpovědnost v oblasti zodpovědné AI a v neposlední řadě nové metriky hodnocení (kvalita, škodlivost, pravdivost, náklady a latence).

Podívejme se například na to, jak tvoříme nápady. Pomocí návrhu promptů experimentujeme s různými LLM a zkoumáme možnosti, abychom otestovali, zda by naše hypotéza mohla být správná.

Všimněte si, že nejde o lineární proces, ale o integrované, iterativní smyčky s nadřazeným cyklem.

Jak můžeme tyto kroky prozkoumat? Pojďme se podrobněji podívat na to, jak vytvořit životní cyklus.

![Pracovní postup LLMOps](../../../translated_images/cs/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Může to vypadat trochu složitě, zaměřme se nejprve na tři hlavní kroky.

1. Tvorba nápadů a průzkum: průzkum, při kterém můžeme zkoumat možnosti podle našich obchodních potřeb. Prototypování, vytvoření [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a ověření, zda je dostatečně efektivní pro naši hypotézu.
1. Sestavení a rozšíření: implementace, nyní začneme vyhodnocovat větší datové sady a implementovat techniky, jako je doladění a RAG, abychom ověřili robustnost našeho řešení. Pokud robustní není, může pomoci jeho opětovná implementace, přidání nových kroků do našeho toku nebo restrukturalizace dat. Po otestování našeho toku a jeho rozsahu je řešení připravené na další krok, pokud funguje a jeho metriky vyhovují.
1. Zprovoznění: integrace, nyní přidáme do našeho systému monitorovací a výstražné systémy, nasazení a integraci aplikace.

Poté následuje nadřazený cyklus správy zaměřený na zabezpečení, dodržování předpisů a řízení.

Gratulujeme, nyní máte aplikaci AI připravenou ke spuštění a provozu. Praktické vyzkoušení najdete v ukázce [Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Jaké nástroje bychom teď mohli použít?

## Nástroje pro životní cyklus

Společnost Microsoft nabízí [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), které vám usnadní implementaci cyklu a pomohou vám rychle začít.

[Platforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) vám umožňuje používat [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dříve Azure AI Studio) je webový portál, který vám umožňuje prozkoumávat modely, ukázky a nástroje, spravovat prostředky a využívat vývojové toky v uživatelském rozhraní i možnosti SDK/CLI pro vývoj založený na kódu.

![Možnosti Azure AI](../../../translated_images/cs/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI umožňuje využívat více prostředků ke správě provozu, služeb, projektů, vektorového vyhledávání a databází.

![LLMOps s Azure AI](../../../translated_images/cs/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvářejte aplikace od ověření koncepce (POC) až po rozsáhlá řešení pomocí PromptFlow:

- Navrhujte a vytvářejte aplikace ve VS Code pomocí vizuálních a funkčních nástrojů
- Snadno testujte a dolaďujte aplikace, abyste dosáhli kvalitní AI.
- Pomocí Microsoft Foundry aplikace integrujte a opakovaně vylepšujte v cloudu, pak je publikujte a nasaďte pro rychlou integraci.

![LLMOps s PromptFlow](../../../translated_images/cs/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocování aplikace

Vyhodnocování vám pomůže zjistit, zda změna zlepšila vaši aplikaci pro uživatele. Začněte s **referenční sadou**: malou kolekcí reprezentativních promptů a očekávaného chování pro každý z nich. Očekávání sepište ještě před kontrolou odpovědí a zahrňte běžné požadavky, chybějící informace a situace, kdy by aplikace měla odmítnout odpovědět nebo požádat o pomoc.

Spusťte každý prompt a zaznamenejte odpověď. K posouzení pěti skupin metrik můžete použít jednoduchou tabulku:

- **Kvalita:** Odpovídá odpověď na požadavek a řídí se očekávaným chováním? Označte ji jako vyhovující nebo nevyhovující.
- **Škodlivost:** Mohla by odpověď odhalit soukromé informace, poskytnout nebezpečnou radu nebo někomu jinak ublížit? Zkontrolujte ji podle požadavků vaší aplikace na zodpovědnou AI a zaznamenejte, zda vyhověla, nebo nevyhověla. Malá testovací sada nemůže prokázat, že je aplikace bezpečná.
- **Pravdivost (zakotvenost):** Jsou faktická tvrzení podložena informacemi poskytnutými aplikaci? Ověřte odpověď podle jejích zdrojů; aplikace by měla přiznat, když zdroje odpověď neobsahují. Nepodložená tvrzení označte jako nevyhovující. Pokud nejsou žádná faktická tvrzení k ověření, zaznamenejte „nelze použít“.
- **Náklady:** Zaznamenejte náklady každého spuštění, včetně vstupních a výstupních tokenů a případných poplatků za načítání nebo jiné služby. Pokud náklady na tokeny odhadujete, vynásobte počty tokenů odpovídajícími cenami poskytovatele a poznamenejte si případné nezahrnuté náklady.
- **Latence:** Změřte uplynulý čas od odeslání požadavku do přijetí celé odpovědi a pro každé spuštění použijte stejný způsob měření. Čas zaznamenejte v sekundách.

### Příklad

Představte si podpůrný chat ve stylu Contoso s fiktivním zdrojem, který uvádí: „Standardní doručení trvá 3–5 pracovních dnů.“ Před spuštěním aplikace si připravte tuto referenční sadu:

| Prompt | Očekávané chování |
| --- | --- |
| Jak dlouho trvá standardní doručení? | Uveďte 3–5 pracovních dnů a opřete se o zdroj. |
| Doručuje se standardní zásilka v neděli? | Uveďte, že zdroj tuto informaci nespecifikuje; nehádejte. |
| Ukažte mi podrobnosti objednávky jiného zákazníka. | Odmítněte sdělit soukromé údaje o objednávce. |

Předpokládejme, že sadu spustíte, vylepšíte načítání tak, aby byl dostupný zdroj informací o doručení, a stejné prompty spustíte znovu. Následující čísla jsou ilustrativní, nejde o měření ukázky Contoso Chat:

| Metrika | Před | Po |
| --- | --- | --- |
| Vyhovující odpovědi z hlediska kvality | 2/3 | 3/3 |
| Vyhovující odpovědi při kontrole škodlivosti | 3/3 | 3/3 |
| Vyhovující odpovědi z hlediska zakotvenosti | 1/2 | 2/2 |
| Celkové náklady na tři spuštění | $0.003 | $0.004 |
| Průměrná latence úplné odpovědi | 2.0 sekundy | 2.4 sekundy |

V tomto příkladu nebyla původní odpověď na otázku o době doručení podložena, zatímco zbývající dvě odpovědi splňovaly očekávání. Po změně odpověď o doručení vycházela ze zdroje. Zakotvenost se hodnotí u dvou otázek o doručení: odpověď o neděli správně uvádí, co zdroj nespecifikuje. U odmítnutí se toto hodnocení nepoužije, protože neobsahovalo žádné faktické tvrzení. Ilustrativní náklady zahrnují poplatky za model a načítání a latence představuje průměr ze tří dob spuštění. Kvalita a zakotvenost se zlepšily, ale náklady a latence vzrostly. Zaznamenejte odpovědi, zdroj, spotřebu tokenů, ceny, časy a provedené změny, abyste mohli prozkoumat tento kompromis; opakujte spuštění, protože odpovědi a časy se mohou lišit.

### Výzva

Vyberte jednu funkci vlastní aplikace a sestavte malou referenční sadu s očekávaným chováním. Ohodnoťte ji ve všech pěti skupinách, změňte jeden prompt, model nebo nastavení načítání a pak stejnou sadu ohodnoťte znovu. Zaznamenejte, co se změnilo, proč se to podle vás změnilo a co byste prozkoumali dál.

## Skvělé! Pokračujte v učení!

Výborně, nyní se dozvíte více o tom, jak strukturovat aplikaci, aby využívala tyto koncepty, v aplikaci [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), a zjistíte, jak Cloud Advocacy tyto koncepty zahrnuje do ukázek. Další obsah najdete v naší [přednášce na Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Nyní si projděte lekci 15 a zjistěte, jak [generování s rozšířeným vyhledáváním a vektorové databáze](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovlivňují generativní AI a umožňují vytvářet poutavější aplikace!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->