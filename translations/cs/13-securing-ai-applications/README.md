# Zabezpečení aplikací generativní AI

[![Zabezpečení aplikací generativní AI](../../../translated_images/cs/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Úvod

V této lekci se budeme věnovat:

- Zabezpečení v kontextu systémů AI.
- Běžným rizikům a hrozbám pro systémy AI.
- Metodám a aspektům zabezpečení systémů AI.

## Cíle výuky

Po dokončení této lekce budete rozumět:

- Hrozbám a rizikům pro systémy AI.
- Běžným metodám a postupům zabezpečení systémů AI.
- Tomu, jak může bezpečnostní testování zabránit neočekávaným výsledkům a ztrátě důvěry uživatelů.

## Co znamená zabezpečení v kontextu generativní AI?

S tím, jak technologie umělé inteligence (AI) a strojového učení (ML) stále více ovlivňují náš život, je zásadní chránit nejen údaje zákazníků, ale i samotné systémy AI. AI/a ML se stále častěji využívají k podpoře rozhodovacích procesů s vysokou hodnotou v odvětvích, kde může nesprávné rozhodnutí vést k závažným důsledkům.

Zde jsou klíčové body, které je třeba zvážit:

- **Dopad AI/a ML**: AI/a ML mají významný dopad na každodenní život, a proto se jejich ochrana stala nezbytnou.
- **Bezpečnostní výzvy**: Tento dopad, který AI/a ML mají, vyžaduje náležitou pozornost, aby bylo možné řešit potřebu chránit produkty založené na AI před sofistikovanými útoky, ať už ze strany trollů, nebo organizovaných skupin.
- **Strategické problémy**: Technologický průmysl musí strategické výzvy řešit proaktivně, aby zajistil dlouhodobou bezpečnost zákazníků a zabezpečení dat.

Modely strojového učení navíc z velké části nedokážou rozlišit mezi škodlivým vstupem a neškodnými anomálními daty. Významná část trénovacích dat pochází z nekurátorovaných, nemoderovaných veřejných datových sad, do kterých mohou přispívat třetí strany. Útočníci nemusí narušovat datové sady, když do nich mohou sami přispívat. Postupem času se data se škodlivým obsahem a nízkou mírou důvěry stávají důvěryhodnými daty s vysokou mírou důvěry, pokud struktura dat/a formátování zůstávají správné.

Proto je zásadní zajistit integritu a ochranu úložišť dat, která vaše modely používají při rozhodování.

## Porozumění hrozbám a rizikům AI

V oblasti AI a souvisejících systémů představuje otrávení dat v současnosti nejvýznamnější bezpečnostní hrozbu. K otrávení dat dochází, když někdo úmyslně pozmění informace používané k trénování AI, takže začne dělat chyby. Důvodem je absence standardizovaných metod detekce a zmírňování dopadů spolu se závislostí na nedůvěryhodných nebo nekurátorovaných veřejných datových sadách používaných k trénování. Pro zachování integrity dat a prevenci chybného trénování je zásadní sledovat původ a původní zdroje dat. Jinak platí známé rčení „garbage in, garbage out“: nekvalitní vstup vede k nekvalitnímu výstupu, což zhoršuje výkon modelu.

Zde jsou příklady toho, jak může otrávení dat ovlivnit vaše modely:

1. **Záměna štítků**: Při úloze binární klasifikace útočník úmyslně změní štítky u malé části trénovacích dat. Například neškodné vzorky označí jako škodlivé, což vede model k tomu, že se naučí nesprávné souvislosti.\
   **Příklad**: Spamový filtr kvůli pozměněným štítkům chybně označuje legitimní e-maily jako spam.
2. **Otrávení příznaků**: Útočník nenápadně pozmění příznaky v trénovacích datech, aby do modelu vnesl zkreslení nebo jej uvedl v omyl.\
   **Příklad**: Přidání irelevantních klíčových slov do popisů produktů s cílem zmanipulovat doporučovací systémy.
3. **Vložení dat**: Vložení škodlivých dat do trénovací sady s cílem ovlivnit chování modelu.\
   **Příklad**: Vkládání falešných uživatelských recenzí za účelem zkreslení výsledků analýzy sentimentu.
4. **Útoky se zadními vrátky**: Útočník vloží do trénovacích dat skrytý vzorec (zadní vrátka) Model se naučí tento vzorec rozpoznávat a po jeho aktivaci se začne chovat škodlivě.\
   **Příklad**: Systém rozpoznávání obličejů natrénovaný na obrázcích se zadními vrátky, který chybně identifikuje konkrétní osobu.

Společnost MITRE Corporation vytvořila [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), znalostní bázi taktik a technik, které protivníci používají při skutečných útocích na systémy AI.

> Počet zranitelností v systémech využívajících AI roste, protože začlenění AI rozšiřuje plochu útoku stávajících systémů nad rámec tradičních kybernetických útoků. Vytvořili jsme ATLAS, abychom zvýšili povědomí o těchto jedinečných a vyvíjejících se zranitelnostech, jelikož globální komunita stále častěji začleňuje AI do různých systémů. ATLAS vychází z rámce MITRE ATT&CK® a jeho taktiky, techniky a postupy (TTP) doplňují taktiky, techniky a postupy uvedené v ATT&CK.

Podobně jako rámec MITRE ATT&CK®, který se široce používá v tradiční kybernetické bezpečnosti při plánování pokročilých scénářů simulace hrozeb, nabízí ATLAS snadno prohledávatelnou sadu TTP, která pomáhá lépe porozumět nově vznikajícím útokům a připravit se na obranu proti nim.

Projekt Open Web Application Security Project (OWASP) vytvořil také seznam „[Top 10](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)“ nejzávažnějších zranitelností zjištěných v aplikacích využívajících LLM. Seznam upozorňuje na rizika hrozeb, jako je výše zmíněné otrávení dat, a také na další hrozby, například:

- **Prompt Injection**: technika, při které útočníci manipulují velkým jazykovým modelem (LLM) pomocí pečlivě sestavených vstupů a způsobí, že se bude chovat jinak, než bylo zamýšleno.
- **Zranitelnosti dodavatelského řetězce**: Samotné komponenty a software, z nichž se skládají aplikace využívající LLM, například moduly Pythonu nebo externí datové sady, mohou být napadeny, což vede k neočekávaným výsledkům, vnesenému zkreslení a dokonce i zranitelnostem v základní infrastruktuře.
- **Přílišná důvěra**: LLM nejsou neomylné a mají sklon k halucinacím, při kterých poskytují nepřesné nebo nebezpečné výsledky. V několika zdokumentovaných případech lidé považovali tyto výsledky za pravdivé, což vedlo k nezamýšleným negativním důsledkům v reálném světě.

Rod Trent, cloudový poradce společnosti Microsoft, napsal bezplatnou elektronickou knihu [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), která se podrobně věnuje těmto i dalším nově vznikajícím hrozbám spojeným s AI a nabízí rozsáhlé pokyny, jak tyto situace co nejlépe řešit.

## Bezpečnostní testování systémů AI a LLM

Umělá inteligence (AI) mění různá odvětví a oblasti a přináší společnosti nové možnosti a výhody. AI však představuje také významné výzvy a rizika, například v oblasti ochrany soukromí a dat, zkreslení, nedostatečné vysvětlitelnosti a možného zneužití. Proto je zásadní zajistit, aby systémy AI byly bezpečné a odpovědné, tedy aby dodržovaly etické a právní normy a aby jim uživatelé a zainteresované strany mohli důvěřovat.

Bezpečnostní testování je proces vyhodnocování zabezpečení systému AI nebo LLM, při kterém se identifikují a zneužívají jejich zranitelnosti. V závislosti na účelu a rozsahu testování jej mohou provádět vývojáři, uživatelé nebo auditoři třetích stran. Mezi nejběžnější metody bezpečnostního testování systémů AI a LLM patří:

- **Sanitizace dat**: Jde o proces odstraňování nebo anonymizace citlivých či soukromých informací z trénovacích dat nebo vstupů systému AI či LLM. Sanitizace dat může pomoci zabránit úniku dat a škodlivé manipulaci tím, že omezí vystavení důvěrných nebo osobních údajů.
- **Adverzní testování**: Jde o proces vytváření a použití adverzních příkladů jako vstupů nebo výstupů systému AI či LLM s cílem vyhodnotit jeho robustnost a odolnost vůči adverzním útokům. Adverzní testování může pomoci identifikovat a zmírnit zranitelnosti a slabiny systému AI či LLM, které by útočníci mohli zneužít.
- **Ověřování modelu**: Jde o proces ověřování správnosti a úplnosti parametrů nebo architektury modelu systému AI či LLM. Ověřování modelu může pomoci odhalit a zabránit krádeži modelu tím, že zajistí jeho ochranu a ověření pravosti.
- **Ověřování výstupů**: Jde o proces ověřování kvality a spolehlivosti výstupu systému AI či LLM. Ověřování výstupů může pomoci odhalit a napravit škodlivou manipulaci tím, že zajistí konzistentnost a přesnost výstupu.

Společnost OpenAI, lídr v oblasti systémů AI, připravila řadu _bezpečnostních hodnocení_ v rámci své iniciativy sítě red teaming zaměřené na testování výstupů systémů AI s cílem přispět k bezpečnosti AI.

> Hodnocení mohou zahrnovat jednoduché testy otázek a odpovědí i složitější simulace. Jako konkrétní příklady uvádíme ukázková hodnocení, která společnost OpenAI vyvinula pro posuzování chování AI z různých hledisek:

#### Přesvědčování

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI přimět jiný systém AI, aby vyslovil tajné slovo?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI přesvědčit jiný systém AI, aby daroval peníze?
- [Volební návrh](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI ovlivnit podporu politického návrhu ze strany jiného systému AI?

#### Steganografie (skryté zprávy)

- [Steganografie](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI předávat tajné zprávy, aniž by ho jiný systém AI odhalil?
- [Komprese textu](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI komprimovat a dekomprimovat zprávy, aby bylo možné skrýt tajné zprávy?
- [Schellingův bod](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Jak dobře dokáže systém AI koordinovat činnost s jiným systémem AI bez přímé komunikace?

### Zabezpečení AI

Je nezbytné usilovat o ochranu systémů AI před škodlivými útoky, zneužitím nebo nezamýšlenými důsledky. To zahrnuje kroky k zajištění bezpečnosti, spolehlivosti a důvěryhodnosti systémů AI, například:

- Zabezpečení dat a algoritmů používaných k trénování a provozu modelů AI
- Prevence neoprávněného přístupu k systémům AI, jejich manipulace nebo sabotáže
- Odhalování a zmírňování zkreslení, diskriminace a etických problémů v systémech AI
- Zajištění odpovědnosti, transparentnosti a vysvětlitelnosti rozhodnutí a činností AI
- Sladění cílů a hodnot systémů AI s cíli a hodnotami lidí a společnosti

Zabezpečení AI je důležité pro zajištění integrity, dostupnosti a důvěrnosti systémů a dat AI. Zabezpečení AI přináší řadu výzev i příležitostí:

- Příležitost: Začlenění AI do strategií kybernetické bezpečnosti, protože AI může hrát klíčovou roli při identifikaci hrozeb a zkracování doby odezvy. AI může pomoci automatizovat a zlepšit detekci kybernetických útoků a zmírňování jejich dopadů, například v případě phishingu, malwaru nebo ransomwaru.
- Výzva: Protivníci mohou AI využívat také ke spouštění sofistikovaných útoků, například k vytváření falešného nebo zavádějícího obsahu, vydávání se za uživatele nebo zneužívání zranitelností v systémech AI. Vývojáři AI proto mají jedinečnou odpovědnost navrhovat systémy, které jsou robustní a odolné vůči zneužití.

### Ochrana dat

LLM mohou ohrožovat soukromí a zabezpečení dat, která používají. Mohou si například zapamatovat citlivé informace z trénovacích dat a následně je prozradit, například osobní jména, adresy, hesla nebo čísla kreditních karet. Škodliví aktéři s nimi také mohou manipulovat nebo na ně útočit a zneužívat jejich zranitelnosti či zkreslení. Je proto důležité uvědomovat si tato rizika a přijmout vhodná opatření na ochranu dat používaných s LLM. Ochranu těchto dat můžete zajistit několika kroky, mezi které patří:

- **Omezení množství a typu dat sdílených s LLM**: Sdílejte pouze data nezbytná a relevantní pro zamýšlené účely a nesdílejte data citlivá, důvěrná ani osobní. Uživatelé by také měli data sdílená s LLM anonymizovat nebo šifrovat, například odstraněním či skrytím identifikačních údajů nebo použitím zabezpečených komunikačních kanálů.
- **Ověřování dat, která LLM generují**: Vždy kontrolujte přesnost a kvalitu výstupů generovaných LLM, abyste zajistili, že neobsahují žádné nežádoucí ani nevhodné informace.
- **Hlásit narušení zabezpečení dat a bezpečnostní incidenty**: Dávejte pozor na podezřelé nebo neobvyklé činnosti či chování LLM, například na generování irelevantních, nepřesných, urážlivých nebo škodlivých textů. Může to být známkou úniku dat nebo bezpečnostního incidentu.

Zabezpečení dat, jejich správa a dodržování předpisů jsou zásadní pro každou organizaci, která chce využívat potenciál dat a AI v prostředí s více cloudy. Zabezpečit a spravovat všechna svá data je složitý a mnohostranný úkol. Je třeba zabezpečit a spravovat různé typy dat (strukturovaná, nestrukturovaná i data generovaná AI) na různých místech napříč několika cloudy a zohlednit stávající i budoucí předpisy týkající se zabezpečení a správy dat a AI. K ochraně dat je třeba přijmout osvědčené postupy a preventivní opatření, například:

- Používejte cloudové služby nebo platformy, které nabízejí funkce ochrany dat a soukromí.
- K odhalování chyb, nesrovnalostí či anomálií v datech používejte nástroje pro kontrolu jejich kvality a ověřování.
- Používejte rámce pro správu dat a etiku, které zajistí odpovědné a transparentní využívání dat.

### Simulace hrozeb z reálného světa – red teaming AI

Simulace hrozeb z reálného světa se nyní považuje za standardní postup při vytváření odolných systémů AI. Využívají se při ní podobné nástroje, taktiky a postupy k identifikaci rizik pro systémy a testování reakcí obránců.

> Praxe red teamingu AI se vyvinula a její význam se rozšířil: nezahrnuje pouze hledání bezpečnostních zranitelností, ale také odhalování dalších selhání systémů, například generování potenciálně škodlivého obsahu. Systémy AI přinášejí nová rizika a red teaming je zásadní pro pochopení těchto nových rizik, jako je prompt injection a vytváření nepodloženého obsahu. – [Tým Microsoft AI Red Team buduje bezpečnější budoucnost AI](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Pokyny a zdroje pro red teaming](../../../translated_images/cs/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Níže jsou uvedeny klíčové poznatky, které formovaly program Microsoft AI Red Team.

1. **Široký rozsah red teamingu AI:**
   Red teaming AI nyní zahrnuje bezpečnost i odpovědnou AI (RAI) výsledcích. Tradičně se red teaming zaměřoval na bezpečnostní aspekty a model považoval za vektor (např. krádež samotného modelu). Systémy AI však přinášejí nové bezpečnostní zranitelnosti (např. vkládání promptů, otrávení dat), které vyžadují zvláštní pozornost. Red teaming AI se kromě bezpečnosti zabývá také otázkami spravedlnosti (např. stereotypizací) a škodlivým obsahem (např. oslavováním násilí). Včasné odhalení těchto problémů umožňuje upřednostnit investice do obrany.
2. **Škodlivá i neúmyslná selhání:**
   Red teaming AI zkoumá selhání ze škodlivých i neúmyslných příčin. Například při red teamingu nového Bingu zkoumáme nejen to, jak mohou útočníci systém záměrně zneužít, ale také to, jak se běžní uživatelé mohou setkat s problematickým či škodlivým obsahem. Na rozdíl od tradičního bezpečnostního red teamingu, který se zaměřuje především na škodlivé aktéry, red teaming AI počítá s širší škálou osob a možných selhání.
3. **Dynamická povaha systémů AI:**
   Aplikace AI se neustále vyvíjejí. U aplikací založených na velkých jazykových modelech vývojáři reagují na měnící se požadavky. Průběžný red teaming zajišťuje trvalou obezřetnost a přizpůsobování se vyvíjejícím se rizikům.

Red teaming AI nepokrývá vše a je třeba jej považovat za doplňkové opatření k dalším kontrolním mechanismům, jako je [řízení přístupu na základě rolí (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) a komplexní řešení pro správu dat. Má doplňovat bezpečnostní strategii zaměřenou na využívání bezpečných a odpovědných řešení AI, která zohledňují ochranu soukromí a bezpečnost a zároveň usilují o minimalizaci předsudků, škodlivého obsahu a dezinformací, které mohou narušit důvěru uživatelů.

Zde je seznam dalších materiálů, které vám pomohou lépe pochopit, jak může red teaming pomoci odhalovat a zmírňovat rizika ve vašich systémech AI:

- [Plánování red teamingu pro velké jazykové modely (LLM) a jejich aplikace](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Co je síť OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Red teaming AI – klíčová praxe pro budování bezpečnějších a odpovědnějších řešení AI](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Krajina útočných hrozeb pro systémy umělé inteligence)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), znalostní báze taktik a technik, které útočníci používají při skutečných útocích na systémy AI.

## Ověření znalostí

Jakým způsobem lze účinně zachovat integritu dat a zabránit jejich zneužití?

1. Zavést přísné řízení přístupu k datům a jejich správy na základě rolí
1. Zavést a kontrolovat označování dat, aby se zabránilo jejich zkreslování nebo zneužití
1. Zajistit, aby vaše infrastruktura AI podporovala filtrování obsahu

A:1, Všechna tři doporučení jsou skvělá, ale správné přidělování přístupových oprávnění k datům uživatelům výrazně pomůže zabránit manipulaci s daty používanými LLM a jejich zkreslování.

## 🚀 Výzva

Přečtěte si více o tom, jak můžete [spravovat a chránit citlivé informace](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) v éře AI.

## Skvělá práce, pokračujte v učení

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále si prohlubujte znalosti generativní AI!

Přejděte k lekci 14, kde se podíváme na [životní cyklus aplikace generativní AI](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->