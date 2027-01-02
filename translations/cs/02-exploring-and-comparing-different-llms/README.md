# Průzkum a porovnání různých LLM

[![Průzkum a porovnání různých LLM](../../../translated_images/cs/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknutím na obrázek výše zobrazíte video k této lekci_

V předchozí lekci jsme viděli, jak generativní AI mění technologické prostředí, jak fungují velké jazykové modely (LLM) a jak je může firma, jako je náš startup, využít ve svých případech použití a růst! V této kapitole se zaměříme na porovnání různých typů velkých jazykových modelů (LLM) abychom porozuměli jejich výhodám a nevýhodám.

Dalším krokem na cestě našeho startupu je prozkoumat současné prostředí LLM a zjistit, které modely jsou vhodné pro náš případ použití.

## Úvod

Tato lekce se zaměří na:

- Různé typy LLM v současném prostředí.
- Testování, opakované upravování a porovnávání různých modelů pro váš případ použití v Azure.
- Jak nasadit LLM.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vybrat správný model pro svůj případ použití.
- Porozumět tomu, jak testovat, opakovaně upravovat a zlepšovat výkon modelu.
- Vědět, jak firmy nasazují modely.

## Porozumění různým typům LLM

LLM lze rozdělit do více kategorií podle jejich architektury, trénovacích dat a případů použití. Pochopení těchto rozdílů našemu startupu pomůže vybrat správný model pro daný scénář a porozumět tomu, jak testovat, opakovaně upravovat a zlepšovat jeho výkon.

Existuje mnoho různých typů modelů LLM. Výběr modelu závisí na tom, k čemu ho chcete používat, jaká máte data, kolik jste ochotni zaplatit a na dalších faktorech.

Podle toho, zda chcete modely používat pro generování textu, zvuku, videa, obrázků a podobně, můžete zvolit jiný typ modelu.

- **Rozpoznávání zvuku a řeči**. Modely typu Whisper jsou stále užitečnými univerzálními modely pro rozpoznávání řeči, ale v současnosti se pro produkční nasazení nabízejí také novější modely převodu řeči na text, například `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, a varianty s diarizací. Pro svůj scénář zhodnoťte podporu jazyků, diarizaci, podporu práce v reálném čase, latenci a náklady. Další informace najdete v [dokumentaci OpenAI k převodu řeči na text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generování obrázků**. DALL-E a Midjourney jsou známé možnosti generování obrázků, ale současná obrazová rozhraní API OpenAI se soustředí na modely GPT Image, například `gpt-image-2`, zatímco běžnou volbou jsou také Stable Diffusion, Imagen, Flux a další rodiny modelů. Porovnejte dodržování pokynů, podporu úprav, řízení stylu, bezpečnostní požadavky a licencování. Další informace najdete v [průvodci OpenAI pro generování obrázků](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) a v kapitole 9 tohoto studijního plánu.

- **Generování textu**. Textové modely dnes zahrnují špičkové modely, modely pro uvažování, menší modely s nízkou latencí i modely s otevřenými vahami. Mezi současné příklady patří modely OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 a Mistral. Nevybírejte pouze podle data vydání nebo ceny; porovnejte kvalitu při plnění úkolů, latenci, délku kontextového okna, používání nástrojů, bezpečnostní chování, dostupnost v regionech a celkové náklady. Dobrým místem pro porovnání modelů dostupných v Azure je [katalog modelů Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) .

- **Multimodalita**. Mnoho současných modelů dokáže zpracovávat více než jen text. Některé přijímají obrazový, zvukový nebo video vstup, některé mohou volat nástroje a specializované modely dokážou generovat obrázky, zvuk nebo video. Například současné modely OpenAI podporují textový a obrazový vstup, modely Gemini mohou v závislosti na variantě podporovat textový, kódový, obrazový, zvukový a video vstup a modely Llama 4 Scout a Maverick jsou multimodální modely s otevřenými vahami. Než na konkrétním modelu založíte pracovní postup, vždy si ověřte podporované vstupní a výstupní modality v jeho kartě.

Výběr modelu vám zajistí určité základní schopnosti, které však nemusí stačit. Často máte firemní data, o kterých potřebujete LLM nějakým způsobem informovat. Existuje několik různých přístupů, kterým se budeme podrobněji věnovat v následujících částech.

### Základní modely a LLM

Pojem základní model [vytvořili výzkumníci ze Stanfordu](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) a definovali ho jako model AI, který splňuje určitá kritéria, například:

- **Je trénován pomocí učení bez učitele nebo samoučením**, což znamená, že je trénován na neoznačených multimodálních datech a jeho trénování nevyžaduje lidskou anotaci ani označování dat.
- **Jde o velmi rozsáhlé modely**, založené na velmi hlubokých neuronových sítích trénovaných na miliardách parametrů.
- **Obvykle mají sloužit jako „základ“ pro další modely**, což znamená, že mohou posloužit jako výchozí bod pro vytváření dalších modelů, například pomocí doladění.

![Základní modely a LLM](../../../translated_images/cs/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [Základní průvodce základními modely a velkými jazykovými modely | od Babar M Bhattiho | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Pro další objasnění tohoto rozdílu uveďme jako historický příklad ChatGPT. První verze ChatGPT používaly jako základní model GPT-3.5. OpenAI pak využila data zaměřená na chat a techniky zarovnání, aby vytvořila doladěnou verzi, která lépe fungovala v konverzačních scénářích, například v chatbotech. Moderní služby AI často přepínají mezi několika variantami modelů, takže název služby a název podkladového modelu nemusí být vždy totožné.

![Základní model](../../../translated_images/cs/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modely s otevřenými vahami/modely s otevřeným zdrojovým kódem a proprietární modely

Dalším způsobem, jak kategorizovat LLM, je rozlišovat, zda mají otevřené váhy, otevřený zdrojový kód, nebo jsou proprietární.

U modelů s otevřeným zdrojovým kódem a modelů s otevřenými vahami jsou artefakty modelu dostupné ke kontrole, stažení nebo přizpůsobení, jejich licence se však liší. Některé jsou plně open source, zatímco jiné mají otevřené váhy, ale jejich použití podléhá omezením. Mohou být užitečné, když firma potřebuje větší kontrolu nad nasazením, umístěním dat, náklady nebo přizpůsobením. Před produkčním nasazením je však stále třeba zkontrolovat licenční podmínky, náklady na provoz, údržbu, bezpečnostní aktualizace a kvalitu vyhodnocení. Mezi příklady patří [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), některé [modely Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)a mnoho modelů hostovaných na [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Proprietární modely vlastní a hostuje poskytovatel. Tyto modely jsou často optimalizované pro spravované produkční použití a mohou nabízet kvalitní podporu, bezpečnostní systémy, integraci nástrojů a škálovatelnost. Zákazníci však obvykle nemohou prohlížet ani upravovat váhy modelu a musí si ověřit podmínky poskytovatele týkající se ochrany soukromí, uchovávání dat, dodržování předpisů a přijatelného použití. Mezi příklady patří [modely OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)a [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Vkládání versus generování obrázků versus generování textu a kódu

LLM lze také kategorizovat podle výstupu, který generují.

Vkládání jsou reprezentace textu převedené do číselné podoby, nazývané vektorové reprezentace (embeddings). Usnadňují strojům porozumět vztahům mezi slovy nebo větami a jiné modely je mohou využívat jako vstup, například klasifikační modely nebo modely shlukování, které dosahují lepších výsledků s číselnými daty. Modely pro vytváření vektorových reprezentací se často používají při transferovém učení: model se natrénuje pro náhradní úlohu, pro kterou je k dispozici velké množství dat, a jeho váhy se pak (vektorové reprezentace) znovu použijí pro jiné navazující úlohy. Příkladem této kategorie jsou [vektorové reprezentace OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vektorová reprezentace](../../../translated_images/cs/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modely pro generování obrázků vytvářejí obrázky. Často se používají k úpravám obrázků, syntéze obrázků a převodu obrázků. Obvykle se trénují na rozsáhlých souborech obrazových dat, například [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), a lze je použít k vytváření nových obrázků nebo k úpravám stávajících obrázků pomocí technik doplňování chybějících částí, zvýšení rozlišení a kolorování. Mezi příklady patří [modely GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modely Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)a modely Imagen.

![Generování obrázků](../../../translated_images/cs/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modely pro generování textu a kódu vytvářejí text nebo kód. Často se používají k sumarizaci textu, překladu a zodpovídání otázek. Modely pro generování textu se obvykle trénují na rozsáhlých textových souborech, například [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), a lze je použít k vytváření nového textu nebo k zodpovídání otázek. Modely pro generování kódu, jako například [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), se často trénují na rozsáhlých souborech kódu, například z GitHubu, a lze je použít k vytváření nového kódu nebo opravě chyb v existujícím kódu.

![Generování textu a kódu](../../../translated_images/cs/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Architektura kodér-dekodér versus pouze dekodér

K vysvětlení různých typů architektur LLM použijme přirovnání.

Představte si, že vám vedoucí zadal úkol připravit kvíz pro studenty. Máte dva kolegy; jeden má na starosti tvorbu obsahu a druhý jeho kontrolu.

Tvůrce obsahu připomíná model pouze s dekodérem: může se podívat na téma, přečíst si, co jste už napsali, a pokračovat v tvorbě obsahu na základě tohoto kontextu. Velmi dobře píše poutavý a informativní obsah, ale nemusí být nejlepší volbou, pokud je úkolem pouze klasifikovat, vyhledat nebo zakódovat informace. Mezi příklady rodin modelů pouze s dekodérem patří modely GPT a Llama.

Kontrolor připomíná model pouze s kodérem: prohlíží si napsaný kurz a odpovědi, všímá si vztahů mezi nimi a rozumí kontextu, ale neumí dobře vytvářet obsah. Příkladem modelu pouze s kodérem je BERT.

Představte si, že bychom měli také někoho, kdo by dokázal kvíz vytvořit i zkontrolovat. To by byl model kodér-dekodér. Příkladem jsou BART a T5.

### Služba versus model

Nyní si vysvětlíme rozdíl mezi službou a modelem. Služba je produkt nabízený poskytovatelem cloudových služeb a často jde o kombinaci modelů, dat a dalších komponent. Model je základní součástí služby a často jde o základní model, například LLM.

Služby bývají optimalizované pro produkční použití a jejich používání prostřednictvím grafického uživatelského rozhraní je často snazší než používání samotných modelů. Ne vždy jsou však dostupné zdarma a jejich používání může vyžadovat předplatné nebo platbu. Na oplátku můžete využívat vybavení a zdroje vlastníka služby, optimalizovat náklady a snadno škálovat. Příkladem služby je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), která nabízí cenový plán s průběžnými platbami, kdy uživatelé platí úměrně tomu, jak často službu používají. Azure OpenAI Service kromě možností modelů nabízí také zabezpečení na podnikové úrovni a rámec pro odpovědnou AI.

Modely jsou artefakty neuronových sítí: parametry, váhy, architektura, tokenizer a podpůrná konfigurace. Provoz modelu lokálně nebo v soukromém prostředí vyžaduje vhodný hardware, infrastrukturu pro obsluhu, monitorování a kompatibilní licenci open source/nebo open-weight, případně komerční licenci. Modely s otevřenými vahami, jako jsou Llama 4 nebo modely Mistral, lze hostovat samostatně, stále však vyžadují výpočetní výkon a provozní odborné znalosti.

## Jak v Azure testovat a opakovaně upravovat různé modely, abyste porozuměli jejich výkonu

Jakmile náš tým prozkoumá současné prostředí LLM a určí několik vhodných kandidátů pro své scénáře, dalším krokem je otestovat je na vlastních datech a pracovní zátěži. Jde o opakující se proces založený na experimentech a měřeních.
Většina modelů, které jsme zmínili v předchozích odstavcích (modely OpenAI, modely s otevřenými vahami, jako jsou Llama 4 a Mistral, a modely z Hugging Face) je k dispozici v [modelech Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), dříve Azure AI Studio/Azure AI Foundry je jednotná platforma Azure pro tvorbu aplikací a agentů AI. Vývojářům pomáhá spravovat celý životní cyklus od experimentování a vyhodnocování až po nasazení, monitorování a správu. Katalog modelů v Microsoft Foundry uživatelům umožňuje:

- Najít v katalogu požadovaný základní model, včetně modelů prodávaných společností Azure i modelů od partnerských a komunitních poskytovatelů. Uživatelé mohou filtrovat podle úlohy, poskytovatele, licence, možnosti nasazení nebo názvu.

![Katalog modelů](../../../translated_images/cs/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Prohlédnout si kartu modelu, včetně podrobného popisu zamýšleného použití a trénovacích dat, ukázek kódu a výsledků vyhodnocení v interní knihovně vyhodnocení.

![Karta modelu](../../../translated_images/cs/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Porovnat srovnávací testy napříč modely a datovými sadami dostupnými v oboru a posoudit, který z nich vyhovuje obchodnímu scénáři, a to prostřednictvím podokna [Srovnávací testy modelů](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Srovnávací testy modelů](../../../translated_images/cs/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Doladit podporované modely na vlastních trénovacích datech a zlepšit jejich výkon v konkrétní pracovní zátěži s využitím možností experimentování a sledování v Microsoft Foundry.

![Doladění modelu](../../../translated_images/cs/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Nasadit původní předtrénovaný model nebo jeho doladěnou verzi na vzdálený koncový bod pro odvozování v reálném čase, a to pomocí spravovaného výpočetního prostředí nebo možností bezserverového nasazení, aby ho mohly využívat aplikace.

![Nasazení modelu](../../../translated_images/cs/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Ne všechny modely v katalogu jsou aktuálně dostupné pro dolaďování a/ani pro nasazení s platbou podle využití. Podrobnosti o možnostech a omezeních modelu najdete na jeho kartě.

## Jak zlepšit výsledky LLM

S naším startupovým týmem jsme prozkoumali různé typy LLM a cloudovou platformu (Microsoft Foundry) která nám umožňuje porovnávat různé modely, vyhodnocovat je na testovacích datech, zlepšovat jejich výkon a nasazovat je na koncové body pro inferenci.

Kdy by ale měli zvážit doladění modelu místo použití předtrénovaného modelu? Existují i jiné způsoby, jak zlepšit výkon modelu při konkrétních úlohách?

Podniky mohou dosáhnout požadovaných výsledků s LLM několika způsoby. Při nasazování LLM do produkčního prostředí si můžete vybrat různé typy modelů s různou mírou trénování a různou úrovní složitosti, nákladů a kvality. Zde je několik možných přístupů:

- **Prompt engineering s kontextem**. Jde o to, abyste při zadávání promptu poskytli dostatek kontextu a získali tak potřebné odpovědi.

- **Generování rozšířené o vyhledávání, RAG**. Vaše data mohou být například v databázi nebo na webovém koncovém bodě. Chcete-li zajistit, aby tato data nebo jejich podmnožina byla zahrnuta do promptu, můžete načíst relevantní data a přidat je do uživatelského promptu.

- **Dolaďování modelu**. V tomto případě model dále trénujete na vlastních datech, díky čemuž je přesnější a lépe reaguje na vaše potřeby, ale může to být nákladné.

![Nasazení LLM](../../../translated_images/cs/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [Čtyři způsoby nasazení LLM v podnicích | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt engineering s kontextem

Předtrénované LLM velmi dobře zvládají obecné úlohy v přirozeném jazyce, a to i při zadání krátkého promptu, například věty k doplnění nebo otázky – jde o takzvané učení „zero-shot“.

Čím lépe však uživatel dokáže svou otázku formulovat pomocí podrobného zadání a příkladů – tedy kontextu –, tím přesnější bude odpověď a tím více bude odpovídat jeho očekáváním. Pokud prompt obsahuje pouze jeden příklad, mluvíme o učení „one-shot“, zatímco při více příkladech jde o učení „few-shot“.
Prompt engineering s kontextem je nejvýhodnější způsob, jak začít.

### Generování rozšířené o vyhledávání (RAG)

LLM mají omezení: při generování odpovědi mohou používat pouze data, která byla využita při jejich trénování. To znamená, že neznají fakta, k nimž došlo po dokončení trénování, a nemohou přistupovat k neveřejným informacím ((například firemním datům)).
To lze vyřešit pomocí RAG, techniky, která rozšiřuje prompt o externí data ve formě úryvků dokumentů s ohledem na omezení délky promptu. Podporují ji nástroje vektorových databází (jako je [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) které načítají užitečné úryvky z různých předem definovaných zdrojů dat a přidávají je do kontextu promptu.

Tato technika je velmi užitečná, když podnik nemá dostatek dat, času ani prostředků na doladění LLM, ale přesto chce zlepšit jeho výkon při konkrétní úloze a omezit riziko halucinovaných, zastaralých nebo nepodložených odpovědí.

### Dolaďování modelu

Dolaďování je proces, který využívá transferové učení k „přizpůsobení“ modelu následné úloze nebo řešení konkrétního problému. Na rozdíl od učení few-shot a RAG vede k vytvoření nového modelu s aktualizovanými váhami a biasy. Vyžaduje sadu trénovacích příkladů, z nichž každý sestává z jednoho vstupu ((promptu)) a odpovídajícího výstupu ((dokončení).).
Tento přístup je vhodné zvolit, pokud:

- **Používáte menší modely pro konkrétní úlohy**. Podnik chce doladit menší model pro úzce vymezenou úlohu, místo aby opakovaně zadával prompty většímu špičkovému modelu. Výsledkem je nákladově efektivnější a rychlejší řešení.

- **Zohledňujete latenci**. Latence je pro daný případ použití důležitá, takže není možné používat velmi dlouhé prompty, nebo se do limitu délky promptu nevejde počet příkladů, z nichž se má model učit.

- **Přizpůsobujete stabilní chování**. Podnik má mnoho kvalitních příkladů a chce, aby model důsledně dodržoval určitý vzor úlohy, formát výstupu, tón nebo styl specifický pro danou oblast. Pokud je hlavním problémem potřeba aktuálních faktů nebo soukromých znalostí, které se často mění, použijte místo samotného dolaďování RAG.

### Trénování modelu

Trénování LLM od začátku je bezpochyby nejobtížnější a nejsložitější přístup. Vyžaduje obrovské množství dat, kvalifikované odborníky a odpovídající výpočetní výkon. Tuto možnost je vhodné zvážit pouze v případě, že má podnik konkrétní případ použití v určité oblasti a velké množství dat zaměřených na tuto oblast.

## Ověření znalostí

Jakým přístupem lze zlepšit výsledky generování LLM?

1. Prompt engineering s kontextem
1. RAG
1. Dolaďování modelu

A: Pomoci mohou všechny tři přístupy. Začněte prompt engineeringem a kontextem, které přinesou rychlé zlepšení, a použijte RAG, když model potřebuje aktuální fakta nebo soukromá firemní data. Dolaďování zvolte, pokud máte dostatek kvalitních příkladů a potřebujete, aby model důsledně dodržoval určitou úlohu, formát, tón nebo vzor typický pro danou oblast.

## 🚀 Výzva

Přečtěte si více o tom, jak můžete [využít RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) ve svém podnikání.

## Skvělá práce, pokračujte v učení

Po dokončení této lekce se podívejte na naši kolekci [vzdělávacích materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 3, kde se podíváme na to, jak [odpovědně tvořit pomocí generativní AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->