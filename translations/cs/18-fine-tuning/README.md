[![Modely s otevřeným zdrojovým kódem](../../../translated_images/cs/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Doladění vašeho LLM

Používání velkých jazykových modelů k vytváření generativních aplikací AI přináší nové výzvy. Jedním z klíčových problémů je zajištění kvality odpovědí ((přesnosti a relevance)) v obsahu, který model vytvoří na základě konkrétního požadavku uživatele. V předchozích lekcích jsme probírali techniky, jako je návrh promptů a generování s podporou vyhledávání, které se snaží tento problém řešit _úpravou vstupního promptu_ pro stávající model.

V dnešní lekci probereme třetí techniku, **doladění**, která se pokouší tento problém řešit _opětovným trénováním samotného modelu_ na dalších datech. Pojďme se na to podívat podrobněji.

## Cíle lekce

Tato lekce představuje koncept dolaďování předtrénovaných jazykových modelů, zkoumá přínosy a výzvy tohoto přístupu a nabízí doporučení, kdy a jak dolaďování použít ke zlepšení výkonu vašich generativních modelů AI.

Na konci této lekce byste měli být schopni odpovědět na následující otázky:

- Co znamená dolaďování jazykových modelů?
- Kdy a proč je dolaďování užitečné?
- Jak mohu doladit předtrénovaný model?
- Jaká omezení má dolaďování?

Připraveni? Pojďme začít.

## Ilustrovaný průvodce

Chcete si před začátkem udělat celkovou představu o tom, čemu se budeme věnovat? Podívejte se na tohoto ilustrovaného průvodce, který popisuje cestu touto lekcí – od seznámení se základními pojmy a motivací k dolaďování až po pochopení procesu a osvědčených postupů při dolaďování. Je to fascinující téma, které stojí za prozkoumání, proto nezapomeňte navštívit stránku [Zdroje](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) s dalšími odkazy, které podpoří vaše samostatné studium!

![Ilustrovaný průvodce dolaďováním jazykových modelů](../../../translated_images/cs/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Co znamená dolaďování jazykových modelů?

Velké jazykové modely jsou z definice _předtrénované_ na rozsáhlých souborech textů z různých zdrojů, včetně internetu. Jak jsme se dozvěděli v předchozích lekcích, ke zlepšení kvality odpovědí modelu na otázky uživatelů potřebujeme techniky, jako je _návrh promptů_ a _generování s podporou vyhledávání_ na otázky uživatelů („prompty“).

Oblíbená technika návrhu promptů spočívá v tom, že modelu poskytneme podrobnější pokyny ohledně očekávané odpovědi, a to buď tak, že uvedeme _instrukce_ (výslovné pokyny) nebo _mu dáme několik příkladů_ (nepřímé pokyny). Tomuto postupu se říká _učení z několika příkladů_ má však dvě omezení:

- Limity počtu tokenů modelu mohou omezit počet příkladů, které lze zadat, a snížit tak účinnost.
- Cena tokenů modelu může prodražit přidávání příkladů do každého promptu a omezit flexibilitu.

Dolaďování je běžný postup v systémech strojového učení, kdy vezmeme předtrénovaný model a znovu jej trénujeme na nových datech, abychom zlepšili jeho výkon při konkrétním úkolu. V případě jazykových modelů můžeme předtrénovaný model doladit _pomocí pečlivě vybrané sady příkladů pro konkrétní úkol nebo oblast použití_ a vytvořit tak **model na míru** který může být pro daný úkol nebo oblast přesnější a relevantnější. Dalším přínosem dolaďování je, že může snížit počet příkladů potřebných pro učení z několika příkladů, a tím i spotřebu tokenů a související náklady.

## Kdy a proč bychom měli modely dolaďovat?

V _tomto_ kontextu máme při hovoru o dolaďování na mysli **supervidované** dolaďování, při kterém se model znovu trénuje **přidáním nových dat** která nebyla součástí původní trénovací datové sady. To se liší od nesupervidovaného dolaďování, při němž se model znovu trénuje na původních datech, ale s jinými hyperparametry.

Je důležité pamatovat na to, že dolaďování je pokročilá technika, která k dosažení požadovaných výsledků vyžaduje určitou úroveň odborných znalostí. Pokud se provede nesprávně, nemusí přinést očekávané zlepšení a může dokonce zhoršit výkon modelu ve vaší cílové oblasti.

Než se tedy naučíte, „jak“ jazykové modely dolaďovat, musíte vědět, „proč“ byste měli zvolit tento postup a „kdy“ s dolaďováním začít. Začněte tím, že si položíte následující otázky:

- **Případ použití**: Jaký je váš _případ použití_ pro dolaďování? Kterou vlastnost současného předtrénovaného modelu chcete zlepšit?
- **Alternativy**: Vyzkoušeli jste _jiné techniky_ k dosažení požadovaných výsledků? Využijte je k vytvoření výchozího srovnávacího základu.
  - Návrh promptů: Vyzkoušejte techniky, jako je prompting s několika příklady relevantních odpovědí. Vyhodnoťte kvalitu odpovědí.
  - Generování s podporou vyhledávání: Zkuste rozšířit prompty o výsledky vyhledávání ve vašich datech. Vyhodnoťte kvalitu odpovědí.
- **Náklady**: Zjistili jste náklady na dolaďování?
  - Možnost doladění – je předtrénovaný model k dispozici pro dolaďování?
  - Úsilí – příprava trénovacích dat, vyhodnocování a úpravy modelu.
  - Výpočetní kapacita – spouštění úloh dolaďování a nasazení doladěného modelu.
  - Data – přístup k dostatečnému množství kvalitních příkladů, které ovlivní výsledek dolaďování.
- **Přínosy**: Ověřili jste přínosy dolaďování?
  - Kvalita – překonal doladěný model výchozí model?
  - Náklady – snižuje zjednodušení promptů spotřebu tokenů?
  - Rozšiřitelnost – můžete základní model upravit pro nové oblasti?

Odpovědi na tyto otázky by vám měly pomoci rozhodnout, zda je dolaďování pro váš případ použití tím správným přístupem. V ideálním případě je tento postup vhodný pouze tehdy, pokud přínosy převáží nad náklady. Jakmile se rozhodnete pokračovat, je čas zamyslet se nad tím, _jak_ můžete předtrénovaný model doladit.

Chcete se dozvědět více o rozhodovacím procesu? Podívejte se na video [Doladit, či nedolaďovat](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Jak můžeme doladit předtrénovaný model?

K doladění předtrénovaného modelu potřebujete:

- předtrénovaný model, který chcete doladit
- datovou sadu pro dolaďování
- trénovací prostředí, ve kterém spustíte úlohu dolaďování
- hostitelské prostředí pro nasazení doladěného modelu

## Dolaďování v Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) je prostředí, ve kterém dnes na Azure dolaďujete, nasazujete a spravujete vlastní modely (sdružuje funkce, které dříve nabízely Azure OpenAI Studio a Azure AI Studio). Než úlohu spustíte, je vhodné se seznámit s možnostmi, které Foundry nabízí, a s osvědčenými postupy doporučenými platformou. Foundry v pozadí používá **LoRA (adaptaci s nízkou hodností)** pro efektivní dolaďování modelů, díky čemuž je trénování rychlejší a dostupnější než opětovné trénování každé váhy.

### Krok 1: Vyberte techniku trénování

Foundry podporuje tři techniky dolaďování. **Začněte s SFT** – pokrývá nejširší škálu scénářů.

| Technika | Co dělá | Kdy ji použít |
| --- | --- | --- |
| **Supervised Fine-Tuning (SFT)** | Trénuje se na dvojicích příkladů/vstupu a výstupu, aby se model naučil vytvářet požadované odpovědi. | Výchozí volba pro většinu úloh: specializace na obor, výkon při plnění úkolů, styl a tón, dodržování instrukcí a jazyková adaptace. |
| **Direct Preference Optimization (DPO)** | Učí se z dvojic _preferovaných a méně preferovaných_ odpovědí, aby výstupy odpovídaly lidským preferencím. | Zlepšení kvality, bezpečnosti a souladu odpovědí, pokud máte k dispozici srovnávací zpětnou vazbu. |
| **Reinforcement Fine-Tuning (RFT)** | Využívá signály odměny od _hodnotitelů_ k optimalizaci složitého chování pomocí posilovaného učení. | Oblasti s objektivními výsledky a náročným uvažováním (matematika, chemie, fyzika) s jednoznačně správnými/a nesprávnými odpověďmi. Vyžaduje větší odbornost v oblasti strojového učení. |

### Krok 2: Vyberte úroveň trénování

Foundry umožňuje zvolit, jak a kde bude trénování probíhat:

- **Standardní** – trénuje v oblasti vašeho prostředku a zaručuje umístění dat. Použijte, pokud data musí zůstat v určité oblasti.
- **Globální** – levnější a rychlejší zařazení do fronty díky využití kapacity mimo vaši oblast (data a váhy se kopírují do oblasti trénování). Dobrá výchozí volba, pokud umístění dat není požadavkem.
- **Vývojářská** – nejnižší náklady díky využití nečinné kapacity, bez záruk/SLA (úlohy mohou být přerušeny a později obnoveny). Ideální pro experimentování.

### Krok 3: Vyberte základní model

> **Omezení životního cyklu (stav ověřený 11. prosince 2026):** Cvičení se `gpt-4.1-mini` SFT nemá potvrzenou podporu po **11. červnu 2027**. Azure uvádí ukončení podpory trénování (nejdříve **14. dubna 2027** pro stávající zákazníky) odděleně od ukončení podpory nasazení doladěných modelů (**14. října 2027**). Samoobslužné dolaďování OpenAI se přímo ukončuje **15. prosince 2026**. Zachovejte vzdělávací cíl SFT: model, který podporuje odvozování nebo dolaďování pomocí posilování, automaticky nenahrazuje SFT. Před spuštěním úlohy si ověřte [přehled životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

V [aktuální tabulce podpory trénování](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) jsou uvedeny modely s podporou SFT, DPO a RFT. Podpora trénování je oddělená od podpory poskytování výsledného modelu: datum ukončení podpory odvozování modelu nezaručuje podporu trénování.

Model OpenAI `gpt-oss-20b` je možnou cestou migrace pro SFT, nikoli potvrzenou náhradou. Foundry dokumentuje Managed Training s trénováním v zóně Data nebo Global a nasazení serverless s **Global Standard בלבד**; ; nemusíte zajišťovat GPU pro trénování. Ověřený harmonogram ukončení podpory však nepotvrzuje období podpory trénování a poskytování doladěného modelu až do **11. června 2027**. Datum nabídky `gpt-oss-120b` odvozování se na to nevztahuje `gpt-oss-20b`.

Před migrací notebooku musí jeho správce potvrdit časový horizont podpory, způsobilý trénovací prostředek a oblast, přístup k vybranému modelu a rozpočet na trénování a poskytování modelu. Průvodce [SFT pro Python](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) popisuje rozhraní API Azure v1 pro nahrávání a spouštění úloh. Migrace také vyžaduje explicitní krok nasazení před odvozováním; ID doladěného modelu OpenAI není názvem nasazení v Azure. Stávající cvičení ponechte označené jako blokované, dokud tyto kontroly nebudou dokončeny, místo abyste SFT bez upozornění změnili na RFT.

> Foundry nabízí dva způsoby nasazení: **bezserverové** (cenové nastavení podle spotřeby, bez nutnosti spravovat kvótu GPU, pro modely OpenAI a vybrané modely) a **spravované výpočetní prostředí** (vlastní virtuální počítače přes Azure Machine Learning pro nejširší nabídku modelů). Většina uživatelů by měla začít s bezserverovým nasazením.

### Osvědčené postupy Foundry

- **Nejprve určete výchozí stav.** Změřte výkon základního modelu pomocí návrhu promptů a RAG _ještě před_ dolaďováním, abyste mohli prokázat zlepšení.
- **Začněte v malém a pak rozsah zvětšujte.** Začněte s 50–100 kvalitními příklady, abyste ověřili přístup, a poté počet pro produkční použití zvyšte na 500 a více. Kvalita je důležitější než množství – vyřaďte nekvalitní příklady.
- **Správně naformátujte data.** Trénovací a validační soubory musí být ve formátu JSONL, kódované v UTF-8, **s BOM**, a mít méně než 512 MB. Použijte formát zpráv chat completions. Vždy připojte validační soubor, abyste mohli sledovat přeučení.
- **Při odvozování zachovejte systémový prompt z trénování.** Při volání modelu použijte stejnou systémovou zprávu jako při jeho trénování.
- **Vyhodnoťte kontrolní body – nenasazujte bez rozmyslu poslední.** Foundry uchovává poslední tři epochy jako nasaditelné kontrolní body. Sledujte `train_loss` / `valid_loss` a přesnost tokenů, abyste vybrali ten, který se nejlépe zobecňuje.
- **Při měření kvality sledujte i náklady na tokeny** při porovnávání doladěného modelu s výchozím modelem.
- **Opakujte dolaďování průběžně.** Již doladěný model můžete doladit znovu na nových datech (podporováno pro modely OpenAI).
- **Nezapomeňte na náklady na hostování.** Za nasazený vlastní model se účtuje hodinová sazba a neaktivní nasazení se po 15 dnech odstraní – ukliďte vše, co nepotřebujete.

Projděte si návod od začátku do konce v části [Přizpůsobení modelu pomocí dolaďování](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)a až budete připraveni vyzkoušet další techniky, podívejte se na průvodce pro [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) a [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) .

## Dolaďování v praxi

Následující zdroje ukazují pracovní postup dolaďování s pečlivě vybranými datovými sadami. Než spustíte placenou úlohu, ověřte u každého výukového kurzu model a hostitelskou službu podle výše uvedeného přehledu životního cyklu. Budete potřebovat účet u konkrétního poskytovatele a přístup k příslušnému modelu a datovým sadám.

| Poskytovatel     | Výukový kurz                                                                                                                                                                       | Popis                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Jak doladit chatovací modely](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Naučte se doladit aktuální chatovací model OpenAI pro konkrétní oblast („asistent pro recepty“) přípravou trénovacích dat, spuštěním úlohy dolaďování a použitím doladěného modelu k odvozování.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Přizpůsobení modelu pomocí dolaďování](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Naučte se doladit aktuálně podporovaný model, například `gpt-4.1-mini` **v Azure** pomocí Microsoft Foundry: připravte a nahrajte trénovací a validační data, spusťte úlohu dolaďování a poté nasaďte a použijte nový model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Dolaďování LLM s Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Tento blogový příspěvek vás provede dolaďováním _otevřeného LLM_ (např.: `CodeLlama 7B`) pomocí knihovny [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) a [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) s otevřenými [datovými sadami](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) na Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Dolaďování LLM s AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (nebo AutoTrain Advanced) je knihovna Pythonu vyvinutá společností Hugging Face, která umožňuje dolaďování pro mnoho různých úloh, včetně dolaďování LLM. AutoTrain je řešení bez nutnosti programování a dolaďování lze provádět ve vlastním cloudu, na Hugging Face Spaces nebo lokálně. Podporuje webové grafické rozhraní, CLI i trénování pomocí konfiguračních souborů YAML.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Dolaďování LLM s Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth je open-source framework, který podporuje dolaďování LLM a posilované učení (RL). Unsloth zjednodušuje lokální trénování, vyhodnocování a nasazování pomocí připravených [notebooků](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Podporuje také převod textu na řeč (TTS), modely BERT a multimodální modely. Chcete-li začít, přečtěte si jejich podrobný návod krok za krokem [Průvodce dolaďováním LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Úkol

Vyberte si jeden z výše uvedených návodů a postupujte podle něj. _Pro referenci můžeme některé z těchto návodů zpracovat také ve verzi pro Jupyter Notebooks v tomto repozitáři. Nejnovější verze najdete přímo v původních zdrojích_.

## Skvělá práce! Pokračujte v učení.

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

Gratulujeme!! Dokončili jste poslední lekci kurzu ze série v2! Nepřestávejte se učit a tvořit. \*\*Podívejte se na stránku [ZDROJE](RESOURCES.md?WT.mc_id=academic-105485-koreyst) se seznamem dalších doporučení právě k tomuto tématu.

Naše série lekcí v1 byla také aktualizována o další úkoly a koncepty. Věnujte tedy chvíli osvěžení svých znalostí – a prosíme, [podělte se o své otázky a zpětnou vazbu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) abyste nám pomohli tyto lekce pro komunitu vylepšit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->