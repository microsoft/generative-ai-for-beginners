# Tvorba aplikací s umělou inteligencí pomocí low-code

[![Tvorba aplikací s umělou inteligencí pomocí low-code](../../../translated_images/cs/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

## Úvod

Teď, když jsme se naučili vytvářet aplikace generující obrázky, proberme low-code. Generativní AI lze využít v mnoha různých oblastech, včetně low-code. Co ale low-code znamená a jak do něj můžeme přidat AI?

Tvorba aplikací a řešení je pro tradiční vývojáře i uživatele bez programátorských zkušeností snazší díky platformám pro vývoj s minimem kódu. Tyto platformy umožňují vytvářet aplikace a řešení s minimem kódu, nebo dokonce bez něj. Dosahují toho tím, že poskytují vizuální vývojové prostředí, ve kterém můžete přetahováním komponent vytvářet aplikace a řešení. Díky tomu je lze vytvářet rychleji a s menším množstvím prostředků. V této lekci se podrobně podíváme na používání low-code a na to, jak pomocí Power Platform vylepšit vývoj s minimem kódu pomocí AI.

Power Platform dává organizacím možnost umožnit jejich týmům vytvářet vlastní řešení v intuitivním prostředí s minimem kódu nebo bez něj. Toto prostředí zjednodušuje proces tvorby řešení. S Power Platform lze řešení vytvářet během dnů nebo týdnů namísto měsíců či let. Power Platform tvoří pět klíčových produktů: Power Apps, Power Automate, Power BI, Power Pages a Copilot Studio.

Tato lekce se zabývá těmito tématy:

- Úvod do generativní AI v Power Platform
- Úvod do Copilotu a jeho používání
- Využití generativní AI k tvorbě aplikací a toků v Power Platform
- Seznámení s modely AI v Power Platform pomocí AI Builder
- Tvorba inteligentních agentů pomocí Microsoft Copilot Studio

## Cíle výuky

Na konci této lekce budete umět:

- porozumět tomu, jak Copilot funguje v Power Platform.

- vytvořit aplikaci pro sledování studentských úkolů pro náš vzdělávací startup.

- vytvořit tok pro zpracování faktur, který pomocí AI získává informace z faktur.

- uplatňovat osvědčené postupy při používání modelu AI Create Text with GPT.

- porozumět tomu, co je Microsoft Copilot Studio a jak pomocí něj vytvářet inteligentní agenty.

Nástroje a technologie, které v této lekci použijete:

- **Power Apps**, pro aplikaci pro sledování studentských úkolů, která poskytuje vývojové prostředí s minimem kódu pro vytváření aplikací ke sledování, správě a práci s daty.

- **Dataverse**, k ukládání dat aplikace pro sledování studentských úkolů. Dataverse zde poskytne datovou platformu s minimem kódu pro ukládání dat aplikace.

- **Power Automate**, pro tok zpracování faktur, ve kterém budete mít k dispozici vývojové prostředí s minimem kódu pro vytváření pracovních postupů automatizujících zpracování faktur.

- **AI Builder**, pro model AI pro zpracování faktur, ve kterém použijete předem připravené modely AI ke zpracování faktur našeho startupu.

## Generativní AI v Power Platform

Vylepšování vývoje s minimem kódu a aplikací pomocí generativní AI je pro Power Platform klíčovou oblastí. Cílem je umožnit každému vytvářet aplikace, weby a řídicí panely využívající AI a automatizovat procesy pomocí AI, _aniž by potřeboval odborné znalosti z oblasti datové vědy_. Tohoto cíle se dosahuje integrací generativní AI do prostředí vývoje s minimem kódu v Power Platform v podobě Copilotu a AI Builder.

### Jak to funguje?

Copilot je asistent s umělou inteligencí, který vám umožňuje vytvářet řešení Power Platform tak, že své požadavky popíšete v několika konverzačních krocích přirozeným jazykem. Můžete například asistentovi AI sdělit, jaká pole bude vaše aplikace používat, a on vytvoří aplikaci i její základní datový model. Nebo můžete popsat, jak nastavit tok v Power Automate.

Funkce využívající Copilot můžete použít na obrazovkách aplikace, aby uživatelé mohli prostřednictvím konverzace odhalovat poznatky.

AI Builder je funkce AI s minimem kódu dostupná v Power Platform, která umožňuje používat modely AI k automatizaci procesů a předpovídání výsledků. Pomocí AI Builder můžete do aplikací a toků připojených k datům v Dataverse nebo v různých cloudových zdrojích dat, například SharePointu, OneDrive nebo Azure, začlenit AI.

Copilot je dostupný ve všech produktech Power Platform: Power Apps, Power Automate, Power BI, Power Pages a Copilot Studio (dříve Power Virtual Agents). AI Builder je dostupný v Power Apps a Power Automate. V této lekci se zaměříme na používání Copilotu a AI Builder v Power Apps a Power Automate při tvorbě řešení pro náš vzdělávací startup.

### Copilot v Power Apps

Power Apps jako součást Power Platform poskytuje vývojové prostředí s minimem kódu pro tvorbu aplikací ke sledování, správě a práci s daty. Jedná se o sadu služeb pro vývoj aplikací se škálovatelnou datovou platformou a možností připojení ke cloudovým službám i místním datům. Power Apps umožňuje vytvářet aplikace spouštěné v prohlížečích, na tabletech i telefonech a sdílet je se spolupracovníky. Power Apps usnadňuje uživatelům tvorbu aplikací díky jednoduchému rozhraní, takže vlastní aplikace může vytvářet každý firemní uživatel i profesionální vývojář. Prostředí pro vývoj aplikací navíc vylepšuje generativní AI prostřednictvím Copilotu.

Funkce asistenta AI Copilot v Power Apps vám umožňuje popsat, jaký typ aplikace potřebujete a jaké informace má aplikace sledovat, shromažďovat nebo zobrazovat. Copilot pak na základě vašeho popisu vytvoří responzivní aplikaci typu Canvas. Aplikaci si následně můžete přizpůsobit podle svých potřeb. AI Copilot také vygeneruje a navrhne tabulku Dataverse s potřebnými poli pro uložení sledovaných dat a s ukázkovými daty. Později se v této lekci podíváme na to, co je Dataverse a jak ho můžete používat v Power Apps. Tabulku si pak můžete podle svých potřeb přizpůsobit pomocí asistenta AI Copilot v několika konverzačních krocích. Tato funkce je snadno dostupná na domovské obrazovce Power Apps.

### Copilot v Power Automate

Power Automate jako součást Power Platform umožňuje uživatelům vytvářet automatizované pracovní postupy mezi aplikacemi a službami. Pomáhá automatizovat opakující se firemní procesy, například komunikaci, shromažďování dat a schvalování rozhodnutí. Jeho jednoduché rozhraní umožňuje automatizovat pracovní úkoly uživatelům všech úrovní technických znalostí (od začátečníků až po zkušené vývojáře) . Prostředí pro vývoj pracovních postupů navíc vylepšuje generativní AI prostřednictvím Copilotu.

Funkce asistenta AI Copilot v Power Automate vám umožňuje popsat, jaký tok potřebujete a jaké akce má provádět. Copilot pak na základě vašeho popisu tok vygeneruje. Následně si ho můžete přizpůsobit podle svých potřeb. AI Copilot také vygeneruje a navrhne akce potřebné k provedení úkolu, který chcete automatizovat. Později se v této lekci podíváme na to, co jsou toky a jak je můžete používat v Power Automate. Akce si pak můžete podle svých potřeb přizpůsobit pomocí asistenta AI Copilot v několika konverzačních krocích. Tato funkce je snadno dostupná na domovské obrazovce Power Automate.

## Tvorba inteligentních agentů pomocí Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (dříve Power Virtual Agents) je součást Power Platform s minimem kódu určená k tvorbě **agentů AI** — konverzačních kopilotů, kteří mohou odpovídat na otázky, provádět akce a automatizovat úkoly jménem vašich uživatelů. Stejně jako v ostatních částech Power Platform vytváříte tyto agenty ve vizuálním prostředí, které upřednostňuje přirozený jazyk: popíšete, co má agent dělat, a Copilot Studio vám pomůže připravit jeho pokyny, znalosti a akce.

Pro náš vzdělávací startup byste mohli vytvořit agenta, který odpovídá na studentské otázky o kurzech, kontroluje termíny odevzdání úkolů a dokonce posílá e-maily vyučujícím — to vše bez psaní kódu.

Zde jsou některé z nejnovějších funkcí, díky nimž je Copilot Studio výkonným nástrojem:

- **Generativní odpovědi z vašich zdrojů znalostí**. Místo ručního vytváření každé konverzace můžete připojit **zdroje znalostí** — veřejné weby, SharePoint, OneDrive, Dataverse, nahrané soubory nebo podniková data prostřednictvím konektorů — a agent z nich bude vytvářet odpovědi podložené těmito zdroji.

- **Generativní orchestrace**. Místo spoléhání se na striktní spouštěcí fráze používá agent AI k porozumění požadavku a dynamickému rozhodnutí, které znalosti, témata a akce zkombinovat, aby ho splnil, včetně propojení několika kroků.

- **Akce a konektory**. Agenti mohou *provádět* činnosti, nejen chatovat. Agentům můžete zpřístupnit akce využívající více než 1 500 předem připravených konektorů Power Platform, toků Power Automate, vlastních rozhraní REST API, promptů nebo serverů **Model Context Protocol (MCP)** .

- **Autonomní agenti**. Agenti nejsou omezeni jen na odpovídání v okně chatu. Můžete vytvářet **autonomní agenty** spouštěné událostmi — například novým e-mailem, novým záznamem v Dataverse nebo nahráním souboru — které pak pracují na pozadí a dokončí úkol.

- **Orchestrace více agentů**. Agenti mohou volat jiné agenty. Agent Copilot Studio může předat úlohu jinému agentovi nebo být rozšířen o další agenty, včetně agentů publikovaných do Microsoft 365 Copilot a agentů vytvořených v Microsoft Foundry.

- **Výběr modelu**. Kromě vestavěných modelů můžete použít modely z katalogu modelů Microsoft Foundry a přizpůsobit tak, jak váš agent uvažuje a odpovídá.

- **Publikování na libovolné místo**. Po vytvoření lze agenta publikovat do několika kanálů — Microsoft Teams, Microsoft 365 Copilot, na web nebo do vlastní aplikace a dalších — přičemž zabezpečení, ověřování a analýzy se spravují v prostředí pro správu Power Platform.

Prvního agenta můžete začít vytvářet na adrese [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) a další informace najdete v [dokumentaci k Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Zadání: Správa studentských úkolů a faktur pro náš startup pomocí Copilotu

Náš startup nabízí studentům online kurzy. Rychle vyrostl a nyní má potíže zvládat poptávku po svých kurzech. Startup vás přijal jako vývojáře Power Platform, abyste mu pomohli vytvořit řešení s minimem kódu pro správu studentských úkolů a faktur. Řešení by mu mělo pomoci sledovat a spravovat studentské úkoly prostřednictvím aplikace a automatizovat zpracování faktur pomocí pracovního postupu. Byli jste požádáni, abyste při vývoji řešení využili generativní AI.

Když začínáte používat Copilot, můžete využít [knihovnu promptů Copilotu pro Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) a seznámit se s prompty. Tato knihovna obsahuje seznam promptů, které můžete použít k vytváření aplikací a toků pomocí Copilotu. Prompty z knihovny vám také mohou napovědět, jak Copilotu popsat své požadavky.

### Vytvoření aplikace pro sledování studentských úkolů pro náš startup

Vyučující v našem startupu mají potíže se sledováním studentských úkolů. Dosud k jejich evidenci používali tabulku, ale s rostoucím počtem studentů se její správa stala obtížnou. Požádali vás o vytvoření aplikace, která jim pomůže úkoly sledovat a spravovat. Aplikace jim má umožnit přidávat nové úkoly, zobrazovat je, aktualizovat a odstraňovat. Má také vyučujícím a studentům umožnit zobrazit úkoly, které už byly ohodnoceny, i ty, které ještě ohodnoceny nebyly.

Aplikaci vytvoříte pomocí Copilotu v Power Apps podle následujících kroků:

1. Přejděte na [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) domovskou obrazovku.

1. Do textového pole na domovské obrazovce popište aplikaci, kterou chcete vytvořit. Například: **_Chci vytvořit aplikaci pro sledování a správu studentských úkolů_**. Kliknutím na tlačítko **Odeslat** odešlete prompt AI Copilotu.

![Popište aplikaci, kterou chcete vytvořit](../../../translated_images/cs/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot navrhne tabulku Dataverse s poli potřebnými k uložení sledovaných dat a s ukázkovými daty. Tabulku si pak můžete přizpůsobit podle svých potřeb pomocí asistenta AI Copilot v několika konverzačních krocích.

   > **Důležité**: Dataverse je základní datová platforma pro Power Platform. Jde o datovou platformu s minimem kódu určenou k ukládání dat aplikací. Je to plně spravovaná služba, která bezpečně ukládá data v cloudu Microsoft Cloud a je zřízena v prostředí Power Platform. Obsahuje integrované funkce správy dat, například klasifikaci dat, sledování jejich původu, podrobné řízení přístupu a další. Více informací o Dataverse najdete [zde](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Navrhovaná pole v nové tabulce](../../../translated_images/cs/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Vyučující chtějí posílat e-maily studentům, kteří odevzdali své úkoly, aby je informovali o průběhu jejich hodnocení. Pomocí Copilotu můžete do tabulky přidat nové pole pro uložení e-mailové adresy studenta. Například můžete k přidání nového pole do tabulky použít následující prompt: **_Chci přidat sloupec pro uložení e-mailové adresy studenta_**. Kliknutím na tlačítko **Odeslat** odešlete prompt AI Copilotu.

![Přidání nového pole](../../../translated_images/cs/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot vygeneruje nové pole, které si pak můžete přizpůsobit podle svých potřeb.

1. Až budete s tabulkou hotovi, kliknutím na tlačítko **Vytvořit aplikaci** vytvoříte aplikaci.

1. AI Copilot vytvoří responzivní aplikaci typu Canvas na základě vašeho popisu. Aplikaci si pak můžete přizpůsobit podle svých potřeb.

1. Aby mohli vyučující posílat studentům e-maily, můžete pomocí Copilotu do aplikace přidat novou obrazovku. Například můžete k přidání nové obrazovky do aplikace použít následující prompt: **_Chci přidat obrazovku pro posílání e-mailů studentům_**. Kliknutím na tlačítko **Odeslat** odešlete prompt AI Copilotu.

![Přidání nové obrazovky pomocí pokynu v promptu](../../../translated_images/cs/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot vygeneruje novou obrazovku, kterou si pak můžete přizpůsobit podle svých potřeb.

1. Až budete s aplikací hotovi, klikněte na tlačítko **Uložit** a aplikaci uložte.

1. Chcete-li aplikaci sdílet se vzdělavateli, klikněte na tlačítko **Sdílet** a potom znovu klikněte na tlačítko **Sdílet** . Aplikaci pak můžete sdílet se vzdělavateli zadáním jejich e-mailových adres.

> **Domácí úkol**: Aplikace, kterou jste právě vytvořili, je dobrým začátkem, ale lze ji vylepšit. Pomocí e-mailové funkce mohou vzdělavatelé posílat e-maily studentům pouze ručně, protože musí zadávat jejich e-mailové adresy. Dokážete pomocí Copilotu vytvořit automatizaci, která vzdělavatelům umožní automaticky posílat e-maily studentům, když odevzdají své úkoly? Nápověda: se správným zadáním můžete pomocí Copilotu v Power Automate vytvořit automatizaci.

### Vytvoření tabulky s informacemi o fakturách pro náš startup

Finanční tým našeho startupu má potíže se sledováním faktur. Ke sledování faktur používá tabulku, ale s rostoucím počtem faktur je její správa stále obtížnější. Požádali vás o vytvoření tabulky, která jim pomůže ukládat, sledovat a spravovat informace o přijatých fakturách. Tabulka by se měla používat k vytvoření automatizace, která z faktur získá všechny informace a uloží je do tabulky. Měla by také finančnímu týmu umožnit zobrazit faktury, které byly uhrazeny, i ty, které uhrazeny nebyly.

Power Platform využívá základní datovou platformu Dataverse, která umožňuje ukládat data pro vaše aplikace a řešení. Dataverse poskytuje datovou platformu s minimem kódu pro ukládání dat aplikací. Jde o plně spravovanou službu, která bezpečně ukládá data v cloudu Microsoft a je zřízena ve vašem prostředí Power Platform. Obsahuje integrované funkce správy dat, například klasifikaci dat, rodokmen dat, podrobné řízení přístupu a další. Další informace najdete [o Dataverse zde](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Proč bychom měli v našem startupu používat Dataverse? Standardní a vlastní tabulky v Dataverse poskytují bezpečné cloudové úložiště vašich dat. Tabulky umožňují ukládat různé typy dat podobně, jako můžete používat více listů v jednom sešitu aplikace Excel. Tabulky můžete použít k ukládání dat specifických pro potřeby vaší organizace nebo firmy. Mezi výhody, které našemu startupu přinese používání Dataverse, patří mimo jiné:

- **Snadná správa**: Metadata i data jsou uložena v cloudu, takže se nemusíte starat o podrobnosti jejich ukládání ani správy. Můžete se soustředit na vytváření aplikací a řešení.

- **Zabezpečení**: Dataverse poskytuje bezpečné cloudové úložiště vašich dat. Pomocí zabezpečení založeného na rolích můžete řídit, kdo má přístup k datům v tabulkách a jak k nim může přistupovat.

- **Rozsáhlá metadata**: Datové typy a relace se používají přímo v Power Apps

- **Logika a ověřování**: K vynucení obchodní logiky a zachování přesnosti dat můžete použít obchodní pravidla, vypočítaná pole a ověřovací pravidla.

Teď, když víte, co je Dataverse a proč byste ho měli používat, se podívejme, jak můžete pomocí Copilotu vytvořit tabulku v Dataverse, která splní požadavky našeho finančního týmu.

> **Poznámka** : Tuto tabulku použijete v další části k vytvoření automatizace, která získá všechny informace o fakturách a uloží je do tabulky.

Při vytváření tabulky v Dataverse pomocí Copilotu postupujte takto:

1. Přejděte na [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) domovskou obrazovku.

2. V levém navigačním panelu vyberte **Tabulky** a potom klikněte na **Popsat novou tabulku**.

![Vyberte možnost Nová tabulka](../../../translated_images/cs/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Na obrazovce **Popsat novou tabulku** popište v textovém poli tabulku, kterou chcete vytvořit. Například: **_Chci vytvořit tabulku pro ukládání informací o fakturách_**. Kliknutím na tlačítko **Odeslat** odešlete zadání AI Copilotu.

![Popište tabulku](../../../translated_images/cs/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot navrhne tabulku Dataverse s poli potřebnými k ukládání dat, která chcete sledovat, a s ukázkovými daty. Tabulku pak můžete přizpůsobit svým potřebám pomocí konverzačních kroků s funkcí asistenta AI Copilot.

![Navrhovaná tabulka Dataverse](../../../translated_images/cs/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Finanční tým chce dodavateli posílat e-mail s informací o aktuálním stavu jeho faktury. Pomocí Copilotu můžete do tabulky přidat nové pole pro uložení e-mailové adresy dodavatele. K přidání nového pole do tabulky můžete například použít následující zadání: **_Chci přidat sloupec pro uložení e-mailové adresy dodavatele_**. Kliknutím na tlačítko **Odeslat** odešlete zadání AI Copilotu.

1. AI Copilot vygeneruje nové pole, které pak můžete přizpůsobit svým potřebám.

1. Až budete s tabulkou hotovi, klikněte na tlačítko **Vytvořit** a tabulku vytvořte.

## Modely AI v Power Platform s AI Builderem

AI Builder je funkce AI s minimem kódu dostupná v Power Platform, která umožňuje používat modely AI k automatizaci procesů a předvídání výsledků. S AI Builderem můžete přidat AI do svých aplikací a toků, které se připojují k datům v Dataverse nebo v různých cloudových zdrojích dat, jako jsou SharePoint, OneDrive nebo Azure.

## Předem připravené modely AI a vlastní modely AI

AI Builder nabízí dva typy modelů AI: předem připravené modely AI a vlastní modely AI. Předem připravené modely AI jsou modely připravené k použití, které natrénovala společnost Microsoft a které jsou dostupné v Power Platform. Umožňují přidat inteligentní funkce do aplikací a toků, aniž byste museli shromažďovat data a následně vytvářet, trénovat a publikovat vlastní modely. Tyto modely můžete použít k automatizaci procesů a předvídání výsledků.

Mezi předem připravené modely AI dostupné v Power Platform patří:

- **Extrahování klíčových frází**: Tento model extrahuje klíčové fráze z textu.
- **Rozpoznávání jazyka**: Tento model rozpoznává jazyk textu.
- **Analýza mínění**: Tento model v textu rozpoznává pozitivní, negativní, neutrální nebo smíšené mínění.
- **Čtečka vizitek**: Tento model extrahuje informace z vizitek.
- **Rozpoznávání textu**: Tento model extrahuje text z obrázků.
- **Detekce objektů**: Tento model rozpoznává a extrahuje objekty z obrázků.
- **Zpracování dokumentů**: Tento model extrahuje informace z formulářů.
- **Zpracování faktur**: Tento model extrahuje informace z faktur.

Pomocí vlastních modelů AI můžete do AI Builderu přidat vlastní model, který pak bude fungovat jako kterýkoli vlastní model AI Builderu a umožní vám trénovat model s použitím vlastních dat. Tyto modely můžete použít k automatizaci procesů a předvídání výsledků v Power Apps i Power Automate. Při používání vlastního modelu platí určitá omezení. Další informace o těchto [omezeních](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![modely AI Builderu](../../../translated_images/cs/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Úkol #2 – Vytvoření toku pro zpracování faktur pro náš startup

Finanční tým má potíže se zpracováním faktur. Ke sledování faktur používá tabulku, ale s rostoucím počtem faktur je její správa stále obtížnější. Požádali vás o vytvoření pracovního postupu, který jim pomůže zpracovávat faktury pomocí AI. Pracovní postup by měl umožnit získávat informace z faktur a ukládat je do tabulky Dataverse. Měl by také umožnit odesílat finančnímu týmu e-mail s extrahovanými informacemi.

Teď, když víte, co je AI Builder a proč byste ho měli používat, se podívejme, jak můžete pomocí modelu AI pro zpracování faktur v AI Builderu, o kterém jsme mluvili dříve, vytvořit pracovní postup, který finančnímu týmu pomůže zpracovávat faktury.

Při vytváření pracovního postupu, který finančnímu týmu pomůže zpracovávat faktury pomocí modelu AI pro zpracování faktur v AI Builderu, postupujte takto:

1. Přejděte na [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) domovskou obrazovku.

2. Popište v textovém poli na domovské obrazovce pracovní postup, který chcete vytvořit. Například: **_Zpracovat fakturu, když dorazí do mé poštovní schránky_**. Kliknutím na tlačítko **Odeslat** odešlete zadání AI Copilotu.

   ![Copilot Power Automate](../../../translated_images/cs/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot navrhne akce potřebné k provedení úlohy, kterou chcete automatizovat. Kliknutím na tlačítko **Další** projděte následující kroky.

4. V dalším kroku vás Power Automate vyzve k nastavení připojení potřebných pro tok. Až budete hotovi, klikněte na tlačítko **Vytvořit tok** a tok vytvořte.

5. AI Copilot vygeneruje tok, který pak můžete přizpůsobit svým potřebám.

6. Upravte aktivační událost toku a nastavte možnost **Složka** na složku, do které se budou ukládat faktury. Můžete ji například nastavit na **Doručená pošta**. Klikněte na **Zobrazit rozšířené možnosti** a nastavte možnost **Pouze s přílohami** na **Ano**. Tím zajistíte, že se tok spustí pouze při přijetí e-mailu s přílohou ve složce.

7. Z toku odeberte následující akce: **HTML na text**, **Sestavit**, **Sestavit 2**, **Sestavit 3** a **Sestavit 4** , protože je nebudete používat.

8. Odeberte akci **Podmínka** z toku, protože ji nebudete používat. Výsledek by měl vypadat jako na následujícím snímku obrazovky:

   ![Power Automate, odebrání akcí](../../../translated_images/cs/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klikněte na tlačítko **Přidat akci** a vyhledejte **Dataverse**. Vyberte akci **Přidat nový řádek** .

10. V akci **Extrahovat informace z faktur** nastavte možnost **Soubor faktury** tak, aby odkazovala na položku **Obsah přílohy** z e-mailu. Tím zajistíte, že tok extrahuje informace z přílohy s fakturou.

11. Vyberte **tabulku** vytvořenou dříve. Můžete například vybrat tabulku **Informace o fakturách** . Pomocí dynamického obsahu z předchozí akce vyplňte následující pole:

    - ID
    - Částka
    - Datum
    - Název
    - Stav – nastavte položku **Stav** na **Čeká na vyřízení**.
    - E-mail dodavatele – použijte dynamický obsah **Od** z aktivační události **Při přijetí nového e-mailu** .

    ![Power Automate, přidání řádku](../../../translated_images/cs/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Až budete s tokem hotovi, klikněte na tlačítko **Uložit** a tok uložte. Potom ho můžete otestovat odesláním e-mailu s fakturou do složky určené v aktivační události.

> **Domácí úkol**: Tok, který jste právě vytvořili, je dobrým začátkem. Nyní se zamyslete, jak vytvořit automatizaci, která našemu finančnímu týmu umožní poslat dodavateli e-mail s informací o aktuálním stavu jeho faktury. Nápověda: tok se musí spustit při změně stavu faktury.

## Použití modelu AI pro generování textu v Power Automate

Model AI Vytvořit text pomocí GPT v AI Builderu umožňuje generovat text na základě zadání a využívá službu Microsoft Azure OpenAI. Díky této funkci můžete do aplikací a toků začlenit technologii GPT (Generative Pre-Trained Transformer) a vytvářet různé automatizované toky a přínosné aplikace.

Modely GPT procházejí rozsáhlým trénováním na velkém množství dat, díky čemuž dokážou na základě zadání vytvářet text, který se velmi podobá lidské řeči. Po integraci do automatizace pracovních postupů lze modely AI, jako je GPT, využít ke zjednodušení a automatizaci široké škály úloh.

Můžete například vytvořit toky, které automaticky generují text pro různá použití, například návrhy e-mailů, popisy produktů a další. Model můžete také použít ke generování textu pro různé aplikace, například chatboty a aplikace zákaznických služeb, které pracovníkům umožňují účinně a efektivně odpovídat na dotazy zákazníků.

![vytvořit zadání](../../../translated_images/cs/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Informace o používání tohoto modelu AI v Power Automate najdete v modulu [Přidání inteligentních funkcí pomocí AI Builderu a GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce se podívejte na naši kolekci [Výukové materiály o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále prohlubujte své znalosti generativní AI!

Chcete Copilot přizpůsobit a využít ho naplno? Prozkoumejte [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) – kolekci pokynů, agentů, dovedností a konfigurací vytvořenou komunitou, která vám pomůže využít GitHub Copilot naplno.

Přejděte k lekci 11, kde se podíváme, jak [integrovat generativní AI s voláním funkcí](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->