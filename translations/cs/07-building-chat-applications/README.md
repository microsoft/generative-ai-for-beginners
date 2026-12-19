# Vytváření chatovacích aplikací s generativní AI

[![Vytváření chatovacích aplikací s generativní AI](../../../translated_images/cs/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

Teď, když jsme viděli, jak lze vytvářet aplikace pro generování textu, podívejme se na chatovací aplikace.

Chatovací aplikace se staly součástí našeho každodenního života a nabízejí víc než jen možnost nezávazné konverzace. Jsou nedílnou součástí zákaznického servisu, technické podpory a dokonce i pokročilých poradenských systémů. Je pravděpodobné, že vám některá chatovací aplikace nedávno pomohla. S tím, jak do těchto platforem začleňujeme pokročilejší technologie, jako je generativní AI, roste jejich složitost a s ní i počet výzev.

Musíme si zodpovědět několik otázek:

- **Vytváření aplikace**. Jak můžeme tyto aplikace využívající AI efektivně vytvářet a bezproblémově integrovat pro konkrétní případy použití?
- **Monitorování**. Jak můžeme po nasazení monitorovat aplikace a zajistit, aby dosahovaly nejvyšší kvality jak z hlediska funkčnosti, tak dodržování [šesti principů odpovědné AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

S tím, jak vstupujeme do období definovaného automatizací a bezproblémovou interakcí mezi člověkem a strojem, je nezbytné pochopit, jak generativní AI mění rozsah, hloubku a přizpůsobivost chatovacích aplikací. V této lekci prozkoumáme aspekty architektury, které podporují tyto složité systémy, podíváme se na metody jejich dolaďování pro úlohy specifické pro danou doménu a zhodnotíme metriky a hlediska důležitá pro zajištění odpovědného nasazení AI.

## Úvod

Tato lekce se věnuje těmto tématům:

- Techniky pro efektivní vytváření a integraci chatovacích aplikací.
- Jak aplikace přizpůsobovat a dolaďovat.
- Strategie a hlediska pro efektivní monitorování chatovacích aplikací.

## Cíle výuky

Na konci této lekce budete umět:

- Popsat, co je třeba zvážit při vytváření chatovacích aplikací a jejich integraci do stávajících systémů.
- Přizpůsobit chatovací aplikace konkrétním případům použití.
- Určit klíčové metriky a hlediska pro efektivní monitorování a udržování kvality chatovacích aplikací využívajících AI.
- Zajistit, aby chatovací aplikace využívaly AI odpovědně.

## Integrace generativní AI do chatovacích aplikací

Vylepšování chatovacích aplikací pomocí generativní AI nespočívá jen v tom, aby byly chytřejší; jde také o optimalizaci jejich architektury, výkonu a uživatelského rozhraní s cílem nabídnout kvalitní uživatelský zážitek. To zahrnuje zkoumání architektonických základů, integrací API a hledisek uživatelského rozhraní. Tato část vám nabídne komplexní průvodce orientací v těchto složitých oblastech, ať už aplikace začleňujete do stávajících systémů, nebo je vytváříte jako samostatné platformy.

Na konci této části budete mít potřebné znalosti k efektivnímu vytváření a začleňování chatovacích aplikací.

### Chatbot, nebo chatovací aplikace?

Než se pustíme do vytváření chatovacích aplikací, porovnejme „chatboty“ s „chatovacími aplikacemi využívajícími AI“, které mají odlišné role a funkce. Hlavním účelem chatbota je automatizovat konkrétní konverzační úkoly, například odpovídat na často kladené otázky nebo sledovat zásilku. Obvykle se řídí logikou založenou na pravidlech nebo složitými algoritmy AI. Naproti tomu chatovací aplikace využívající AI představuje mnohem rozsáhlejší prostředí určené k podpoře různých forem digitální komunikace, například textových, hlasových a videochatů mezi uživateli. Jejím určujícím rysem je integrace modelu generativní AI, který simuluje jemné nuance lidské konverzace a generuje odpovědi na základě široké škály vstupů a kontextových vodítek. Chatovací aplikace využívající generativní AI může vést otevřené diskuse na různá témata, přizpůsobovat se měnícímu se kontextu konverzace a dokonce vytvářet kreativní nebo složité dialogy.

Níže uvedená tabulka shrnuje hlavní rozdíly a podobnosti, které nám pomohou pochopit jedinečné role těchto aplikací v digitální komunikaci.

| Chatbot                               | Chatovací aplikace využívající generativní AI |
| ------------------------------------- | -------------------------------------- |
| Zaměřený na úkoly a založený na pravidlech           | Vnímá kontext                          |
| Často integrovaný do větších systémů  | Může obsahovat jednoho nebo více chatbotů      |
| Omezený na naprogramované funkce       | Využívá modely generativní AI      |
| Specializované a strukturované interakce | Schopný otevřených diskusí na různá témata     |

### Využívání předem připravených funkcí prostřednictvím SDK a API

Při vytváření chatovací aplikace je dobrým prvním krokem zjistit, co už je k dispozici. Využití SDK a API pro vytváření chatovacích aplikací je výhodnou strategií z mnoha důvodů. Integrací dobře zdokumentovaných SDK a API svou aplikaci strategicky připravujete na dlouhodobý úspěch a řešíte otázky škálovatelnosti a údržby.

- **Urychluje vývoj a snižuje režijní náklady**: Díky využití předem připravených funkcí namísto nákladného vývoje od základu se můžete zaměřit na jiné aspekty aplikace, které považujete za důležitější, například na obchodní logiku.
- **Lepší výkon**: Při vytváření funkcí od začátku si dříve či později položíte otázky: „Jak se bude aplikace škálovat? Dokáže zvládnout náhlý příliv uživatelů?“ Dobře udržovaná SDK a API mají pro tyto otázky často zabudovaná řešení.
- **Snazší údržba**: Správa aktualizací a vylepšení je snazší, protože u většiny API a SDK stačí při vydání novější verze aktualizovat knihovnu.
- **Přístup k nejmodernějším technologiím**: Využití modelů, které byly doladěny a natrénovány na rozsáhlých souborech dat, poskytuje aplikaci schopnosti zpracování přirozeného jazyka.

Přístup k funkcím SDK nebo API obvykle vyžaduje získání oprávnění k využívání poskytovaných služeb, často prostřednictvím jedinečného klíče nebo ověřovacího tokenu. Podíváme se, jak to funguje, pomocí knihovny OpenAI pro Python. Můžete si to také sami vyzkoušet v následujícím [notebooku pro OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) nebo [notebooku pro Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) k této lekci.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Výše uvedený příklad používá model GPT-5 mini s rozhraním Responses API k dokončení zadání. Všimněte si ale, že klíč API je nastaven ještě předtím. Pokud byste klíč nenastavili, zobrazila by se chyba.

## Uživatelský zážitek (UX)

Na chatovací aplikace se vztahují obecné principy UX, je však třeba zohlednit i následující hlediska, která jsou obzvlášť důležitá kvůli zapojeným komponentám strojového učení.

- **Možnost řešit nejednoznačnost**: Modely generativní AI občas vytvářejí nejednoznačné odpovědi. V takovém případě může být užitečná funkce, která uživatelům umožní požádat o vysvětlení.
- **Uchovávání kontextu**: Pokročilé modely generativní AI dokážou v rámci konverzace uchovávat kontext, což může být pro uživatelský zážitek nezbytné. Možnost uživatelů řídit a spravovat kontext uživatelský zážitek zlepšuje, ale zároveň přináší riziko uchovávání citlivých informací o uživatelích. Hlediska, jako je doba ukládání těchto informací, například zavedení zásad uchovávání dat, mohou vyvážit potřebu kontextu a ochranu soukromí.
- **Personalizace**: Díky schopnosti učit se a přizpůsobovat nabízejí modely AI uživatelům individualizovaný zážitek. Přizpůsobení uživatelského zážitku pomocí funkcí, jako jsou uživatelské profily, v uživateli nejen vyvolává pocit, že mu aplikace rozumí, ale také mu pomáhá najít konkrétní odpovědi, a zajišťuje tak efektivnější a uspokojivější interakci.

Jedním z příkladů personalizace je nastavení „Vlastní pokyny“ v ChatGPT od OpenAI. Umožňuje uvést informace o sobě, které mohou být důležitým kontextem pro vaše zadání. Zde je příklad vlastního pokynu.

![Nastavení vlastních pokynů v ChatGPT](../../../translated_images/cs/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Tento „profil“ vybízí ChatGPT k vytvoření plánu lekce o spojových seznamech. Všimněte si, že ChatGPT bere v úvahu, že uživatelka může na základě svých zkušeností chtít podrobnější plán lekce.

![Zadání v ChatGPT pro plán lekce o spojových seznamech](../../../translated_images/cs/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Rámec systémových zpráv Microsoftu pro velké jazykové modely

[Microsoft poskytl pokyny](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) pro psaní účinných systémových zpráv při generování odpovědí z LLM, rozdělené do čtyř oblastí:

1. Určení, pro koho je model určen, a také jeho schopností a omezení.
2. Určení formátu výstupu modelu.
3. Uvedení konkrétních příkladů, které demonstrují zamýšlené chování modelu.
4. Stanovení dalších ochranných pravidel pro chování.

### Přístupnost

Ať už má uživatel zrakové, sluchové, pohybové nebo kognitivní postižení, dobře navržená chatovací aplikace by měla být použitelná pro všechny. Následující seznam uvádí konkrétní funkce zaměřené na zlepšení přístupnosti pro uživatele s různými druhy postižení.

- **Funkce pro osoby se zrakovým postižením**: Motivy s vysokým kontrastem a možností změny velikosti textu, kompatibilita se čtečkami obrazovky.
- **Funkce pro osoby se sluchovým postižením**: Funkce převodu textu na řeč a řeči na text, vizuální upozornění na zvuková oznámení.
- **Funkce pro osoby s pohybovým postižením**: Podpora ovládání klávesnicí, hlasové příkazy.
- **Funkce pro osoby s kognitivním postižením**: Možnost zvolit zjednodušený jazyk.

## Přizpůsobení a dolaďování jazykových modelů pro konkrétní domény

Představte si chatovací aplikaci, která rozumí firemnímu žargonu a předvídá konkrétní dotazy, které její uživatelé běžně pokládají. Za zmínku stojí několik přístupů:

- **Využití modelů DSL**. DSL je zkratka pro jazyk specifický pro danou doménu. K porozumění pojmům a situacím v konkrétní doméně můžete využít takzvaný model DSL natrénovaný pro tuto doménu.
- **Použití dolaďování**. Dolaďování je proces dalšího trénování modelu na konkrétních datech.

## Přizpůsobení: použití DSL

Využívání jazykových modelů specifických pro danou doménu (Modely DSL) může zvýšit zapojení uživatelů tím, že nabízí specializované interakce relevantní vzhledem ke kontextu. Jde o model natrénovaný nebo doladěný tak, aby rozuměl textům z konkrétního oboru, odvětví či tematické oblasti a dokázal je generovat. Možnosti využití modelu DSL sahají od jeho trénování od začátku až po použití již existujících modelů prostřednictvím SDK a API. Další možností je dolaďování, při němž se existující předtrénovaný model přizpůsobí konkrétní doméně.

## Přizpůsobení: použití dolaďování

O dolaďování se často uvažuje tehdy, když předtrénovaný model nevyhovuje potřebám specializované domény nebo konkrétní úlohy.

Například lékařské dotazy jsou složité a vyžadují mnoho kontextu. Když zdravotnický pracovník diagnostikuje pacienta, vychází z různých faktorů, jako je životní styl či již existující onemocnění, a může si diagnózu ověřovat i v aktuálních odborných lékařských časopisech. V takto složitých případech nemůže být chatovací aplikace AI pro všeobecné použití spolehlivým zdrojem.

### Scénář: lékařská aplikace

Představte si chatovací aplikaci navrženou tak, aby zdravotnickým pracovníkům poskytovala rychlé odkazy na léčebná doporučení, interakce mezi léky nebo výsledky nedávných výzkumů.

Model pro všeobecné použití může stačit k zodpovídání základních lékařských otázek nebo k poskytování obecných rad, ale může mít potíže s následujícím:

- **Velmi specifické nebo složité případy**. Neurolog se může například aplikace zeptat: „Jaké jsou aktuální osvědčené postupy pro léčbu farmakorezistentní epilepsie u dětských pacientů?“
- **Nezohlednění nejnovějších pokroků**. Model pro všeobecné použití může mít potíže s poskytnutím aktuální odpovědi zohledňující nejnovější pokroky v neurologii a farmakologii.

V takových případech může dolaďování modelu pomocí specializovaného lékařského souboru dat výrazně zlepšit jeho schopnost odpovídat na složité lékařské dotazy přesněji a spolehlivěji. Vyžaduje to přístup k rozsáhlému a relevantnímu souboru dat, který reprezentuje výzvy a otázky specifické pro danou doménu.

## Hlediska pro kvalitní chatovací zážitek založený na AI

Tato část uvádí kritéria pro „kvalitní“ chatovací aplikace, mezi něž patří zaznamenávání využitelných metrik a dodržování rámce pro odpovědné využívání technologie AI.

### Klíčové metriky

Pro udržení vysoké kvality výkonu aplikace je nezbytné sledovat klíčové metriky a další hlediska. Tato měření nejen ověřují funkčnost aplikace, ale také hodnotí kvalitu modelu AI a uživatelský zážitek. Níže je uveden seznam základních metrik, metrik AI a metrik uživatelského zážitku, které je třeba zvážit.

| Metrika                        | Definice                                                                                                             | Hlediska pro vývojáře chatovací aplikace                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Dostupnost**                    | Udává dobu, po kterou je aplikace v provozu a přístupná uživatelům.                                              | Jak minimalizujete dobu nedostupnosti?                                           |
| **Doba odezvy**             | Doba, za kterou aplikace odpoví na dotaz uživatele.                                                          | Jak můžete optimalizovat zpracování dotazů a zkrátit dobu odezvy?           |
| **Přesnost**                 | Poměr správně predikovaných pozitivních případů k celkovému počtu predikovaných pozitivních případů                                     | Jak ověříte přesnost svého modelu?                        |
| **Úplnost (Senzitivita)**      | Poměr správně predikovaných pozitivních případů ke skutečnému počtu pozitivních případů                                               | Jak budete měřit a zlepšovat úplnost?                                  |
| **Skóre F1**                  | Harmonický průměr přesnosti a úplnosti, který vyvažuje kompromis mezi oběma metrikami.                                   | Jaké je vaše cílové skóre F1? Jak budete vyvažovat přesnost a úplnost?  |
| **Perplexita**                | Měří, nakolik se rozdělení pravděpodobnosti predikované modelem shoduje se skutečným rozdělením dat. | Jak budete minimalizovat perplexitu?                                         |
| **Metriky spokojenosti uživatelů** | Měří, jak uživatel vnímá aplikaci. Často se zjišťují prostřednictvím průzkumů.                                     | Jak často budete shromažďovat zpětnou vazbu od uživatelů? Jak se na jejím základě přizpůsobíte? |
| **Míra chybovosti**                | Míra, s jakou se model dopouští chyb při porozumění nebo generování výstupu.                                                 | Jaké strategie použijete ke snížení chybovosti?               |
| **Cykly opakovaného trénování**         | Četnost aktualizací modelu za účelem začlenění nových dat a poznatků.                                    | Jak často budete model znovu trénovat? Co spustí cyklus opakovaného trénování?   |
| **Detekce anomálií**         | Nástroje a techniky pro identifikaci neobvyklých vzorců, které neodpovídají očekávanému chování.                        | Jak budete na anomálie reagovat?                                        |

### Zavádění postupů odpovědné AI v chatovacích aplikacích

Přístup Microsoftu k odpovědné AI stanovil šest principů, kterými by se měl řídit vývoj a používání AI. Níže jsou uvedeny principy, jejich definice a hlediska, která by měli zohlednit vývojáři chatovacích aplikací, včetně důvodů, proč je třeba je brát vážně.

| Principy             | Definice společnosti Microsoft                                | Hlediska pro vývojáře chatovací aplikace                                      | Proč je to důležité                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Férovost               | Systémy AI by měly ke všem lidem přistupovat spravedlivě.            | Zajistěte, aby chatovací aplikace nediskriminovala na základě uživatelských dat.  | Buduje důvěru a podporuje inkluzivitu mezi uživateli; předchází právním důsledkům.                |
| Spolehlivost a bezpečnost | Systémy AI by měly fungovat spolehlivě a bezpečně.        | Zaveďte testování a ochranná opatření, která minimalizují chyby a rizika.         | Zajišťuje spokojenost uživatelů a předchází možným škodám.                                 |
| Soukromí a zabezpečení   | Systémy AI by měly být zabezpečené a respektovat soukromí.      | Zaveďte důkladné šifrování a opatření na ochranu dat.              | Chrání citlivá uživatelská data a zajišťuje soulad se zákony na ochranu soukromí.                         |
| Inkluzivita          | Systémy AI by měly být přínosné pro všechny a zapojovat lidi. | Navrhněte UI/UX, které je přístupné a snadno použitelné pro různorodé skupiny uživatelů. | Zajišťuje, že aplikaci může efektivně používat širší okruh lidí.                   |
| Transparentnost           | Systémy AI by měly být srozumitelné.                  | Poskytněte jasnou dokumentaci a vysvětlení odpovědí AI.            | Uživatelé budou systému spíše důvěřovat, pokud budou rozumět tomu, jak se rozhoduje. |
| Odpovědnost         | Za systémy AI by měli nést odpovědnost lidé.          | Zaveďte jasný postup pro audit a zlepšování rozhodnutí AI.     | Umožňuje průběžné zlepšování a nápravu případných chyb.               |

## Zadání

Podívejte se na [zadání](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Provede vás sérií cvičení, od spuštění prvních chatovacích promptů přes klasifikaci a shrnování textu až po další úkoly. Všimněte si, že zadání jsou k dispozici v různých programovacích jazycích!

## Skvělá práce! Pokračujte v cestě

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále prohlubujte své znalosti generativní AI!

Přejděte na lekci 8 a zjistěte, jak můžete začít [vytvářet vyhledávací aplikace](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->