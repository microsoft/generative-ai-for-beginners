# Úvod do generativní AI a velkých jazykových modelů

[![Úvod do generativní AI a velkých jazykových modelů](../../../translated_images/cs/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Kliknutím na obrázek výše zobrazíte video k této lekci)_

Generativní AI je umělá inteligence schopná vytvářet text, obrázky a další typy obsahu. Její velkou výhodou je, že zpřístupňuje AI všem: může ji používat kdokoli, stačí zadat textový prompt, tedy větu napsanou v přirozeném jazyce. Nemusíte se učit jazyk, jako je Java nebo SQL, abyste dosáhli něčeho užitečného. Stačí použít svůj jazyk, říct, co chcete, a model AI vám nabídne návrh. Možnosti využití i dopad jsou obrovské: během několika sekund můžete psát nebo porozumět zprávám, vytvářet aplikace a mnoho dalšího.

V tomto kurikulu se podíváme na to, jak náš startup využívá generativní AI k otevírání nových možností ve vzdělávání a jak řešíme nevyhnutelné výzvy spojené se společenskými dopady jejího využívání a omezeními této technologie.

## Úvod

V této lekci se budeme věnovat:

- Úvodu do obchodního scénáře: nápadu a poslání našeho startupu.
- Generativní AI a tomu, jak jsme dospěli k současné podobě této technologie.
- Vnitřnímu fungování velkého jazykového modelu.
- Hlavním schopnostem a praktickým případům použití velkých jazykových modelů.

## Cíle výuky

Po absolvování této lekce budete rozumět:

- tomu, co je generativní AI a jak fungují velké jazykové modely.
- tomu, jak lze velké jazykové modely využít v různých případech, zejména ve vzdělávání.

## Scénář: náš vzdělávací startup

Generativní umělá inteligence ((AI)) představuje vrchol technologie AI a posouvá hranice toho, co se kdysi považovalo za nemožné. Modely generativní AI mají řadu schopností a možností využití, ale v tomto kurikulu se zaměříme na to, jak prostřednictvím fiktivního startupu mění vzdělávání. Tento startup budeme označovat jako _náš startup_. Náš startup působí v oblasti vzdělávání a jeho ambiciózní poslání zní:

> _zlepšovat dostupnost vzdělávání v celosvětovém měřítku, zajišťovat rovný přístup ke vzdělání a poskytovat každému studentovi personalizované vzdělávací zkušenosti podle jeho potřeb_.

Náš tým ví, že tohoto cíle nedosáhneme bez využití jednoho z nejmocnějších nástrojů současnosti – velkých jazykových modelů ((LLM)).

Očekává se, že generativní AI změní způsob, jakým se dnes učíme a vyučujeme. Studenti budou mít k dispozici virtuální učitele 24 hodin denně, kteří jim poskytnou obrovské množství informací a příkladů, a učitelé budou moci využívat inovativní nástroje k hodnocení studentů a poskytování zpětné vazby.

![Pět mladých studentů sleduje monitor – obrázek vytvořený pomocí DALLE2](../../../translated_images/cs/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Nejprve si definujme několik základních pojmů a termínů, které budeme v tomto kurikulu používat.

## Jak jsme dospěli ke generativní AI?

Navzdory mimořádnému _nadšení_ vyvolanému nedávným oznámením modelů generativní AI se tato technologie vyvíjí už desítky let a první výzkumné snahy sahají až do 60. let. Dnes už má AI kognitivní schopnosti podobné lidským, například schopnost konverzace, jak ukazují třeba [OpenAI ChatGPT](https://openai.com/chatgpt) nebo [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), který pro konverzační vyhledávání na webu také využívá model GPT.

Vraťme se o krok zpět: úplně první prototypy AI tvořili chatboti, s nimiž se komunikovalo psaním. Spoléhali na znalostní bázi sestavenou ze znalostí skupiny odborníků a uloženou v počítači. Odpovědi v této bázi se vybíraly podle klíčových slov v zadaném textu.
Brzy se však ukázalo, že tento přístup založený na chatbotech ovládaných psaním nelze dobře škálovat.

### Statistický přístup k AI: strojové učení

Zlom nastal v 90. letech, kdy se při analýze textu začal uplatňovat statistický přístup. Vedl k vývoji nových algoritmů, známých jako strojové učení, které se dokážou učit vzorce z dat, aniž by byly výslovně naprogramovány. Tento přístup umožňuje strojům napodobovat porozumění lidskému jazyku: statistický model se trénuje na dvojicích textů a štítků, takže pak dokáže klasifikovat neznámý vstupní text pomocí předem definovaného štítku, který vyjadřuje záměr zprávy.

### Neuronové sítě a moderní virtuální asistenti

V posledních letech podnítil technologický vývoj hardwaru, který dokáže zpracovávat větší množství dat a provádět složitější výpočty, další výzkum v oblasti AI. Ten vedl k vývoji pokročilých algoritmů strojového učení známých jako neuronové sítě neboli algoritmy hlubokého učení.

Neuronové sítě (a zejména rekurentní neuronové sítě – RNNs) výrazně zdokonalily zpracování přirozeného jazyka a umožnily smysluplnější reprezentaci významu textu tím, že zohledňují kontext slova ve větě.

Tato technologie poháněla virtuální asistenty, kteří se objevili v prvním desetiletí nového století. Velmi dobře rozuměli lidskému jazyku, dokázali rozpoznat potřebu a provést akci, která ji naplnila – například odpovědět pomocí předem připraveného scénáře nebo využít službu třetí strany.

### Současnost: generativní AI

Tak jsme se dostali k dnešní generativní AI, kterou lze považovat za podmnožinu hlubokého učení.

![AI, ML, DL a generativní AI](../../../translated_images/cs/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Po desítkách let výzkumu v oblasti AI se objevila nová architektura modelů nazývaná _Transformer_ – která překonala omezení RNNs a dokáže jako vstup zpracovat mnohem delší textové sekvence. Transformery jsou založeny na mechanismu pozornosti, který modelu umožňuje přikládat různou váhu jednotlivým vstupům a „věnovat větší pozornost“ místům s nejdůležitějšími informacemi bez ohledu na jejich pořadí v textové sekvenci.

Většina nedávných modelů generativní AI, známých také jako velké jazykové modely ((LLMs)), protože pracují s textovými vstupy a výstupy, je založena právě na této architektuře. Zajímavé je, že tyto modely, trénované na obrovském množství neoznačených dat z různých zdrojů, jako jsou knihy, články a webové stránky, lze přizpůsobit široké škále úloh a vytvářet text, který je gramaticky správný a působí kreativně. Nejenže výrazně zlepšily schopnost stroje „rozumět“ vstupnímu textu, ale také mu umožnily vytvářet originální odpovědi v lidském jazyce.

## Jak fungují velké jazykové modely?

V další kapitole se podíváme na různé typy modelů generativní AI. Zatím se ale zaměříme na to, jak fungují velké jazykové modely, a to zejména na GPT od OpenAI ((Generative Pre-trained Transformer)) modely.

- **Tokenizer: převod textu na čísla**: Velké jazykové modely přijímají textový vstup a vytvářejí textový výstup. Jako statistické modely však mnohem lépe pracují s čísly než s textovými sekvencemi. Proto se každý vstup před zpracováním základním modelem nejprve převede pomocí tokenizeru. Token je část textu, která se skládá z proměnlivého počtu znaků. Hlavním úkolem tokenizeru je rozdělit vstup na pole tokenů. Každému tokenu se pak přiřadí index, tedy celočíselný kód původní části textu.

![Příklad tokenizace](../../../translated_images/cs/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Predikce výstupních tokenů**: Pokud model dostane jako vstup n tokenů (kde maximální hodnota n se u jednotlivých modelů liší), dokáže předpovědět jeden výstupní token. Tento token se pak přidá ke vstupu v další iteraci, čímž se postupně rozšiřuje vstupní okno. To uživateli umožňuje získat odpověď v podobě jedné (nebo několika) vět. Proto jste si možná při používání ChatGPT všimli, že někdy jako by uprostřed věty přestalo odpovídat.

- **Výběr: rozdělení pravděpodobnosti**: Výstupní token model vybírá podle pravděpodobnosti, že bude následovat po aktuální textové sekvenci. Model totiž na základě trénování předpovídá rozdělení pravděpodobnosti všech možných „následujících tokenů“. Z tohoto rozdělení se však nevybírá vždy token s nejvyšší pravděpodobností. Výběr je do určité míry náhodný, takže model pracuje nedeterministicky – při stejném vstupu nedostaneme pokaždé naprosto stejný výstup. Tato náhodnost má napodobit proces kreativního myšlení a lze ji upravit pomocí parametru modelu zvaného teplota.

## Jak může náš startup využít velké jazykové modely?

Teď, když lépe rozumíme tomu, jak velký jazykový model funguje, podívejme se na několik praktických příkladů běžných úloh, které zvládá poměrně dobře, a mějme přitom na paměti náš obchodní scénář.
Řekli jsme si, že hlavní schopností velkého jazykového modelu je _vytvářet text od začátku na základě textového vstupu napsaného v přirozeném jazyce_.

Jaký textový vstup a výstup to ale může být?
Vstup velkého jazykového modelu se nazývá prompt a jeho výstup completion. Tento termín označuje mechanismus modelu, který generuje další token a doplňuje tak aktuální vstup. Podrobně se podíváme na to, co je prompt a jak ho navrhnout, abychom z modelu získali co nejvíc. Prozatím si ale řekněme, že prompt může obsahovat:

- nějakou **instrukci** určující, jaký typ výstupu od modelu očekáváme. Tato instrukce může někdy zahrnovat příklady nebo další údaje.

  1. Shrnutí článku, knihy, recenzí produktů a dalších materiálů nebo získání poznatků z nestrukturovaných dat.
    
    ![Příklad shrnutí](../../../translated_images/cs/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Vymýšlení kreativních nápadů a návrh článku, eseje, zadání nebo jiného textu.
      
     ![Příklad kreativního psaní](../../../translated_images/cs/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- nějakou **otázku**, položenou v rámci rozhovoru s agentem.
  
  ![Příklad konverzace](../../../translated_images/cs/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- část **textu k doplnění**, což je nepřímá žádost o pomoc s psaním.
  
  ![Příklad doplnění textu](../../../translated_images/cs/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- část **kódu** spolu s žádostí o jeho vysvětlení a zdokumentování, případně komentářem s požadavkem na vytvoření kódu, který provede konkrétní úlohu.
  
  ![Příklad programování](../../../translated_images/cs/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Uvedené příklady jsou poměrně jednoduché a nepředstavují vyčerpávající ukázku schopností velkých jazykových modelů. Mají ilustrovat možnosti využití generativní AI, zejména, nikoli však výhradně, ve vzdělávání.

Výstup modelu generativní AI navíc není dokonalý a jeho kreativita někdy může působit opačně, takže výsledkem je směs slov, kterou si uživatel může vyložit jako zkreslení skutečnosti, případně může být výstup urážlivý. Generativní AI není inteligentní – alespoň ne v širším smyslu tohoto slova, který zahrnuje kritické a kreativní uvažování nebo emoční inteligenci. Není deterministická ani důvěryhodná, protože může spojovat výmysly, například chybné odkazy, obsah a tvrzení, se správnými informacemi a předkládat je přesvědčivým a sebejistým způsobem. V dalších lekcích se budeme zabývat všemi těmito omezeními a podíváme se, jak můžeme jejich dopad zmírnit.

## Úkol

Za úkol si zjistěte více o tématu [generativní AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) a zkuste najít oblast, do které byste dnes zavedli generativní AI, přestože se v ní zatím nepoužívá. V čem by se dopad lišil od dosavadního přístupu? Umožnila by vám dělat něco, co dříve nešlo, nebo byste pracovali rychleji? Napište třist slov o tom, jak by vypadal váš vysněný startup využívající AI. Uveďte nadpisy jako „Problém“, „Jak bych využil/a AI“, „Dopad“ a případně také podnikatelský plán.

Pokud jste úkol splnili, možná už se můžete přihlásit do podnikatelského inkubátoru Microsoftu, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) který nabízí kredity na Azure a OpenAI, mentoring a mnoho dalšího. Podívejte se na něj!

## Ověření znalostí

Které tvrzení o velkých jazykových modelech je pravdivé?

1. Pokaždé dostanete naprosto stejnou odpověď.
1. Všechno dělají dokonale: skvěle sčítají čísla, vytvářejí funkční kód a podobně.
1. Odpověď se může lišit, i když použijete stejný prompt. Model je také skvělý při vytváření prvního návrhu textu nebo kódu. Výsledky ale musíte vylepšit.

A: 3. LLM je nedeterministický, takže se odpověď může měnit. Její proměnlivost však můžete ovlivnit nastavením teploty. Také byste neměli očekávat dokonalé výsledky. Model má převzít tu nejnáročnější práci, takže často získáte dobrý první návrh, který je potřeba postupně vylepšovat.

## Skvělá práce! Pokračujte dál

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále si prohlubujte znalosti generativní AI!

Přejděte k lekci 2, kde se podíváme na to, jak [prozkoumat a porovnat různé typy LLM](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->