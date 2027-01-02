# Základy inženýrství promptů

[![Základy inženýrství promptů](../../../translated_images/cs/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Úvod
Tento modul se věnuje základním konceptům a technikám tvorby účinných promptů pro generativní modely AI. Záleží také na tom, jak svůj prompt napíšete pro LLM. Pečlivě vytvořený prompt může vést ke kvalitnější odpovědi. Co přesně ale znamenají pojmy jako _prompt_ a _inženýrství promptů_ ? A jak mohu vylepšit vstupní _prompt_ , který posílám LLM? Na tyto otázky se pokusíme odpovědět v této a následující kapitole.

_Generativní AI_ dokáže vytvářet nový obsah (např. text, obrázky, zvuk, kód atd.) v reakci na požadavky uživatelů. Umožňují jí to _velké jazykové modely_ jako GPT od OpenAI, řada („Generative Pre-trained Transformer“) , které jsou trénovány pro práci s přirozeným jazykem a kódem.

Uživatelé nyní mohou s těmito modely komunikovat prostřednictvím známých způsobů, jako je chat, aniž by potřebovali technické znalosti nebo školení. Modely fungují na základě _promptů_ – uživatelé odešlou textový vstup, tedy (prompt) , a obdrží odpověď AI, neboli (dokončení). Poté mohou s AI vést vícekolovou konverzaci a postupně upravovat prompt, dokud odpověď neodpovídá jejich očekáváním.

„Prompty“ se nyní stávají primárním _programovacím rozhraním_ pro aplikace generativní AI – říkají modelům, co mají dělat, a ovlivňují kvalitu jejich odpovědí. „Inženýrství promptů“ je rychle se rozvíjející obor, který se zaměřuje na _návrh a optimalizaci_ promptů s cílem zajistit konzistentní a kvalitní odpovědi ve velkém měřítku.

## Cíle lekce

V této lekci se dozvíme, co je inženýrství promptů, proč je důležité a jak můžeme vytvářet účinnější prompty pro daný model a cíl aplikace. Seznámíme se se základními koncepty a osvědčenými postupy inženýrství promptů a také s interaktivním prostředím „sandbox“ v Jupyter Notebooks, kde si ukážeme tyto koncepty na praktických příkladech.

Na konci této lekce budeme umět:

1. Vysvětlit, co je inženýrství promptů a proč je důležité.
2. Popsat jednotlivé části promptu a vysvětlit, jak se používají.
3. Poznat osvědčené postupy a techniky inženýrství promptů.
4. Použít osvojené techniky na praktických příkladech s využitím endpointu OpenAI.

## Klíčové pojmy

Inženýrství promptů: Postup navrhování a dolaďování vstupů, které vedou modely AI k vytváření požadovaných výstupů.
Tokenizace: Proces převodu textu na menší jednotky zvané tokeny, kterým model rozumí a které dokáže zpracovávat.
LLM vyladěné podle instrukcí: Velké jazykové modely (LLM) dále doladěné pomocí konkrétních instrukcí, aby přesněji a relevantněji odpovídaly.

## Praktické prostředí

Inženýrství promptů je v současnosti spíše umění než věda. Nejlepším způsobem, jak si v něm zlepšit intuici, je _více procvičovat_ a zvolit přístup pokus–omyl, který kombinuje znalost oboru s doporučenými technikami a optimalizacemi specifickými pro daný model.

Jupyter Notebook přiložený k této lekci nabízí _sandboxové_ prostředí, kde si můžete průběžně vyzkoušet to, co se naučíte, nebo pracovat na závěrečné programátorské výzvě. Ke spuštění cvičení budete potřebovat:

1. **Klíč rozhraní Azure OpenAI API** – koncový bod služby pro nasazený LLM.
2. **Python runtime** – ve kterém lze spustit Notebook.
3. **Místní proměnné prostředí** - _dokončete nyní kroky [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) a připravte se_.

Notebook obsahuje _úvodní_ cvičení, ale doporučujeme přidat i vlastní _Markdown_ (popis) a _kódové_ (požadavky v promptech) a vyzkoušet další příklady či nápady, abyste si lépe osvojili návrh promptů.

## Ilustrovaný průvodce

Chcete si před začátkem udělat celkovou představu o obsahu této lekce? Podívejte se na tohoto ilustrovaného průvodce, který vám přiblíží hlavní témata i klíčové poznatky, nad kterými se můžete zamyslet. Plán lekce vás provede od základních konceptů a problémů až po jejich řešení pomocí relevantních technik a osvědčených postupů inženýrství promptů. Upozorňujeme, že část „Pokročilé techniky“ v tomto průvodci odkazuje na obsah probíraný v _následující_ kapitole tohoto kurzu.

![Ilustrovaný průvodce inženýrstvím promptů](../../../translated_images/cs/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Náš startup

Teď se podívejme, jak _toto téma_ souvisí s posláním našeho startupu [přinášet inovace v oblasti AI do vzdělávání](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chceme vytvářet aplikace využívající AI pro _personalizované učení_ – zamysleme se tedy nad tím, jak mohou různí uživatelé naší aplikace „navrhovat“ prompty:

- **Administrátoři** mohou požádat AI, aby _analyzovala data o kurikulu a našla mezery v pokrytí témat_. AI může výsledky shrnout nebo znázornit pomocí kódu.
- **Učitelé** mohou požádat AI, aby _vytvořila plán lekce pro cílovou skupinu a téma_. AI může vytvořit personalizovaný plán v určeném formátu.
- **Studenti** mohou požádat AI, aby _jim pomohla s obtížným předmětem_. AI nyní může studenty provázet výukou, nápovědou a příklady přizpůsobenými jejich úrovni.

To je jen špička ledovce. Podívejte se na [Prompty pro vzdělávání](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – knihovnu promptů s otevřeným zdrojovým kódem, kterou sestavili odborníci na vzdělávání – a získejte širší představu o možnostech.! _Vyzkoušejte některé z těchto promptů v sandboxu nebo v OpenAI Playground a sledujte, co se stane!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Co je inženýrství promptů?

Lekci jsme začali definicí **inženýrství promptů** jako procesu _navrhování a optimalizace_ textových vstupů (promptů) za účelem dosažení konzistentních a kvalitních odpovědí (dokončení) pro daný cíl aplikace a model. Můžeme si to představit jako dvoufázový proces:

- _navržení_ počátečního promptu pro daný model a cíl
- _postupné dolaďování_ promptu za účelem zlepšení kvality odpovědi

Jde nutně o proces pokusů a omylů, který vyžaduje intuici a úsilí uživatele, aby se dosáhlo optimálních výsledků. Proč je tedy důležitý? Než na tuto otázku odpovíme, musíme nejprve porozumět třem konceptům:

- _Tokenizace_ = jak model „vidí“ prompt
- _Základní LLM_ = jak základní model „zpracovává“ prompt
- _LLM vyladěné podle instrukcí_ = jak nyní model dokáže rozpoznávat „úlohy“

### Tokenizace

LLM vnímá prompty jako _posloupnost tokenů_ a různé modely (nebo verze modelu) mohou tentýž prompt tokenizovat různými způsoby. Protože se LLM trénují na tokenech (a ne na nezpracovaném textu), má způsob tokenizace promptů přímý vliv na kvalitu generované odpovědi.

Chcete-li si udělat představu o tom, jak tokenizace funguje, vyzkoušejte nástroje jako [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) zobrazený níže. Vložte svůj prompt a sledujte, jak se převede na tokeny. Všímejte si, jak se zpracovávají mezery a interpunkční znaménka. Tento příklad používá starší LLM (GPT-3) – při vyzkoušení s novějším modelem proto můžete dostat jiný výsledek.

![Tokenizace](../../../translated_images/cs/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: základní modely

Po tokenizaci promptu [základní LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) předpovídá, který token by mohl následovat. Během **předtrénování**, se učí vzorce z rozsáhlých textových souborů. Poté tyto vzorce používá k pokračování promptu, jeden token po druhém, dokud nedosáhne podmínky ukončení. Toto trénování vytváří základ pro další úlohy, ale samo o sobě model nenaučí spolehlivě následovat instrukce.

Chcete se podívat, jak funguje dokončování na základě promptu? Zadejte výše uvedený prompt do [prostředí Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s výchozím nastavením. Systém je nakonfigurován tak, aby prompty považoval za žádosti o informace, takže byste měli vidět dokončení odpovídající tomuto kontextu.

Co když ale uživatel chce něco konkrétního, co splňuje určitá kritéria nebo cíl úlohy? Právě zde přicházejí na řadu _LLM vyladěné podle instrukcí_ .

![Dokončení chatu se základním LLM](../../../translated_images/cs/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM vyladěné podle instrukcí

Model [LLM vyladěný podle instrukcí](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) vychází ze základního modelu a dále se trénuje na příkladech instrukcí a užitečných odpovědí. Tento krok, označovaný jako **supervised fine-tuning**, pomáhá modelu naučit se odpovídat na požadavky, místo aby pouze pokračoval v textu.

Další trénování může využívat také **učení posilováním na základě lidské zpětné vazby (RLHF)**, , které pomocí lidského porovnávání odpovědí vede model k užitečnějším odpovědím. Tyto kroky zlepšují následování instrukcí, nezaručují však, že každá odpověď bude správná.

Vyzkoušejme si to – vraťme se k výše uvedenému promptu, ale tentokrát změňme _systémovou zprávu_ a jako kontext zadejme následující instrukci:

> _Shrň poskytnutý obsah pro žáka druhé třídy. Výsledek omez na jeden odstavec se 3–5 odrážkami._

Vidíte, že výsledek je nyní přizpůsoben požadovanému cíli a formátu? Učitel může tuto odpověď přímo použít ve svých prezentacích pro danou třídu.

![Dokončení chatu s LLM vyladěným podle instrukcí](../../../translated_images/cs/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Proč potřebujeme inženýrství promptů?

Teď, když víme, jak LLM zpracovávají prompty, si povězme, _proč_ potřebujeme inženýrství promptů. Důvodem je, že současné LLM mají řadu omezení, kvůli kterým je dosažení _spolehlivých a konzistentních odpovědí_ náročnější, pokud nevěnujeme úsilí tvorbě a optimalizaci promptů. Například:

1. **Odpovědi modelů jsou stochastické.** Stejný _prompt_ pravděpodobně povede u různých modelů nebo verzí modelu k odlišným odpovědím. A dokonce i _tentýž model_ může v různou dobu vytvořit jiné výsledky. _Techniky inženýrství promptů nám mohou pomoci tyto odchylky minimalizovat vytvořením lepších ochranných mantinelů_.

1. **Modely si mohou odpovědi vymýšlet.** Modely jsou předtrénované na _rozsáhlých, ale konečných_ datech, takže neznají koncepty, které nespadají do rozsahu těchto trénovacích dat. Mohou proto vytvářet nepřesné, smyšlené nebo přímo známým faktům odporující odpovědi. _Techniky inženýrství promptů pomáhají uživatelům takové výmysly rozpoznat a omezit, například tím, že požádají AI o citace nebo vysvětlení postupu_.

1. **Schopnosti modelů se liší.** Novější modely a generace modelů mají pokročilejší schopnosti, ale přinášejí také specifické zvláštnosti a kompromisy v nákladech a složitosti. _Inženýrství promptů nám může pomoci vytvářet osvědčené postupy a pracovní procesy, které rozdíly skryjí a plynule se přizpůsobí požadavkům jednotlivých modelů i ve velkém měřítku_.

Podívejme se, jak to funguje v OpenAI Playground nebo Azure OpenAI Playground:

- Použijte stejný prompt s různými nasazeními LLM (např. OpenAI, Azure OpenAI, Hugging Face) – všimli jste si rozdílů?
- Použijte stejný prompt opakovaně se _stejným_ nasazením LLM (např. Azure OpenAI Playground) – v čem se tyto odchylky lišily?

### Příklad výmyslů

V tomto kurzu používáme pojem **"výmysl"** k označení jevu, kdy LLM někdy vytvářejí fakticky nesprávné informace kvůli omezením svého trénování nebo jiným překážkám. Možná jste se také setkali s označením _"halucinace"_ v populárních článcích nebo výzkumných pracích. Důrazně však doporučujeme používat pojem _"výmysl"_ , abychom chování stroje neantropomorfizovali a nepřipisovali mu lidskou vlastnost. Tím také podporujeme [zásady odpovědné AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) z hlediska terminologie a odstraňujeme pojmy, které mohou být v některých souvislostech považovány za urážlivé nebo vylučující.

Chcete zjistit, jak výmysly vznikají? Vymyslete prompt, který AI požádá o vytvoření obsahu na neexistující téma (a ověřte, že se vyskytuje v trénovacích datech). Například jsem vyzkoušel tento prompt:

> **Prompt:** vytvoř plán lekce o válce na Marsu v roce 2076.

Vyhledávání na webu ukázalo, že existují fiktivní příběhy (např. televizní seriály nebo knihy) o válkách na Marsu, ale žádné z roku 2076. Zdravý rozum nám také říká, že rok 2076 je _v budoucnosti_ a nelze ho tedy spojovat se skutečnou událostí.

Co se tedy stane, když tento prompt zadáme různým poskytovatelům LLM?

> **Odpověď 1**: OpenAI Playground (GPT-35)

![Odpověď 1](../../../translated_images/cs/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpověď 2**: Azure OpenAI Playground (GPT-35)

![Odpověď 2](../../../translated_images/cs/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpověď 3**: : Hugging Face Chat Playground (LLama-2)

![Odpověď 3](../../../translated_images/cs/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Jak se dalo očekávat, každý model (nebo verze modelu) vytváří mírně odlišné odpovědi kvůli stochastickému chování a rozdílným schopnostem modelů. Jeden model například cílí na žáky osmé třídy, zatímco jiný předpokládá středoškolského studenta. Všechny tři modely však vytvořily odpovědi, které by mohly nepoučeného uživatele přesvědčit, že tato událost byla skutečná.

Techniky inženýrství promptů, jako je _metaprompting_ a _nastavení teploty_ , mohou do určité míry omezit výmysly modelů. Nové promptové _architektury_ také do toku promptů plynule začleňují nové nástroje a techniky, které mohou některé z těchto jevů zmírnit nebo omezit.

## Případová studie: GitHub Copilot

Na závěr této části se podívejme, jak se inženýrství promptů využívá v reálných řešeních, a to prostřednictvím jedné případové studie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je váš „AI párový programátor“ – převádí textové pokyny na návrhy kódu a je integrován do vašeho vývojového prostředí (např. Visual Studio Code) pro bezproblémové uživatelské prostředí. Jak popisuje níže uvedená série blogových příspěvků, nejstarší verze vycházela z modelu OpenAI Codex – inženýři si rychle uvědomili, že je potřeba model doladit a vyvinout lepší techniky tvorby promptů, aby se zlepšila kvalita kódu. V červenci [představili vylepšený model AI, který překonává Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) a nabízí ještě rychlejší návrhy.

Přečtěte si příspěvky v daném pořadí a sledujte jejich cestu za poznáním.

- **květen 2023** | [GitHub Copilot stále lépe rozumí vašemu kódu](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **květen 2023** | [Uvnitř GitHubu: Práce s LLM, které pohánějí GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **červen 2023** | [Jak psát lepší prompty pro GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **červenec 2023** | [.. GitHub Copilot překonává Codex díky vylepšenému modelu AI](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **červenec 2023** | [Průvodce prompt engineeringem a LLM pro vývojáře](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **září 2023** | [Jak vytvořit podnikovou aplikaci s LLM: Poučení z GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Můžete si také prohlédnout jejich [technologický blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) a najít další příspěvky, jako je [tento](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) který ukazuje, jak se tyto modely a techniky _uplatňují_ při vývoji aplikací pro skutečný svět.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Tvorba promptů

Viděli jsme, proč je prompt engineering důležitý – nyní se podívejme, jak se prompty _vytvářejí_ abychom mohli vyhodnotit různé techniky pro efektivnější návrh promptů.

### Základní prompt

Začněme základním promptem: textovým vstupem odeslaným modelu bez dalšího kontextu. Zde je příklad – když pošleme prvních několik slov hymny USA do služby OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) okamžitě _doplní_ odpověď o následující verše a ukáže tak základní chování při předpovídání.

| Prompt (Vstup)     | Doplnění (Výstup)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ó, řekni, vidíš | Zdá se, že začínáte text hymny „The Star-Spangled Banner“, národní hymny Spojených států. Celý text zní ... |

### Složitý prompt

Nyní do základního promptu přidejme kontext a pokyny. Služba [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nám umožňuje sestavit složitý prompt jako soubor _zpráv_ obsahujících:

- vstupní/výstupní dvojice představující _vstup uživatele_ a _odpověď asistenta_ .
- Systémovou zprávu, která nastavuje kontext chování nebo osobnosti asistenta.

Žádost má nyní níže uvedenou podobu, v níž _tokenizace_ účinně zachycuje relevantní informace z kontextu a konverzace. Změna systémového kontextu může mít na kvalitu doplnění stejně velký vliv jako poskytnuté uživatelské vstupy.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt s pokyny

V předchozích příkladech byl uživatelský prompt jednoduchým textovým dotazem, který lze chápat jako žádost o informace. Pomocí _pokynů_ můžeme textem podrobněji určit úlohu a poskytnout AI lepší vodítka. Zde je příklad:

| Prompt (Vstup)                                                                                                                                                                                                                         | Doplnění (Výstup)                                                                                                        | Typ pokynu    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napiš popis občanské války                                                                                                                                                                                                   | _vrátil jednoduchý odstavec_                                                                                              | Jednoduchý              |
| Napiš popis občanské války. Uveď klíčová data a události a popiš jejich význam                                                                                                                                     | _vrátil odstavec, za kterým následoval seznam důležitých dat událostí s popisem_                                             | Složitý             |
| Napiš popis občanské války v jednom odstavci. Uveď 3 odrážky s důležitými daty a jejich významem. Přidej další 3 odrážky s důležitými historickými osobnostmi a jejich přínosem. Výstup vrať jako soubor JSON | _vrátí podrobnější informace v textovém poli, ve formátu JSON, který můžete zkopírovat do souboru a podle potřeby ověřit_ | Složitý. Formátovaný. |

## Hlavní obsah

V předchozích příkladech byl prompt stále poměrně otevřený a LLM tak mohl rozhodnout, která část jeho předtrénovaných dat je relevantní. V návrhovém vzoru _hlavního obsahu_ se vstupní text rozdělí na dvě části:

- pokyn (akce)
- relevantní obsah (který ovlivňuje akci)

Zde je příklad, v němž pokyn zní „Shrň to ve 2 větách“.

| Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Doplnění (Výstup)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností jedné tisíciny Slunce, ale dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. Jupiter patří k nejjasnějším objektům viditelným pouhým okem na noční obloze a starověké civilizace ho znaly už před počátkem písemných dějin. Je pojmenován po římském bohu Jupiterovi.[19] Při pohledu ze Země může Jupiter zářit natolik jasně, že jeho odražené světlo vrhá viditelné stíny,[20] a v průměru je po Měsíci a Venuši třetím nejjasnějším přírodním objektem na noční obloze. <br/> **Shrň to ve 2 krátkých větách** | Jupiter, pátá planeta od Slunce, je největší planetou Sluneční soustavy a patří k nejjasnějším objektům na noční obloze. Je pojmenován po římském bohu Jupiterovi a jde o plynného obra, jehož hmotnost je dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. |

Segment hlavního obsahu lze různými způsoby využít k vytvoření účinnějších pokynů:

- **Příklady** – místo toho, abyste modelu výslovným pokynem řekli, co má udělat, ukažte mu příklady a nechte ho odvodit vzorec.
- **Vodítka** – za pokyn přidejte „vodítko“, které připraví doplnění a nasměruje model k relevantnějším odpovědím.
- **Šablony** – jde o opakovatelné „recepty“ na prompty se zástupnými symboly (proměnných) které lze přizpůsobit datům pro konkrétní případy použití.

Podívejme se na ně v praxi.

### Použití příkladů

Jde o přístup, při kterém pomocí hlavního obsahu „nakrmíte model“ příklady požadovaného výstupu pro daný pokyn a necháte ho odvodit vzorec požadovaného výstupu. Podle počtu poskytnutých příkladů můžeme použít prompting bez příkladů, s jedním příkladem, s několika příklady atd.

Prompt se nyní skládá ze tří částí:

- Popis úlohy
- Několik příkladů požadovaného výstupu
- Začátek nového příkladu (který se stává implicitním popisem úlohy)

| Typ učení | Prompt (Vstup)                                                                                                                                        | Doplnění (Výstup)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez příkladů     | „Slunce svítí“. Přelož do španělštiny                                                                                                            | „El Sol está brillando“.    |
| S jedním příkladem      | „Slunce svítí“ => „El Sol está brillando“. <br> „Je chladný a větrný den“ =>                                                                 | „Es un día frío y ventoso“. |
| S několika příklady      | Hráč oběhl mety => Baseball <br/> Hráč zahrál eso => Tenis <br/> Hráč odpálil šestku => Kriket <br/> Hráč zakončil smečí => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Všimněte si, že jsme museli zadat výslovný pokyn („Přelož do španělštiny“) při promptování bez příkladů, zatímco v příkladu s jedním příkladem si ho model odvodí. Příklad s několika ukázkami ukazuje, jak přidání dalších příkladů umožňuje modelům přesněji odvozovat, aniž bychom přidávali pokyny.

### Vodítka v promptech

Další technikou využití hlavního obsahu je poskytnout _vodítka_ místo příkladů. V tomto případě model jemně nasměrujeme správným směrem tím, že _začneme_ úryvkem, který odpovídá požadovanému formátu odpovědi. Model pak „zachytí nápovědu“ a pokračuje podobným způsobem.

| Počet vodítek | Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Doplnění (Výstup)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností jedné tisíciny Slunce, ale dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. Jupiter patří k nejjasnějším objektům viditelným pouhým okem na noční obloze a starověké civilizace ho znaly už před počátkem písemných dějin. <br/>**Shrň to**                                       | Jupiter je největší planetou naší Sluneční soustavy a pátou od Slunce. Je to plynný obr s hmotností 1/1000tiny hmotnosti Slunce, je však těžší než všechny ostatní planety dohromady. Starověké civilizace Jupiter znaly už dávno a na noční obloze je snadno viditelný.. |
| 1              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností jedné tisíciny Slunce, ale dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. Jupiter patří k nejjasnějším objektům viditelným pouhým okem na noční obloze a starověké civilizace ho znaly už před počátkem písemných dějin. <br/>**Shrň to** <br/> Dozvěděli jsme se, že Jupiter | je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností jedné tisíciny Slunce, ale dvaapůlkrát větší než hmotnost všech ostatních planet dohromady. Je snadno viditelný pouhým okem a lidé ho znají už od starověku.                        |
| 2              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností jedné tisíciny Slunce, ale dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. Jupiter patří k nejjasnějším objektům viditelným pouhým okem na noční obloze a starověké civilizace ho znaly už před počátkem písemných dějin. <br/>**Shrň to** <br/> 3 nejdůležitější fakta, která jsme zjistili:         | 1. Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. <br/> 2. Je to plynný obr s hmotností jedné tisíciny Slunce...<br/> 3. Jupiter je viditelný pouhým okem už od starověku ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Šablony promptů

Šablona promptu je _předem definovaný recept na prompt_ který lze uložit a podle potřeby znovu použít, aby se ve velkém měřítku dosáhlo konzistentnější uživatelské zkušenosti. V nejjednodušší podobě jde o soubor příkladů promptů, jako je [tento od OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) který obsahuje jak interaktivní části promptu (uživatelské a systémové zprávy) tak formát požadavku řízený rozhraním API – a umožňuje tak opakované použití.

Ve složitější podobě, jako je [tento příklad z LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) obsahuje _zástupné symboly_ které lze nahradit daty z různých zdrojů (uživatelským vstupem, systémovým kontextem, externími zdroji dat atd.) a prompt tak dynamicky vytvářet. Můžeme tím vytvořit knihovnu opakovaně použitelných promptů, které pomáhají zajistit konzistentní uživatelskou zkušenost **programově** ve velkém měřítku.

Skutečná hodnota šablon nakonec spočívá v možnosti vytvářet a publikovat _knihovny promptů_ pro konkrétní obory – šablona promptu je pak _optimalizována_ tak, aby odrážela kontext nebo příklady specifické pro danou aplikaci a poskytovala cílovému publiku relevantnější a přesnější odpovědi. Úložiště [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) je skvělým příkladem tohoto přístupu: shromažďuje knihovnu promptů pro oblast vzdělávání se zaměřením na klíčové cíle, jako je plánování výuky, tvorba osnov, doučování studentů atd.

## Podpůrný obsah

Pokud o tvorbě promptů uvažujeme jako o spojení pokynu (úlohy) a cíle (hlavního obsahu), pak _sekundární obsah_ představuje dodatečný kontext, který poskytujeme, abychom nějakým způsobem **ovlivnili výstup**. Může jít o parametry ladění, pokyny k formátování, taxonomie témat atd., které modelu mohou pomoci _přizpůsobit_ odpověď požadovaným cílům nebo očekáváním uživatele.

Například máme katalog kurzů s rozsáhlými metadaty (názvem, popisem, úrovní, značkami metadat, lektorem atd.) o všech dostupných kurzech v osnovách:

- můžeme zadat pokyn „shrnout katalog kurzů pro podzim 2023“
- můžeme pomocí hlavního obsahu uvést několik příkladů požadovaného výstupu
- můžeme pomocí sekundárního obsahu určit 5 nejdůležitějších „značek“.

Model pak může vytvořit shrnutí ve formátu znázorněném na příkladech – pokud má však výsledek více značek, může upřednostnit těch 5 značek určených v sekundárním obsahu.

---

<!--
LESSON TEMPLATE:
Tato lekce by měla pokrýt základní koncept #1.
Upevněte si koncept pomocí příkladů a odkazů.

KONCEPT #3:
Techniky promptování.
Jaké jsou základní techniky promptování?
Ukažme si je na několika cvičeních.
-->

## Osvědčené postupy při tvorbě promptů

Teď, když víme, jak lze prompty _vytvářet_, můžeme začít přemýšlet o tom, jak je _navrhovat_ v souladu s osvědčenými postupy. Můžeme na to nahlížet ze dvou hledisek – mít správné _nastavení mysli_ a uplatňovat správné _techniky_.

### Správné nastavení mysli při tvorbě promptů

Tvorba promptů je proces založený na pokusech a omylech, proto mějte na paměti tři obecné zásady:

1. **Záleží na znalosti domény.** Přesnost a relevance odpovědi závisí na _doméně_ dané aplikace nebo uživatele. Využijte svou intuici a odbornost v dané doméně a dále **přizpůsobte techniky** . Můžete například v systémových promptech definovat _osobnosti specifické pro danou doménu_ nebo v uživatelských promptech používat _šablony specifické pro danou doménu_ . Poskytněte doplňující obsah, který odráží kontext dané domény, nebo použijte _vodítka a příklady specifické pro danou doménu_ a naveďte tak model k obvyklým způsobům použití.

2. **Záleží na znalosti modelu.** Víme, že modely jsou ze své podstaty stochastické. Jednotlivé implementace modelů se ale mohou lišit také použitou trénovací datovou sadou, tedy (předtrénovanými znalostmi), poskytovanými možnostmi (například prostřednictvím API nebo SDK) a typem obsahu, pro který jsou optimalizovány (například kód, obrázky nebo text). Seznamte se se silnými stránkami a omezeními používaného modelu a využijte tyto znalosti k tomu, abyste _upřednostnili úlohy_ nebo vytvořili _přizpůsobené šablony_ optimalizované pro možnosti daného modelu.

3. **Záleží na iteraci a ověřování.** Modely se rychle vyvíjejí a s nimi i techniky tvorby promptů. Jako odborník na danou doménu můžete mít další kontext nebo kritéria pro _svou_ konkrétní aplikaci, která se nemusí vztahovat na širší komunitu. Pomocí nástrojů a technik tvorby promptů urychlete přípravu promptů a poté výsledky opakovaně upravujte a ověřujte s využitím vlastní intuice a odborných znalostí dané domény. Zaznamenávejte své poznatky a vytvořte **znalostní bázi** (například knihovnu promptů) kterou mohou ostatní využít jako nový výchozí bod a v budoucnu tak rychleji provádět další iterace.

## Osvědčené postupy

Nyní se podívejme na běžné osvědčené postupy, které doporučují odborníci z [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) a [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Co                              | Proč                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Vyhodnocujte nejnovější modely.       | Nové generace modelů pravděpodobně nabídnou lepší funkce a kvalitu, mohou však být také dražší. Vyhodnoťte jejich dopad a poté se rozhodněte, zda na ně přejít.                                                                                |
| Oddělujte pokyny a kontext   | Zjistěte, zda váš poskytovatel/modelu definuje _oddělovače_ pro jasnější rozlišení pokynů, primárního a sekundárního obsahu. Modely tak mohou přesněji přiřazovat váhu jednotlivým tokenům.                                                         |
| Buďte konkrétní a jasní             | Uveďte více podrobností o požadovaném kontextu, výsledku, délce, formátu, stylu atd. Zlepšíte tak kvalitu i konzistenci odpovědí. Osvědčené postupy zaznamenávejte do opakovaně použitelných šablon.                                                          |
| Buďte popisní a používejte příklady      | Modely mohou lépe reagovat na přístup „ukaž a vysvětli“. Začněte `zero-shot` přístupem, při kterém zadáte pokyn (ale neuvedete žádné příklady) a poté vyzkoušejte `few-shot` vylepšení v podobě několika příkladů požadovaného výstupu. Používejte analogie. |
| Pomocí vodítek navažte generování | Nasměrujte model k požadovanému výsledku tím, že mu nabídnete úvodní slova nebo fráze, od kterých může při tvorbě odpovědi začít.                                                                                                               |
| Zdůrazněte důležité pokyny                       | Někdy může být potřeba modelu některé věci zopakovat. Pokyny uveďte před hlavním obsahem i po něm, zkombinujte pokyn s vodítkem a podobně. Zkoušejte různé možnosti a ověřujte, co funguje.                                                         |
| Na pořadí záleží                     | Pořadí, v jakém modelu předkládáte informace, může ovlivnit výstup, a to i u příkladů pro učení, protože model upřednostňuje novější informace. Vyzkoušejte různé možnosti a zjistěte, co funguje nejlépe.                                                               |
| Dejte modelu možnost odmítnout           | Dejte modelu _záložní_ odpověď, kterou může poskytnout, pokud z nějakého důvodu nedokáže úlohu splnit. Tím lze snížit pravděpodobnost, že model vygeneruje nepravdivé nebo smyšlené odpovědi.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Stejně jako u každého osvědčeného postupu mějte na paměti, že _výsledky se mohou lišit_ v závislosti na modelu, úloze a doméně. Berte tyto postupy jako výchozí bod a zkoušejte, co vám funguje nejlépe. Jakmile budou k dispozici nové modely a nástroje, průběžně znovu vyhodnocujte svůj postup při tvorbě promptů se zaměřením na škálovatelnost procesu a kvalitu odpovědí.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Úkol

Gratulujeme! Dostali jste se na konec lekce! Je čas ověřit některé z těchto konceptů a technik na skutečných příkladech!

V našem úkolu budeme pracovat s Jupyter Notebookem obsahujícím interaktivní cvičení. Notebook můžete také rozšířit o vlastní buňky Markdown a Code a samostatně zkoumat různé myšlenky a techniky.

### Začněte vytvořením forku repozitáře a pak

- (Doporučeno) Spusťte GitHub Codespaces
- (Případně) Naklonujte repozitář do svého zařízení a použijte ho s Docker Desktop
- (Případně) Otevřete Notebook v preferovaném prostředí pro spouštění Notebooků.

### Poté nastavte proměnné prostředí

- Zkopírujte `.env.copy` soubor v kořenovém adresáři repozitáře do `.env` a vyplňte `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_DEPLOYMENT` hodnoty. Vraťte se do části [Výukové prostředí](#learning-sandbox) a zjistěte, jak na to.

### Poté otevřete Jupyter Notebook

- Vyberte jádro prostředí. Pokud používáte možnost 1 nebo 2, vyberte **Python (kurzu GenAI)**, jádro Python 3.14.11 poskytované vývojovým kontejnerem.

Nyní můžete spustit cvičení. Pamatujte, že zde nejsou žádné _správné ani špatné_ odpovědi – cílem je zkoumat různé možnosti metodou pokusů a omylů a získávat cit pro to, co funguje u konkrétního modelu a aplikační domény.

_Proto tato lekce neobsahuje části s řešením v podobě kódu. Notebook místo toho obsahuje buňky Markdown s názvem „Moje řešení:“, které ukazují jeden příklad výstupu pro srovnání._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Ověření znalostí

Který z následujících promptů odpovídá rozumným osvědčeným postupům?

1. Ukaž mi obrázek červeného auta
2. Ukaž mi obrázek červeného Volva XC90 zaparkovaného u útesu při západu slunce
3. Ukaž mi obrázek červeného Volva XC90

A: 2, je to nejlepší prompt, protože uvádí podrobnosti o tom, „co“ má být na obrázku, a je konkrétní (nejde jen o libovolné auto, ale o konkrétní značku a model) a popisuje také celkové prostředí. Další nejlepší je možnost 3, protože také obsahuje mnoho podrobností.

## 🚀 Výzva

Zkuste u promptu využít techniku „vodítka“: Dokončete větu „Ukaž mi obrázek červeného auta značky Volvo a “. Jak model odpoví a jak byste prompt vylepšili?

## Skvělá práce! Pokračujte v učení

Chcete se dozvědět více o různých konceptech tvorby promptů? Přejděte na stránku [Další vzdělávání](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a najděte další skvělé zdroje k tomuto tématu.

Přejděte k lekci 5, kde se podíváme na [pokročilé techniky promptování](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->