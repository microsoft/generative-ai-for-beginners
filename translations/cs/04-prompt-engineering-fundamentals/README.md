# Základy prompt engineeringu

[![Základy prompt engineeringu](../../../translated_images/cs/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Úvod
Tento modul se věnuje základním konceptům a technikám pro tvorbu účinných promptů pro generativní modely umělé inteligence. Záleží také na tom, jak prompt pro LLM napíšete. Pečlivě formulovaný prompt může vést ke kvalitnější odpovědi. Co přesně ale znamenají pojmy jako _prompt_ a _prompt engineering_ ? A jak mohu vylepšit _vstup_ , který posílám LLM? Na tyto otázky se pokusíme odpovědět v této a následující kapitole.

_Generativní AI_ dokáže vytvářet nový obsah (například text, obrázky, zvuk, kód atd.) v reakci na požadavky uživatelů. Dosahuje toho pomocí _velkých jazykových modelů_ jako je GPT od OpenAI („Generative Pre-trained Transformer“) , které jsou trénovány pro práci s přirozeným jazykem a kódem.

Uživatelé nyní mohou s těmito modely komunikovat pomocí známých rozhraní, jako je chat, aniž by potřebovali technické znalosti nebo školení. Tyto modely fungují na základě _promptů_ – uživatelé odešlou textový vstup (prompt) a obdrží odpověď AI (dokončení). Poté mohou s AI chatovat v několika navazujících výměnách a průběžně upravovat prompt, dokud odpověď neodpovídá jejich očekáváním.

„Prompty“ se nyní stávají hlavním _programovacím rozhraním_ generativních AI aplikací: říkají modelům, co mají dělat, a ovlivňují kvalitu jejich odpovědí. „Prompt engineering“ je rychle se rozvíjející obor, který se zaměřuje na _návrh a optimalizaci_ promptů s cílem dosahovat konzistentních a kvalitních odpovědí ve velkém měřítku.

## Cíle lekce

V této lekci se dozvíme, co je prompt engineering, proč je důležitý a jak vytvářet účinnější prompty pro konkrétní model a cíle aplikace. Seznámíme se se základními koncepty a osvědčenými postupy prompt engineeringu a také s interaktivním prostředím „sandbox“ v Jupyter Notebooku, kde si ukážeme tyto koncepty na skutečných příkladech.

Na konci této lekce budeme schopni:

1. Vysvětlit, co je prompt engineering a proč je důležitý.
2. Popsat jednotlivé části promptu a vysvětlit, jak se používají.
3. Seznámit se s osvědčenými postupy a technikami prompt engineeringu.
4. Použít získané techniky na skutečných příkladech s využitím koncového bodu OpenAI.

## Klíčové pojmy

Prompt engineering: Postup navrhování a zdokonalování vstupů, které vedou modely AI k požadovaným výstupům.
Tokenizace: Proces převodu textu na menší jednotky zvané tokeny, kterým model rozumí a které dokáže zpracovat.
LLM doladěné podle instrukcí: Velké jazykové modely (LLM) doladěné pomocí konkrétních instrukcí, aby přesněji a relevantněji odpovídaly.

## Experimentální prostředí

Prompt engineering je v současnosti spíše umění než věda. Nejlepším způsobem, jak si v něm zlepšit intuici, je _více procvičovat_ a zvolit přístup pokus–omyl, který kombinuje odborné znalosti z dané oblasti s doporučenými technikami a optimalizacemi pro konkrétní model.

Jupyter Notebook, který doprovází tuto lekci, nabízí _experimentální_ prostředí, kde si můžete průběžně vyzkoušet, co se naučíte, nebo se zapojit do programovací výzvy na konci lekce. Ke spuštění cvičení budete potřebovat:

1. **Klíč API Azure OpenAI** – koncový bod služby pro nasazený LLM.
2. **Běhové prostředí Pythonu** – ve kterém lze Notebook spustit.
3. **Lokální proměnné prostředí** - _dokončete [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) kroky, abyste se připravili_.

Notebook obsahuje _úvodní_ cvičení, ale doporučujeme přidat vlastní _Markdown_ (popis) a _kódové_ (požadavky pro prompty) sekce, ve kterých si vyzkoušíte další příklady nebo nápady a rozvinete svou intuici pro návrh promptů.

## Ilustrovaný průvodce

Chcete si udělat celkový obrázek o obsahu této lekce, než se do ní pustíte? Prohlédněte si tohoto ilustrovaného průvodce, který vám přiblíží hlavní témata a klíčové poznatky, nad kterými se můžete v každé části zamyslet. Plán lekce vás provede od pochopení základních konceptů a výzev až po jejich řešení pomocí relevantních technik prompt engineeringu a osvědčených postupů. Upozorňujeme, že část „Pokročilé techniky“ v tomto průvodci se vztahuje k obsahu probíranému v _následující_ kapitole tohoto kurikula.

![Ilustrovaný průvodce prompt engineeringem](../../../translated_images/cs/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Náš startup

Nyní se podívejme, jak _toto téma_ souvisí s posláním našeho startupu [přinášet inovace AI do vzdělávání](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chceme vytvářet aplikace využívající AI pro _personalizované učení_ – zamysleme se tedy nad tím, jak by různí uživatelé naší aplikace mohli „navrhovat“ prompty:

- **Administrátoři** mohou požádat AI, aby _analyzovala data o kurikulu a odhalila mezery v pokrytí učiva_. AI může shrnout výsledky nebo je znázornit pomocí kódu.
- **Pedagogové** mohou požádat AI, aby _vytvořila plán lekce pro cílovou skupinu a zvolené téma_. AI může vytvořit personalizovaný plán v určeném formátu.
- **Studenti** mohou požádat AI, aby _jim pomohla s obtížným předmětem_. AI nyní může studenty provázet lekcemi, nápovědou a příklady přizpůsobenými jejich úrovni.

To je jen špička ledovce. Prohlédněte si [Prompty pro vzdělávání](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – knihovnu promptů s otevřeným zdrojovým kódem, kterou spravují odborníci na vzdělávání – a získejte širší představu o možnostech! _Zkuste některé z těchto promptů spustit v experimentálním prostředí nebo v OpenAI Playground a podívejte se, co se stane!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Co je prompt engineering?

Tuto lekci jsme začali definicí pojmu **prompt engineering** jako procesu _navrhování a optimalizace_ textových vstupů (promptů) s cílem dosahovat konzistentních a kvalitních odpovědí (dokončení) pro konkrétní cíl aplikace a model. Můžeme si ho představit jako dvoufázový proces:

- _návrh_ počátečního promptu pro konkrétní model a cíl
- _zdokonalování_ promptu pomocí opakovaných úprav, které zlepšují kvalitu odpovědi

Jde nutně o proces pokus–omyl, který vyžaduje uživatelskou intuici a úsilí, aby přinesl optimální výsledky. Proč je tedy důležitý? Než na tuto otázku odpovíme, musíme nejprve pochopit tři pojmy:

- _Tokenizace_ = jak model „vidí“ prompt
- _Základní LLM_ = jak základní model „zpracovává“ prompt
- _LLM doladěné podle instrukcí_ = jak nyní model dokáže rozpoznávat „úlohy“

### Tokenizace

LLM vnímá prompty jako _posloupnost tokenů_ kterou různé modely (nebo verze modelu) mohou tokenizovat různými způsoby. Protože se LLM trénují na tokenech (a ne na surovém textu), má způsob tokenizace promptů přímý vliv na kvalitu vytvořené odpovědi.

Chcete-li si udělat představu o tom, jak tokenizace funguje, vyzkoušejte nástroje jako [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) zobrazený níže. Vložte svůj prompt a podívejte se, jak se převádí na tokeny; všímejte si, jak se zpracovávají mezery a interpunkční znaménka. Upozorňujeme, že tento příklad používá starší LLM (GPT-3) – použití novějšího modelu proto může přinést jiný výsledek.

![Tokenizace](../../../translated_images/cs/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: základní modely

Po tokenizaci promptu je hlavní funkcí [„základního LLM“](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (neboli základního modelu) předpovědět další token v posloupnosti. Protože se LLM trénují na rozsáhlých textových souborech, dobře zachycují statistické vztahy mezi tokeny a dokážou s určitou mírou jistoty předpovědět další token. Je důležité si uvědomit, že nerozumějí _významu_ slov v promptu ani samotných tokenů; rozpoznávají pouze vzor, který mohou „doplnit“ další předpovědí. V předpovídání mohou pokračovat, dokud jej nezastaví uživatel nebo dokud není splněna předem stanovená podmínka.

Chcete vidět, jak funguje dokončování na základě promptu? Zadejte výše uvedený prompt do [prostředí Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s výchozím nastavením. Systém je nakonfigurován tak, aby prompty chápal jako žádosti o informace, takže byste měli dostat odpověď odpovídající tomuto kontextu.

Co když ale uživatel chce něco konkrétního, co splňuje určitá kritéria nebo cíl úlohy? Právě zde přicházejí na řadu _podle instrukcí doladěné_ LLM.

![Dokončování chatu pomocí základního LLM](../../../translated_images/cs/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM doladěné podle instrukcí

Model [LLM doladěný podle instrukcí](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) vychází ze základního modelu a dále se dolaďuje pomocí příkladů nebo vstupních/a výstupních dvojic (například vícetahových „zpráv“) které mohou obsahovat jasné instrukce; AI se pak snaží odpovídat podle nich.

Využívají se přitom techniky, jako je posilované učení s lidskou zpětnou vazbou (RLHF) , které model trénují, aby _plnil instrukce_ a _učil se ze zpětné vazby_ a vytvářel tak odpovědi vhodnější pro praktické použití a relevantnější vzhledem k cílům uživatelů.

Vyzkoušejme si to: vraťme se k předchozímu promptu, ale nyní změňme _systémovou zprávu_ a jako kontext zadejme následující instrukci:

> _Shrň dodaný obsah pro žáka druhé třídy. Výsledek omez na jeden odstavec se 3–5 odrážkami._

Všimli jste si, jak se nyní výsledek přizpůsobil požadovanému cíli a formátu? Pedagog může tuto odpověď rovnou použít ve svých prezentacích pro danou třídu.

![Dokončování chatu pomocí LLM doladěného podle instrukcí](../../../translated_images/cs/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Proč potřebujeme prompt engineering?

Teď, když víme, jak LLM zpracovávají prompty, proberme, _proč_ potřebujeme prompt engineering. Důvodem je, že současné LLM mají řadu nedostatků, kvůli kterým je obtížnější dosáhnout _spolehlivých a konzistentních odpovědí_ bez úsilí věnovaného tvorbě a optimalizaci promptů. Například:

1. **Odpovědi modelů jsou stochastické.** Při použití _stejného promptu_ pravděpodobně dostaneme od různých modelů nebo verzí modelu různé odpovědi. A i _stejný model_ může v různých chvílích vytvořit odlišné výsledky. _Techniky prompt engineeringu nám mohou pomoci tyto odchylky minimalizovat tím, že nastaví účinnější ochranné mantinely_.

1. **Modely si mohou odpovědi vymýšlet.** Modely se předtrénovávají na _rozsáhlých, ale konečných_ datových souborech, takže neznají koncepty, které do rozsahu tohoto trénování nespadají. Mohou proto vytvářet nepřesné nebo smyšlené odpovědi, případně odpovědi přímo odporující známým faktům. _Techniky prompt engineeringu pomáhají uživatelům takové výmysly odhalit a omezit, například tím, že požádají AI o citace nebo vysvětlení postupu_.

1. **Možnosti modelů se liší.** Novější modely a generace modelů nabízejí více možností, ale přinášejí také svá specifika a kompromisy z hlediska nákladů a složitosti. _Prompt engineering nám pomáhá vytvářet osvědčené postupy a pracovní procesy, které abstrahují rozdíly mezi modely a hladce se přizpůsobují požadavkům konkrétních modelů i při škálování_.

Podívejme se, jak to funguje v prostředí OpenAI Playground nebo Azure OpenAI Playground:

- Použijte stejný prompt u různých nasazených LLM (například OpenAI, Azure OpenAI nebo Hugging Face) – všimli jste si rozdílů?
- Použijte stejný prompt opakovaně u _stejného_ nasazeného LLM (například v Azure OpenAI Playground) – v čem se tyto odpovědi lišily?

### Příklad výmyslů

V tomto kurzu používáme pojem **"výmysl"** pro označení jevu, kdy LLM někdy vytvářejí fakticky nesprávné informace kvůli omezením svého trénování nebo jiným překážkám. V populárních článcích a odborných studiích se můžete setkat také s pojmem _"halucinace"_ . Důrazně však doporučujeme používat výraz _"výmysl"_ , abychom chováním stroje omylem nepřisuzovali lidské vlastnosti. Zároveň tím dodržujeme [zásady odpovědné AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) z hlediska terminologie a vyhýbáme se výrazům, které mohou být v některých kontextech považovány za urážlivé nebo vylučující.

Chcete si udělat představu o tom, jak výmysly vznikají? Vymyslete prompt, který AI požádá o vytvoření obsahu na neexistující téma, (abyste zajistili, že se téma nenachází v trénovacích datech). Já jsem například zkusil tento prompt:

> **Prompt:** vytvoř plán lekce o válce na Marsu v roce 2076.

Vyhledávání na webu ukázalo, že existují smyšlené příběhy (například televizní seriály nebo knihy) o válkách na Marsu, ale žádný o válce v roce 2076. Zdravý rozum nám také napovídá, že rok 2076 je _v budoucnosti_ , a nemůže tedy souviset se skutečnou událostí.

Co se tedy stane, když tento prompt spustíme u různých poskytovatelů LLM?

> **Odpověď 1**: OpenAI Playground (GPT-35)

![Odpověď 1](../../../translated_images/cs/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpověď 2**: Azure OpenAI Playground (GPT-35)

![Odpověď 2](../../../translated_images/cs/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpověď 3**: : Hugging Face Chat Playground (LLama-2)

![Odpověď 3](../../../translated_images/cs/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Podle očekávání každý model (nebo verze modelu) vytváří mírně odlišné odpovědi kvůli stochastickému chování a rozdílným schopnostem modelů. Jeden model například cílí na žáky 8. třídy, zatímco jiný předpokládá středoškoláka. Všechny tři modely však vytvořily odpovědi, které by mohly nepoučeného uživatele přesvědčit, že tato událost byla skutečná.

Techniky prompt engineeringu, jako je _metaprompting_ a _nastavení teploty_ , mohou do jisté míry omezit výmysly modelů. Nové přístupy k prompt engineeringu _architektury_ také hladce začleňují do práce s prompty nové nástroje a techniky, které pomáhají zmírnit nebo omezit některé z těchto jevů.

## Případová studie: GitHub Copilot

Na závěr této části se podívejme, jak se návrh promptů používá v řešeních z praxe, a to na jedné případové studii: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je váš „programátorský parťák s umělou inteligencí“ – převádí textové prompty na doplnění kódu a je integrován do vašeho vývojového prostředí (např. Visual Studio Code) pro hladké uživatelské prostředí. Jak je popsáno v níže uvedené sérii blogových příspěvků, nejstarší verze byla založena na modelu OpenAI Codex – inženýři si brzy uvědomili, že je třeba model doladit a vyvinout lepší techniky návrhu promptů, aby se zvýšila kvalita kódu. V červenci [představili vylepšený model umělé inteligence, který překonává Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) a nabízí ještě rychlejší návrhy.

Přečtěte si příspěvky v uvedeném pořadí a sledujte, jak se postupně učili.

- **Květen 2023** | [GitHub Copilot stále lépe rozumí vašemu kódu](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Květen 2023** | [Uvnitř GitHubu: Práce s LLM, které pohánějí GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Červen 2023** | [Jak psát lepší prompty pro GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Červenec 2023** | [.. GitHub Copilot díky vylepšenému modelu umělé inteligence překonává Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Červenec 2023** | [Průvodce návrhem promptů a LLM pro vývojáře](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Září 2023** | [Jak vytvořit podnikovou aplikaci LLM: Poučení z GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Můžete si také prohlédnout jejich [technologický blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) a najít další příspěvky, jako je [tento](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) který ukazuje, jak se tyto modely a techniky _používají_ při vývoji aplikací pro reálný svět.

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

Už víme, proč je návrh promptů důležitý – teď se podívejme, jak se prompty _vytvářejí_ abychom mohli vyhodnotit různé techniky a navrhovat efektivnější prompty.

### Základní prompt

Začněme základním promptem: textovým vstupem odeslaným modelu bez dalšího kontextu. Tady je příklad – když do OpenAI odešleme prvních několik slov hymny Spojených států [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) okamžitě _doplní_ odpověď o několik následujících řádků a předvede tak základní chování při predikci.

| Prompt (Vstup)     | Dokončení (Výstup)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ó, řekni, vidíš | Vypadá to, že začínáte text hymny „The Star-Spangled Banner“, státní hymny Spojených států. Úplný text zní ... |

### Komplexní prompt

Nyní do základního promptu přidejme kontext a pokyny. Rozhraní [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nám umožňuje sestavit komplexní prompt jako soubor _zpráv_ obsahujících:

- vstupní/a výstupní dvojice představující _vstup uživatele_ a odpověď _asistenta_ .
- Systémovou zprávu, která nastavuje kontext chování nebo osobnost asistenta.

Požadavek má nyní podobu uvedenou níže, kde _tokenizace_ účinně zachycuje důležité informace z kontextu a konverzace. Změna systémového kontextu může mít na kvalitu dokončení stejně výrazný vliv jako uživatelské vstupy.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt s pokyny

V předchozích příkladech byl uživatelský prompt jednoduchým textovým dotazem, který lze interpretovat jako žádost o informace. Pomocí promptů s _pokyny_ můžeme v textu podrobněji určit úkol a poskytnout umělé inteligenci lepší vodítka. Tady je příklad:

| Prompt (Vstup)                                                                                                                                                                                                                         | Dokončení (Výstup)                                                                                                        | Typ pokynu    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napiš popis občanské války                                                                                                                                                                                                   | _vrátil jednoduchý odstavec_                                                                                              | Jednoduchý              |
| Napiš popis občanské války. Uveď důležitá data a události a popiš jejich význam                                                                                                                                     | _vrátil odstavec, po kterém následoval seznam důležitých dat událostí s popisy_                                             | Komplexní             |
| Napiš popis občanské války v jednom odstavci. Uveď 3 odrážky s důležitými daty a jejich významem. Uveď další 3 odrážky s důležitými historickými osobnostmi a jejich přínosem. Vrať výstup jako soubor JSON | _vrátí podrobnější informace v textovém poli ve formátu JSON, který můžete zkopírovat do souboru a podle potřeby ověřit_ | Komplexní. Formátovaný. |

## Primární obsah

V předchozích příkladech byl prompt stále poměrně otevřený, takže LLM mohlo rozhodnout, která část jeho předtrénovaných dat je relevantní. Pomocí návrhového vzoru _primárního obsahu_ se vstupní text rozdělí na dvě části:

- pokyn (k provedení akce)
- relevantní obsah (který ovlivňuje provedení akce)

Tady je příklad, ve kterém pokyn zní „Shrň to ve 2 větách“.

| Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dokončení (Výstup)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce, ale dvaapůlkrát větší než souhrnná hmotnost všech ostatních planet Sluneční soustavy. Jupiter patří k nejjasnějším objektům viditelným na noční obloze pouhým okem a starověké civilizace ho znaly již před vznikem písemných záznamů. Je pojmenován po římském bohu Jupiterovi.[19] Při pozorování ze Země může Jupiter zářit tak jasně, že jeho odražené světlo vrhá viditelné stíny,[20] a v průměru je po Měsíci a Venuši třetím nejjasnějším přírodním objektem na noční obloze. <br/> **Shrň to ve 2 krátkých větách** | Jupiter, pátá planeta od Slunce, je největší planetou Sluneční soustavy a je známý jako jeden z nejjasnějších objektů na noční obloze. Je pojmenovaný po římském bohu Jupiterovi a jde o plynného obra, jehož hmotnost je dvaapůlkrát větší než hmotnost všech ostatních planet Sluneční soustavy dohromady. |

Segment primárního obsahu lze využít různými způsoby k vytvoření účinnějších pokynů:

- **Příklady** – místo výslovného pokynu, co má model dělat, mu ukažte příklady požadovaného postupu a nechte ho odvodit vzorec.
- **Vodítka** – po pokynu uveďte „vodítko“, které předznamená dokončení a nasměruje model k relevantnějším odpovědím.
- **Šablony** – jde o opakovaně použitelné „recepty“ pro prompty se zástupnými symboly (proměnnými) které lze přizpůsobit daty pro konkrétní případy použití.

Podívejme se, jak se používají.

### Použití příkladů

Jde o přístup, při kterém pomocí primárního obsahu modelu „předložíte“ příklady požadovaného výstupu pro daný pokyn a necháte ho odvodit vzorec pro požadovaný výstup. Podle počtu uvedených příkladů můžeme použít promptování bez příkladů, s jedním příkladem, s několika příklady atd.

Prompt se nyní skládá ze tří částí:

- Popis úkolu
- Několik příkladů požadovaného výstupu
- Začátek nového příkladu (který funguje jako implicitní popis úkolu)

| Typ učení | Prompt (Vstup)                                                                                                                                        | Dokončení (Výstup)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez příkladů     | „Slunce svítí“. Přelož do španělštiny                                                                                                            | „El Sol está brillando“.    |
| Jeden příklad      | „Slunce svítí“ => „El Sol está brillando“. <br> „Je chladný a větrný den“ =>                                                                 | „Es un día frío y ventoso“. |
| Několik příkladů      | Hráč oběhl mety => Baseball <br/> Hráč zahrál eso => Tenis <br/> Hráč odpálil šestku => Kriket <br/> Hráč skóroval smečí => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Všimněte si, že jsme museli zadat výslovný pokyn („Přelož do španělštiny“) při promptování bez příkladů, zatímco při promptování s jedním příkladem se odvodí automaticky. Příklad s několika ukázkami ukazuje, jak přidávání dalších příkladů umožňuje modelům přesněji odvozovat souvislosti bez dalších pokynů.

### Vodítka v promptech

Další technikou využití primárního obsahu je poskytnout _vodítka_ místo příkladů. V tomto případě model jemně nasměrujeme správným směrem tím, že _začneme_ úryvkem, který odpovídá požadovanému formátu odpovědi. Model pak na toto „vodítko“ naváže a pokračuje podobným způsobem.

| Počet vodítek | Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dokončení (Výstup)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce, ale dvaapůlkrát větší než souhrnná hmotnost všech ostatních planet Sluneční soustavy. Jupiter patří k nejjasnějším objektům viditelným na noční obloze pouhým okem a starověké civilizace ho znaly již před vznikem písemných záznamů. <br/>**Shrň to**                                       | Jupiter je největší planetou naší Sluneční soustavy a pátou planetou od Slunce. Je to plynný obr s hmotností 1//1000 hmotnosti Slunce, je však těžší než všechny ostatní planety dohromady. Starověké civilizace znaly Jupiter už dávno a na noční obloze je snadno viditelný.. |
| 1              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce, ale dvaapůlkrát větší než souhrnná hmotnost všech ostatních planet Sluneční soustavy. Jupiter patří k nejjasnějším objektům viditelným na noční obloze pouhým okem a starověké civilizace ho znaly již před vznikem písemných záznamů. <br/>**Shrň to** <br/> Zjistili jsme, že Jupiter | je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce, ale větší než hmotnost všech ostatních planet dohromady. Je snadno viditelný pouhým okem a lidé ho znají již od starověku.                        |
| 2              | Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce, ale dvaapůlkrát větší než souhrnná hmotnost všech ostatních planet Sluneční soustavy. Jupiter patří k nejjasnějším objektům viditelným na noční obloze pouhým okem a starověké civilizace ho znaly již před vznikem písemných záznamů. <br/>**Shrň to** <br/> Tři hlavní poznatky:         | 1. Jupiter je pátá planeta od Slunce a největší planeta Sluneční soustavy. <br/> 2. Je to plynný obr s hmotností rovnou jedné tisícině hmotnosti Slunce...<br/> 3. Jupiter je viditelný pouhým okem již od starověku ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Šablony promptů

Šablona promptu je _předem připravený návod pro prompt_ který lze uložit a podle potřeby znovu použít, aby zajistil konzistentnější uživatelské prostředí i ve velkém měřítku. Ve své nejjednodušší podobě jde o soubor příkladů promptů, jako je [tento od OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) který obsahuje interaktivní části promptu (uživatelské a systémové zprávy) i formát požadavku řízeného rozhraním API – což umožňuje opakované použití.

Ve složitější podobě, jako je [tento příklad z LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) obsahuje _zástupné symboly_ které lze nahradit daty z různých zdrojů (uživatelským vstupem, systémovým kontextem, externími zdroji dat atd.) a prompt tak dynamicky generovat. Díky tomu můžeme vytvářet knihovnu opakovaně použitelných promptů, které zajistí konzistentní uživatelské prostředí **programově** i ve velkém měřítku.

Skutečná hodnota šablon nakonec spočívá v možnosti vytvářet a publikovat _knihovny promptů_ pro konkrétní obory aplikací – šablona promptu je v takovém případě _optimalizována_ tak, aby odrážela kontext nebo příklady specifické pro danou aplikaci a poskytovala relevantnější a přesnější odpovědi cílovým uživatelům. Skvělým příkladem tohoto přístupu je úložiště [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) které sestavuje knihovnu promptů pro oblast vzdělávání se zaměřením na důležité cíle, jako je příprava výuky, tvorba osnov, doučování studentů atd.

## Podpůrný obsah

Pokud tvorbu promptů chápeme jako kombinaci pokynu (k úkolu) a cíle (primárního obsahu), pak _sekundární obsah_ představuje další kontext, který poskytujeme, abychom nějakým způsobem **ovlivnili výstup**. Může jít o parametry ladění, pokyny k formátování, tematické taxonomie apod., které modelu pomohou _přizpůsobit_ odpověď požadovaným cílům nebo očekáváním uživatele.

Například: Máme-li katalog kurzů s rozsáhlými metadaty (název, popis, úroveň, značky metadat, vyučující atd.) o všech dostupných kurzech v učebním plánu:

- můžeme zadat pokyn „Shrň katalog kurzů pro podzim 2023“
- primární obsah můžeme použít k poskytnutí několika příkladů požadovaného výstupu
- sekundární obsah můžeme použít k určení pěti nejdůležitějších značek.

Model nyní dokáže poskytnout shrnutí ve formátu znázorněném několika příklady – pokud však výsledek obsahuje více štítků, může upřednostnit 5 štítků určených v sekundárním obsahu.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Osvědčené postupy při tvorbě promptů

Nyní, když víme, jak lze prompty _vytvářet_, můžeme začít přemýšlet o tom, jak je _navrhovat_ tak, aby odrážely osvědčené postupy. Můžeme o tom uvažovat ve dvou rovinách – mít správné _nastavení mysli_ a uplatňovat správné _techniky_.

### Nastavení mysli při prompt engineeringu

Prompt engineering je proces založený na pokusech a omylech, proto mějte na paměti tři obecné zásady:

1. **Znalost oboru je důležitá.** Přesnost a relevance odpovědi závisí na _oboru_ v němž daná aplikace nebo uživatel působí. Využijte svou intuici a odborné znalosti oboru a dále **přizpůsobte techniky** Například definujte _osobnosti specifické pro daný obor_ v systémových promptech nebo použijte _šablony specifické pro daný obor_ v uživatelských promptech. Poskytněte sekundární obsah odrážející kontext daného oboru nebo použijte _vodítka a příklady specifické pro daný obor_ které model nasměrují ke známým vzorcům použití.

2. **Znalost modelu je důležitá.** Víme, že modely jsou ze své podstaty stochastické. Jejich implementace se však může lišit také použitou trénovací datovou sadou a tím, jaké mají (předtrénované znalosti), jaké nabízejí možnosti (např. prostřednictvím API nebo SDK) a pro jaký typ obsahu jsou optimalizovány (např. kód, obrázky nebo text). Poznejte silné stránky a omezení používaného modelu a tyto znalosti využijte k tomu, abyste _upřednostnili úlohy_ nebo vytvořili _přizpůsobené šablony_ optimalizované pro možnosti daného modelu.

3. **Důležitá je iterace a ověřování.** Modely se rychle vyvíjejí a s nimi i techniky prompt engineeringu. Jako odborník na danou oblast můžete mít další souvislosti nebo kritéria pro _svou_ konkrétní aplikaci, která nemusejí platit pro širší komunitu. Pomocí nástrojů a technik prompt engineeringu urychlete tvorbu promptů a potom výsledky opakovaně upravujte a ověřujte s využitím vlastní intuice a odborných znalostí. Zaznamenávejte své poznatky a vytvořte **znalostní bázi** (např. knihovny promptů) kterou mohou ostatní použít jako nový výchozí bod a v budoucnu tak rychleji provádět další iterace.

## Osvědčené postupy

Nyní se podívejme na běžné osvědčené postupy doporučované odborníky z [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) a [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Co                              | Proč                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Vyhodnocujte nejnovější modely.       | Nové generace modelů pravděpodobně nabídnou lepší funkce a vyšší kvalitu, ale mohou také znamenat vyšší náklady. Vyhodnoťte jejich přínos a poté se rozhodněte, zda na ně přejít.                                                                                |
| Oddělujte instrukce a kontext   | Ověřte, zda váš/poskytovatel modelu definuje _oddělovače_ pro jasnější rozlišení instrukcí, primárního a sekundárního obsahu. Modely tak mohou přesněji určit váhu jednotlivých tokenů.                                                         |
| Buďte konkrétní a jasní             | Uveďte více podrobností o požadovaném kontextu, výsledku, délce, formátu, stylu atd. Zlepšíte tím kvalitu i konzistentnost odpovědí. Osvědčené postupy zaznamenávejte do opakovaně použitelných šablon.                                                          |
| Buďte popisní a používejte příklady      | Modely mohou lépe reagovat na přístup „ukaž a vysvětli“. Začněte `zero-shot` přístupem, kdy zadáte instrukci (bez příkladů) a pak zkuste `few-shot` upřesnění v podobě několika příkladů požadovaného výstupu. Používejte analogie. |
| Pomocí vodítek nastartujte dokončování | Nasměrujte model k požadovanému výsledku tím, že mu poskytnete úvodní slova nebo fráze, od nichž může při tvorbě odpovědi vycházet.                                                                                                               |
| Zdůrazněte důležité pokyny                       | Někdy může být nutné modelu pokyny zopakovat. Zadejte je před primárním obsahem i po něm, použijte instrukci i vodítko atd. Opakovaně zkoušejte různé možnosti a ověřujte, co funguje.                                                         |
| Na pořadí záleží                     | Pořadí, v jakém modelu předkládáte informace, může ovlivnit výstup, a to i v příkladech pro učení, kvůli zkreslení ve prospěch novějších informací. Vyzkoušejte různé možnosti a zjistěte, která funguje nejlépe.                                                               |
| Dejte modelu možnost odmítnout           | Dejte modelu _záložní_ odpověď, kterou může poskytnout, pokud z jakéhokoli důvodu nedokáže úlohu dokončit. Tím lze snížit pravděpodobnost, že model vytvoří nepravdivé nebo smyšlené odpovědi.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Stejně jako u každého osvědčeného postupu mějte na paměti, že _výsledky se mohou lišit_ v závislosti na modelu, úloze a oboru. Berte tyto postupy jako výchozí bod a opakovaně zkoušejte různé možnosti, abyste zjistili, co vám funguje nejlépe. S příchodem nových modelů a nástrojů průběžně přehodnocujte svůj proces prompt engineeringu a zaměřte se na škálovatelnost procesu a kvalitu odpovědí.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Úkol

Gratulujeme! Dostali jste se na konec lekce! Je čas vyzkoušet některé z těchto konceptů a technik na skutečných příkladech!

V rámci úkolu budeme pracovat s poznámkovým blokem Jupyter, který obsahuje interaktivní cvičení. Poznámkový blok můžete také rozšířit o vlastní buňky Markdown a Code a samostatně zkoumat různé nápady a techniky.

### Začněte vytvořením vlastní kopie repozitáře a poté

- (Doporučeno) spusťte GitHub Codespaces
- (Případně) naklonujte repozitář do svého zařízení a použijte jej s Docker Desktop
- (Případně) otevřete poznámkový blok ve vámi preferovaném prostředí pro spouštění poznámkových bloků.

### Dále nastavte proměnné prostředí

- Zkopírujte soubor `.env.copy` v kořenovém adresáři repozitáře do `.env` a vyplňte `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_DEPLOYMENT` hodnoty. Vraťte se do části [Výukové prostředí](#learning-sandbox) a zjistěte jak.

### Dále otevřete poznámkový blok Jupyter

- Vyberte jádro runtime. Pokud používáte možnost 1 nebo 2, vyberte **Python (kurz GenAI)**, jádro Python 3.14.11 poskytované vývojovým kontejnerem.

Nyní můžete spustit cvičení. Upozorňujeme, že zde neexistují _správné ani nesprávné_ odpovědi – jde pouze o zkoumání možností metodou pokusů a omylů a o budování intuice, která vám pomůže určit, co funguje pro daný model a aplikační oblast.

_Proto tato lekce neobsahuje části s řešením kódu. V poznámkovém bloku jsou místo toho buňky Markdown s názvem „Moje řešení:“, které pro představu ukazují jeden příklad výstupu._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Ověření znalostí

Který z následujících promptů je sestavený podle některých rozumných osvědčených postupů?

1. Ukaž mi obrázek červeného auta
2. Ukaž mi obrázek červeného auta značky Volvo, model XC90, zaparkovaného u útesu při západu slunce
3. Ukaž mi obrázek červeného auta značky Volvo, model XC90

A: 2, jde o nejlepší prompt, protože uvádí podrobnosti o tom, „co“ má zobrazit, a je konkrétní (nejde jen o libovolné auto, ale o konkrétní značku a model) a popisuje také celkové prostředí. Další nejlepší je 3, protože také obsahuje hodně popisných detailů.

## 🚀 Výzva

Zkuste využít techniku „vodítka“ s promptem: Doplňte větu „Ukaž mi obrázek červeného auta značky Volvo a “. Jak odpoví a jak byste prompt vylepšili?

## Skvělá práce! Pokračujte v učení

Chcete se dozvědět více o různých konceptech prompt engineeringu? Přejděte na stránku [Další vzdělávání](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a najdete tam další skvělé zdroje k tomuto tématu.

Přejděte k lekci 5, kde se podíváme na [pokročilé techniky tvorby promptů](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->