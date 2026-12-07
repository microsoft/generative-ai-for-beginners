# Zkoumání a porovnávání různých LLM

[![Zkoumání a porovnávání různých LLM](../../../translated_images/cs/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknutím na obrázek výše zobrazíte video této lekce_

V předchozí lekci jsme viděli, jak generativní AI mění technologickou scénu, jak fungují velké jazykové modely (LLM) a jak je může firma – jako náš startup – využít pro své případy užití a růst! V této kapitole chceme porovnat různé typy velkých jazykových modelů (LLM), abychom porozuměli jejich výhodám a nevýhodám.

Dalším krokem na cestě našeho startupu je prozkoumat současnou nabídku LLM a zjistit, které modely jsou vhodné pro náš případ užití.

## Úvod

Tato lekce se bude věnovat:

- Různým typům LLM v současné nabídce.
- Testování, iterování a porovnávání různých modelů pro váš případ užití v Azure.
- Nasazení LLM.

## Cíle výuky

Po dokončení této lekce budete schopni:

- Vybrat správný model pro svůj případ užití.
- Porozumět tomu, jak testovat, iterovat a zlepšovat výkon modelu.
- Vědět, jak firmy nasazují modely.

## Seznamte se s různými typy LLM

LLM lze kategorizovat několika způsoby podle jejich architektury, trénovacích dat a případů užití. Porozumění těmto rozdílům našemu startupu pomůže vybrat správný model pro daný scénář a pochopit, jak testovat, iterovat a zlepšovat výkon.

Existuje mnoho různých typů LLM modelů. Výběr modelu závisí na tom, k čemu ho chcete používat, jaká máte data, kolik jste ochotni zaplatit a na dalších faktorech.

Podle toho, zda chcete modely používat pro text, zvuk, video, generování obrázků a podobně, můžete zvolit jiný typ modelu.

- **Rozpoznávání zvuku a řeči**. Modely typu Whisper jsou stále užitečnými univerzálními modely pro rozpoznávání řeči, ale mezi současné možnosti pro produkční nasazení nyní patří také novější modely převodu řeči na text, jako jsou `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` a varianty s diarizací. Pro svůj scénář vyhodnoťte pokrytí jazyků, diarizaci, podporu v reálném čase, latenci a náklady. Další informace najdete v [dokumentaci OpenAI k převodu řeči na text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generování obrázků**. DALL-E a Midjourney jsou známé možnosti pro generování obrázků, ale současná obrazová rozhraní API OpenAI se zaměřují na modely GPT Image, jako je `gpt-image-2`, zatímco běžně se používají také Stable Diffusion, Imagen, Flux a další rodiny modelů. Porovnejte dodržování pokynů v zadání, podporu úprav, řízení stylu, bezpečnostní požadavky a licencování. Další informace najdete v [příručce OpenAI ke generování obrázků](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) a v kapitole 9 tohoto kurikula.

- **Generování textu**. Textové modely dnes zahrnují špičkové modely, modely pro uvažování, menší modely s nízkou latencí i modely s otevřenými vahami. Mezi současné příklady patří modely OpenAI GPT-5.x, modely Anthropic Claude 4.x, modely Google Gemini 3.x, modely Meta Llama 4 a modely Mistral. Nevybírejte pouze podle data vydání nebo ceny; porovnejte kvalitu při plnění úloh, latenci, velikost kontextového okna, využití nástrojů, bezpečnostní chování, dostupnost v jednotlivých regionech a celkové náklady. [Katalog modelů Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) je vhodným místem pro porovnávání modelů dostupných v Azure.

- **Multimodalita**. Mnoho současných modelů dokáže zpracovávat více než jen text. Některé přijímají obrazové, zvukové nebo video vstupy, některé mohou volat nástroje a specializované modely dokážou generovat obrázky, zvuk nebo video. Například současné modely OpenAI podporují textový a obrazový vstup, modely Gemini mohou v závislosti na variantě podporovat textové, kódové, obrazové, zvukové a video vstupy a Llama 4 Scout a Maverick jsou multimodální modely s otevřenými vahami již ze své podstaty. Než na daném modelu založíte pracovní postup, vždy si na jeho kartě ověřte podporované vstupní a výstupní modality.

Výběrem modelu získáte určité základní schopnosti, které však nemusí stačit. Firmy často mají vlastní data, o kterých je nějakým způsobem potřeba informovat LLM. Existuje několik různých možností, jak k tomu přistoupit; více se o nich dozvíte v následujících částech.

### Základní modely a LLM

Termín základní model [vytvořili výzkumníci ze Stanfordu](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) a definovali ho jako model AI, který splňuje určitá kritéria, například:

- **Jsou trénovány pomocí učení bez učitele nebo samoučením**, což znamená, že se trénují na neoznačených multimodálních datech a pro proces trénování nevyžadují lidskou anotaci ani označování dat.
- **Jde o velmi rozsáhlé modely**, založené na velmi hlubokých neuronových sítích trénovaných na miliardách parametrů.
- **Obvykle mají sloužit jako „základ“ pro další modely**, což znamená, že je lze použít jako výchozí bod pro vytváření dalších modelů, například pomocí dolaďování.

![Základní modely a LLM](../../../translated_images/cs/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [Základní průvodce základními modely a velkými jazykovými modely | Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Abychom tento rozdíl ještě více objasnili, uveďme jako historický příklad ChatGPT. První verze ChatGPT používaly jako základní model GPT-3.5. OpenAI pak využila data specifická pro konverzaci a techniky zarovnání a vytvořila vyladěnou verzi, která dosahovala lepších výsledků v konverzačních scénářích, například u chatbotů. Moderní služby AI často přepínají mezi několika variantami modelů, takže název služby a název modelu, který je v jejím základu, nemusí být vždy totožné.

![Základní model](../../../translated_images/cs/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modely s otevřenými vahami / open source a proprietární modely

Dalším způsobem kategorizace LLM je rozdělení na modely s otevřenými vahami, modely open source a proprietární modely.

Modely open source a modely s otevřenými vahami zpřístupňují artefakty modelu ke kontrole, stažení nebo úpravám, jejich licence se však liší. Některé jsou plně open source, jiné jsou modely s otevřenými vahami, které mají omezení použití. Mohou být užitečné, když firma potřebuje větší kontrolu nad nasazením, umístěním dat, náklady nebo možnostmi přizpůsobení. Týmy však před jejich použitím v produkčním prostředí stále musí zkontrolovat licenční podmínky, náklady na provoz, údržbu, aktualizace zabezpečení a kvalitu vyhodnocení. Příklady zahrnují [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), některé [modely Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) a mnoho modelů hostovaných na [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Proprietární modely vlastní a hostuje jejich poskytovatel. Tyto modely jsou často optimalizované pro spravované produkční použití a mohou nabízet kvalitní podporu, bezpečnostní systémy, integraci nástrojů a škálovatelnost. Zákazníci však obvykle nemohou kontrolovat ani upravovat váhy modelu a musí si prostudovat podmínky poskytovatele týkající se ochrany soukromí, uchovávání dat, dodržování předpisů a přijatelného použití. Příklady zahrnují [modely OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) a [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Vkládání, generování obrázků a generování textu a kódu

LLM lze také kategorizovat podle výstupu, který generují.

Vkládání představuje skupinu modelů, které dokážou převést text do číselné podoby zvané vektorová reprezentace neboli embedding. Jde o číselné znázornění vstupního textu. Vektory usnadňují strojům porozumět vztahům mezi slovy nebo větami a mohou sloužit jako vstupy pro jiné modely, například klasifikační nebo shlukovací modely, které dosahují lepších výsledků s číselnými daty. Modely pro tvorbu vektorových reprezentací se často používají při transfer learningu, kdy se model vytváří pro pomocnou úlohu, pro niž existuje velké množství dat, a jeho váhy (vektorové reprezentace) se pak znovu použijí pro další navazující úlohy. Příkladem této kategorie jsou [vektorové reprezentace OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vektorová reprezentace](../../../translated_images/cs/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modely pro generování obrázků jsou modely, které obrázky vytvářejí. Často se používají k úpravám, syntéze a transformaci obrázků. Tyto modely se často trénují na rozsáhlých datových sadách obrázků, například [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), a lze je použít k vytváření nových obrázků nebo úpravě stávajících obrázků pomocí technik doplňování chybějících částí, zvýšení rozlišení a kolorování. Příklady zahrnují [modely GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modely Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) a modely Imagen.

![Generování obrázků](../../../translated_images/cs/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modely pro generování textu a kódu jsou modely, které vytvářejí text nebo kód. Často se používají ke shrnování textu, překladu a zodpovídání otázek. Modely pro generování textu se často trénují na rozsáhlých textových datových sadách, například [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), a lze je použít k vytváření nového textu nebo zodpovídání otázek. Modely pro generování kódu, jako je [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), se často trénují na rozsáhlých datových sadách kódu, například na GitHubu, a lze je použít k vytváření nového kódu nebo opravám chyb v existujícím kódu.

![Generování textu a kódu](../../../translated_images/cs/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Architektura encoder-decoder a pouze decoder

Když budeme mluvit o různých typech architektur LLM, použijme přirovnání.

Představte si, že vám manažer zadal úkol napsat pro studenty kvíz. Máte dva kolegy; jeden má na starosti tvorbu obsahu a druhý jeho kontrolu.

Tvůrce obsahu připomíná model pouze s decoderem: může se podívat na téma, zkontrolovat, co už jste napsali, a pak pokračovat v generování obsahu na základě tohoto kontextu. Velmi dobře vytváří poutavý a informativní obsah, ale nemusí být vždy nejlepší volbou, když je úkolem pouze klasifikovat, vyhledávat nebo kódovat informace. Příklady rodin modelů pouze s decoderem zahrnují modely GPT a Llama.

Kontrolor připomíná model pouze s encoderem: prohlíží si napsaný kurz a odpovědi, všímá si vztahů mezi nimi a rozumí kontextu, ale neumí dobře vytvářet obsah. Příkladem modelu pouze s encoderem je BERT.

Představte si, že by někdo dokázal kvíz vytvořit i zkontrolovat; šlo by o model encoder-decoder. Příklady jsou BART a T5.

### Služba a model

Nyní si vysvětlíme rozdíl mezi službou a modelem. Služba je produkt nabízený poskytovatelem cloudových služeb a často jde o kombinaci modelů, dat a dalších komponent. Model je základní komponentou služby a často jde o základní model, například LLM.

Služby bývají optimalizované pro produkční použití a díky grafickému uživatelskému rozhraní se často používají snadněji než modely. Služby však nemusí být vždy dostupné zdarma a jejich používání může vyžadovat předplatné nebo platbu výměnou za využití vybavení a prostředků vlastníka služby, optimalizaci výdajů a snadné škálování. Příkladem služby je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), která nabízí tarif s platbou podle využití, což znamená, že uživatelům se účtuje částka úměrná tomu, jak moc službu používají. Azure OpenAI Service kromě schopností modelů nabízí také zabezpečení na podnikové úrovni a rámec pro odpovědnou AI.

Modely jsou artefakty neuronových sítí: parametry, váhy, architektura, tokenizer a podpůrná konfigurace. Spouštění modelu lokálně nebo v soukromém prostředí vyžaduje vhodný hardware, infrastrukturu pro provoz, monitorování a buď kompatibilní licenci open source / s otevřenými vahami, nebo komerční licenci. Modely s otevřenými vahami, jako jsou Llama 4 nebo modely Mistral, lze hostovat vlastními silami, stále však vyžadují výpočetní výkon a provozní odborné znalosti.

## Jak v Azure testovat a iterovat s různými modely a porozumět jejich výkonu

Jakmile náš tým prozkoumá současnou nabídku LLM a vybere několik vhodných kandidátů pro své scénáře, dalším krokem je otestovat je na vlastních datech a při vlastním pracovním zatížení. Jde o iterativní proces založený na experimentech a měřeních.
Většina modelů zmíněných v předchozích odstavcích (modely OpenAI, modely s otevřenými vahami, jako jsou Llama 4 a Mistral, a modely Hugging Face) je dostupná v [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), dříve Azure AI Studio/Azure AI Foundry, je jednotná platforma Azure pro vytváření aplikací a agentů AI. Vývojářům pomáhá spravovat celý životní cyklus od experimentování a vyhodnocování až po nasazení, monitorování a správu. Katalog modelů v Microsoft Foundry umožňuje uživatelům:

- Najít v katalogu požadovaný základní model, včetně modelů prodávaných Azure i modelů od partnerských a komunitních poskytovatelů. Uživatelé mohou filtrovat podle úlohy, poskytovatele, licence, možnosti nasazení nebo názvu.

![Katalog modelů](../../../translated_images/cs/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Prohlédnout si kartu modelu, která obsahuje podrobný popis zamýšleného použití a trénovacích dat, ukázky kódu a výsledky vyhodnocení v interní knihovně vyhodnocení.

![Karta modelu](../../../translated_images/cs/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Porovnat srovnávací testy modelů a datových sad dostupných v oboru a zjistit, který model nejlépe odpovídá obchodnímu scénáři, pomocí podokna [Srovnávací testy modelů](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Srovnávací testy modelů](../../../translated_images/cs/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Doladit podporované modely na vlastních trénovacích datech a zlepšit jejich výkon při konkrétním pracovním zatížení s využitím možností experimentování a sledování v Microsoft Foundry.

![Doladění modelu](../../../translated_images/cs/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Nasadit původní předtrénovaný model nebo jeho doladěnou verzi na vzdálený koncový bod pro odvozování v reálném čase s využitím spravovaného výpočetního prostředí nebo možností bezserverového nasazení, aby ho mohly používat aplikace.

![Nasazení modelu](../../../translated_images/cs/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Ne všechny modely v katalogu jsou momentálně dostupné pro doladění a/nebo nasazení s platbou podle spotřeby. Podrobnosti o možnostech a omezeních modelu najdete na jeho kartě.

## Zlepšování výsledků LLM

S naším startupovým týmem jsme prozkoumali různé druhy LLM a cloudovou platformu (Microsoft Foundry), která nám umožňuje porovnávat různé modely, vyhodnocovat je na testovacích datech, zlepšovat jejich výkon a nasazovat je na inferenčních koncových bodech.

Kdy by ale měli zvážit doladění modelu namísto použití předtrénovaného modelu? Existují i jiné přístupy ke zlepšení výkonu modelu u konkrétních úloh?

Podnik může využít několik přístupů, aby získal od LLM potřebné výsledky. Při nasazení LLM do produkčního prostředí můžete vybírat z různých typů modelů s různou mírou trénování a různou úrovní složitosti, nákladů a kvality. Zde je několik různých přístupů:

- **Inženýrství promptů s kontextem**. Cílem je poskytnout při zadávání promptu dostatek kontextu, abyste získali požadované odpovědi.

- **Generování s rozšířeným vyhledáváním (RAG)**. Vaše data mohou například existovat v databázi nebo na webovém koncovém bodu. Aby tato data nebo jejich podmnožina byla zahrnuta při zadávání promptu, můžete načíst relevantní data a přidat je do promptu uživatele.

- **Doladěný model**. V tomto případě model dále trénujete na vlastních datech, díky čemuž je přesnější a lépe reaguje na vaše potřeby, ale může to být nákladné.

![Nasazení LLM](../../../translated_images/cs/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázku: [Čtyři způsoby nasazení LLM v podnicích | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Inženýrství promptů s kontextem

Předtrénované LLM velmi dobře zvládají obecné úlohy zpracování přirozeného jazyka, a to i tehdy, když jim zadáte jen krátký prompt, například větu k dokončení nebo otázku – takzvané učení „zero-shot“.

Čím lépe však uživatel svou otázku vymezí podrobným zadáním a příklady – tedy kontextem –, tím přesnější bude odpověď a tím lépe bude odpovídat očekáváním uživatele. V takovém případě mluvíme o učení „one-shot“, pokud prompt obsahuje pouze jeden příklad, a o učení „few-shot“, pokud obsahuje více příkladů.
Inženýrství promptů s kontextem je nejúspornější způsob, jak začít.

### Generování s rozšířeným vyhledáváním (RAG)

LLM mají omezení: k vytvoření odpovědi mohou použít pouze data, která byla využita při jejich trénování. To znamená, že neznají skutečnosti, které nastaly až po dokončení jejich trénování, a nemají přístup k neveřejným informacím (například k firemním datům).
To lze vyřešit pomocí RAG, techniky, která rozšiřuje prompt o externí data ve formě úryvků dokumentů a zohledňuje limity délky promptu. Podporují ji nástroje pro vektorové databáze (například [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), které načítají užitečné úryvky z různých předem definovaných zdrojů dat a přidávají je do kontextu promptu.

Tato technika je velmi užitečná, když podnik nemá dostatek dat, času nebo zdrojů na doladění LLM, ale přesto chce zlepšit výkon u konkrétní úlohy a omezit riziko halucinovaných, zastaralých nebo nepodložených odpovědí.

### Doladěný model

Doladění je proces, který využívá transfer learning k „přizpůsobení“ modelu následné úloze nebo řešení konkrétního problému. Na rozdíl od učení few-shot a RAG vede k vytvoření nového modelu s aktualizovanými váhami a posuny. Vyžaduje sadu trénovacích příkladů, z nichž každý sestává z jednoho vstupu (promptu) a příslušného výstupu (dokončení).
Tento přístup je vhodnější, pokud:

- **Používáte menší modely určené pro konkrétní úlohy**. Podnik chce doladit menší model pro úzce zaměřenou úlohu, místo aby opakovaně zadával prompty většímu špičkovému modelu, a získat tak nákladově efektivnější a rychlejší řešení.

- **Zohledňujete latenci**. Latence je pro konkrétní případ použití důležitá, takže nelze použít velmi dlouhé prompty, nebo se počet příkladů, ze kterých by se měl model učit, nevejde do limitu délky promptu.

- **Přizpůsobujete stabilní chování**. Podnik má mnoho kvalitních příkladů a chce, aby model důsledně dodržoval vzorec úlohy, výstupní formát, tón nebo styl specifický pro danou doménu. Pokud je hlavním problémem aktuálnost faktů nebo soukromé znalosti, které se často mění, použijte RAG a nespoléhejte se pouze na doladění.

### Trénovaný model

Trénování LLM od začátku je bezpochyby nejobtížnějším a nejsložitějším přístupem, který vyžaduje obrovské množství dat, kvalifikované pracovníky a odpovídající výpočetní výkon. O této možnosti by se mělo uvažovat pouze v případě, že podnik má specifický případ použití v určité doméně a velké množství dat zaměřených na tuto doménu.

## Ověření znalostí

Jaký přístup by mohl být vhodný ke zlepšení výsledků generování LLM?

1. Inženýrství promptů s kontextem
1. RAG
1. Doladěný model

O: Pomoci mohou všechny tři přístupy. Pro rychlé zlepšení začněte inženýrstvím promptů a kontextem. Pokud model potřebuje aktuální fakta nebo soukromá firemní data, použijte RAG. Doladění zvolte, když máte dostatek kvalitních příkladů a potřebujete, aby model důsledně dodržoval konkrétní úlohu, formát, tón nebo vzorec specifický pro danou doménu.

## 🚀 Výzva

Přečtěte si více o tom, jak můžete [využít RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) ve svém podnikání.

## Skvělá práce, pokračujte v učení

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 3, kde se podíváme na to, jak [zodpovědně vytvářet řešení s generativní AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->