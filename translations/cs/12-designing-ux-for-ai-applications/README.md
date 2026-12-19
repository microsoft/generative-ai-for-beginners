# Návrh uživatelského prostředí aplikací s AI

[![Návrh uživatelského prostředí aplikací s AI](../../../translated_images/cs/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

Uživatelská zkušenost je při vytváření aplikací velmi důležitá. Uživatelé musí být schopni aplikaci efektivně používat k plnění úkolů. Efektivita je jedna věc, ale aplikace je také třeba navrhovat tak, aby je mohl používat každý, a byly díky tomu _přístupné_. Tato kapitola se zaměří na tuto oblast, abyste snad navrhli aplikaci, kterou lidé mohou a chtějí používat.

## Úvod

Uživatelská zkušenost popisuje, jak uživatel komunikuje s konkrétním produktem či službou a jak je používá, ať už jde o systém, nástroj, nebo návrh. Při vývoji aplikací s AI se vývojáři zaměřují nejen na to, aby byla uživatelská zkušenost efektivní, ale také etická. V této lekci se budeme věnovat tomu, jak vytvářet aplikace umělé inteligence (AI) zaměřené na potřeby uživatelů.

Lekce se zaměří na následující oblasti:

- Úvod do uživatelské zkušenosti a poznávání potřeb uživatelů
- Návrh aplikací s AI, kterým lze důvěřovat a které jsou transparentní
- Návrh aplikací s AI pro spolupráci a zpětnou vazbu

## Cíle výuky

Po absolvování této lekce budete schopni:

- Porozumět tomu, jak vytvářet aplikace s AI, které naplňují potřeby uživatelů.
- Navrhovat aplikace s AI, které podporují důvěru a spolupráci.

### Předpoklady

Věnujte chvíli času dalšímu čtení o [uživatelské zkušenosti a designovém myšlení.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Úvod do uživatelské zkušenosti a poznávání potřeb uživatelů

V našem fiktivním vzdělávacím startupu máme dvě hlavní skupiny uživatelů: učitele a studenty. Každá z nich má jedinečné potřeby. Uživatelsky orientovaný návrh klade uživatele na první místo a zajišťuje, že produkty jsou relevantní a přínosné pro ty, jimž jsou určeny.

Aplikace by měla být **užitečná, spolehlivá, přístupná a příjemná** a poskytovat tak dobrou uživatelskou zkušenost.

### Užitečnost

Užitečnost znamená, že aplikace nabízí funkce odpovídající jejímu zamýšlenému účelu, například automatizaci známkování nebo vytváření kartiček k opakování. Aplikace, která automatizuje známkování, by měla umět přesně a efektivně hodnotit práce studentů podle předem stanovených kritérií. Podobně by aplikace pro tvorbu kartiček k opakování měla na základě svých dat vytvářet relevantní a různorodé otázky.

### Spolehlivost

Spolehlivost znamená, že aplikace dokáže svůj úkol plnit konzistentně a bez chyb. AI však není dokonalá, stejně jako lidé, a může se dopouštět chyb. Aplikace mohou narazit na chyby nebo neočekávané situace, které vyžadují zásah či opravu člověkem. Jak chyby řešit? V poslední části této lekce se budeme věnovat tomu, jak se systémy a aplikace s AI navrhují pro spolupráci a zpětnou vazbu.

### Přístupnost

Přístupnost znamená zpřístupnit uživatelskou zkušenost lidem s různými schopnostmi, včetně lidí se zdravotním postižením, a zajistit, aby nikdo nebyl opomenut. Dodržováním pokynů a zásad přístupnosti se řešení s AI stávají inkluzivnějšími, lépe použitelnými a přínosnějšími pro všechny uživatele.

### Příjemnost

Příjemnost znamená, že se aplikace používá s radostí. Příjemná uživatelská zkušenost může mít na uživatele pozitivní vliv, motivovat ho k návratu do aplikace a zvýšit příjmy firmy.

![obrázek znázorňující aspekty UX v aplikacích s AI](../../../translated_images/cs/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Ne každou výzvu lze vyřešit pomocí AI. AI přichází na pomoc a vylepšuje uživatelskou zkušenost, například automatizací manuálních úkolů nebo personalizací uživatelského prostředí.

## Návrh aplikací s AI, kterým lze důvěřovat a které jsou transparentní

Při navrhování aplikací s AI je zásadní budovat důvěru. Díky důvěře si uživatel může být jistý, že aplikace práci zvládne, bude konzistentně poskytovat výsledky a že tyto výsledky odpovídají jeho potřebám. V této oblasti hrozí nedůvěra i přehnaná důvěra. K nedůvěře dochází, když uživatel systému AI důvěřuje jen málo nebo vůbec; následkem může být, že vaši aplikaci odmítne. K přehnané důvěře dochází, když uživatel přeceňuje schopnosti systému AI a důvěřuje mu příliš. Například při přehnané důvěře v automatizovaný systém známkování by učitel nemusel některé práce kontrolovat, aby se ujistil, že systém funguje správně. Studenti by tak mohli dostat nespravedlivé či nepřesné známky, případně by přišli o příležitost získat zpětnou vazbu a zlepšit se.

Dvěma způsoby, jak zajistit, aby důvěra byla středobodem návrhu, jsou vysvětlitelnost a možnost kontroly.

### Vysvětlitelnost

Když AI pomáhá při rozhodování, například při předávání znalostí budoucím generacím, je zásadní, aby učitelé a rodiče rozuměli tomu, jak se rozhodnutí AI přijímají. To je vysvětlitelnost – porozumění tomu, jak aplikace s AI rozhodují. Návrh s ohledem na vysvětlitelnost zahrnuje doplnění informací, které ukazují, jak AI dospěla k výsledku. Uživatelé musí vědět, že výsledek vytvořila AI, nikoli člověk. Místo „Začněte si hned povídat se svým doučovatelem“ například řekněte „Použijte doučovatele s AI, který se přizpůsobí vašim potřebám a pomůže vám učit se vlastním tempem.“

![úvodní stránka aplikace s názorným vysvětlením vysvětlitelnosti aplikací s AI](../../../translated_images/cs/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Dalším příkladem je způsob, jakým AI využívá uživatelská a osobní data. Například uživatel s personou studenta může mít určitá omezení vyplývající ze své persony. AI nemusí být schopna prozradit odpovědi na otázky, ale může uživatele vést k tomu, aby promyslel, jak problém vyřešit.

![AI odpovídá na otázky podle persony](../../../translated_images/cs/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Poslední důležitou součástí vysvětlitelnosti je zjednodušování vysvětlení. Studenti a učitelé nemusí být odborníky na AI, proto by vysvětlení toho, co aplikace umí a neumí, měla být jednoduchá a srozumitelná.

![zjednodušená vysvětlení schopností AI](../../../translated_images/cs/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Možnost kontroly

Generativní AI umožňuje spolupráci mezi AI a uživatelem; uživatel může například upravovat zadání a získávat tak různé výsledky. Jakmile je výsledek vytvořen, uživatelé by také měli mít možnost jej upravovat, aby měli pocit, že nad ním mají kontrolu. Například při používání Microsoft Copilot (dříve Bing Chat), můžete zadání přizpůsobit formátu, tónu i délce. Výsledek můžete také upravovat a měnit, jak je znázorněno níže:

![výsledky vyhledávání Bing s možnostmi úpravy zadání a výstupu](../../../translated_images/cs/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Další funkcí Microsoft Copilot, která uživateli umožňuje mít nad aplikací kontrolu, je možnost zvolit, zda chce povolit používání dat AI, či nikoli. U školní aplikace může student chtít k opakování využívat své poznámky i materiály od učitele.

![výsledky vyhledávání Bing s možnostmi úpravy zadání a výstupu](../../../translated_images/cs/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Při navrhování aplikací s AI je zásadní jednat záměrně, aby uživatelé systému příliš nedůvěřovali a neměli nerealistická očekávání ohledně jeho schopností. Jedním ze způsobů, jak toho dosáhnout, je vytvořit mezi zadáním a výsledkem určitý odstup. Připomínejte uživateli, že komunikuje s AI, nikoli s jiným člověkem

## Návrh aplikací s AI pro spolupráci a zpětnou vazbu

Jak už bylo zmíněno, generativní AI umožňuje spolupráci mezi uživatelem a AI. Většinou uživatel zadá pokyn a AI vytvoří výstup. Co když je výstup nesprávný? Jak aplikace řeší případné chyby? Obviňuje AI uživatele, nebo si najde čas chybu vysvětlit?

Aplikace s AI by měly být navrženy tak, aby přijímaly zpětnou vazbu a samy ji poskytovaly. Pomáhá to nejen zlepšovat systém AI, ale také budovat důvěru uživatelů. Do návrhu by měla být zahrnuta smyčka zpětné vazby; příkladem může být jednoduché označení výstupu palcem nahoru nebo dolů.

Dalším způsobem, jak situaci řešit, je jasně sdělit schopnosti a omezení systému. Když uživatel požádá o něco, co přesahuje možnosti AI, měla by aplikace umět situaci řešit také, jak je znázorněno níže.

![poskytování zpětné vazby a řešení chyb](../../../translated_images/cs/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Chyby systému jsou u aplikací běžné. Uživatel může potřebovat pomoc s informacemi, které nespadají do oblasti působnosti AI, nebo aplikace může omezovat počet otázek či/témat, ke kterým může uživatel vytvářet shrnutí. Například aplikace s AI trénovaná na datech z omezeného počtu témat, například z dějepisu a matematiky, nemusí zvládat otázky ze zeměpisu. Systém AI může v takovém případě odpovědět například takto: „Omlouváme se, náš produkt byl natrénován na datech z následujících předmětů: … Na vaši otázku nedokážu odpovědět.“

Aplikace s AI nejsou dokonalé, a proto se v nich mohou vyskytovat chyby. Při návrhu aplikací byste měli vytvořit prostor pro zpětnou vazbu od uživatelů a zajistit jednoduché a snadno srozumitelné řešení chyb.

## Zadání

Vyberte některou z aplikací s AI, které jste dosud vytvořili, a zvažte, zda v ní můžete provést následující kroky:

- **Příjemnost:** Zvažte, jak aplikaci zpříjemnit. Přidáváte vysvětlení všude, kde je to potřeba? Podporujete uživatele v objevování funkcí? Jak formulujete chybová hlášení?

- **Použitelnost:** Vytvořte webovou aplikaci. Zajistěte, aby se v ní dalo pohybovat pomocí myši i klávesnice.

- **Důvěra a transparentnost:** Nedůvěřujte AI ani jejím výstupům bezvýhradně. Zvažte, jak do procesu zapojit člověka, který výstupy ověří. Zamyslete se také nad dalšími způsoby, jak dosáhnout důvěry a transparentnosti, a zaveďte je.

- **Možnost kontroly:** Dejte uživateli kontrolu nad daty, která aplikaci poskytuje. Umožněte mu v aplikaci s AI zvolit, zda chce sběr dat povolit, či nikoli.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Pokračujte v učení!

Po dokončení této lekce se podívejte na naši kolekci [Výuka generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

Přejděte k lekci 13, ve které se podíváme na to, jak [zabezpečit aplikace s AI](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->