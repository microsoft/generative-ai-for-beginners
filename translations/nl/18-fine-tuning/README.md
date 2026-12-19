[![Open-sourcemodellen](../../../translated_images/nl/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Je LLM finetunen

Het gebruik van grote taalmodellen om generatieve AI-toepassingen te bouwen brengt nieuwe uitdagingen met zich mee. Een belangrijk aandachtspunt is ervoor zorgen dat antwoorden van het model van goede kwaliteit zijn (nauwkeurig en relevant) in de inhoud die het model genereert voor een bepaald gebruikersverzoek. In eerdere lessen hebben we technieken besproken zoals prompt engineering en retrieval-augmented generation, die het probleem proberen op te lossen door _de promptinvoer aan te passen_ voor het bestaande model.

In de les van vandaag bespreken we een derde techniek, **finetuning**, die de uitdaging probeert aan te pakken door _het model zelf opnieuw te trainen_ met aanvullende gegevens. Laten we de details bekijken.

## Leerdoelen

In deze les maak je kennis met het concept finetuning voor vooraf getrainde taalmodellen, verken je de voordelen en uitdagingen van deze aanpak en krijg je richtlijnen over wanneer en hoe je finetuning gebruikt om de prestaties van je generatieve AI-modellen te verbeteren.

Aan het einde van deze les kun je de volgende vragen beantwoorden:

- Wat is finetuning voor taalmodellen?
- Wanneer en waarom is finetuning nuttig?
- Hoe kan ik een vooraf getraind model finetunen?
- Wat zijn de beperkingen van finetuning?

Klaar? Laten we beginnen.

## Geïllustreerde gids

Wil je een overzicht krijgen van wat we gaan behandelen voordat we beginnen? Bekijk deze geïllustreerde gids, die het leertraject voor deze les beschrijft: van het leren van de kernconcepten en de beweegredenen voor finetuning tot inzicht in het proces en de aanbevolen werkwijzen voor het uitvoeren van de finetuning. Dit is een fascinerend onderwerp om te verkennen, dus vergeet niet de pagina met [bronnen](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) te bekijken voor aanvullende links die je zelfstudietraject ondersteunen!

![Geïllustreerde gids voor het finetunen van taalmodellen](../../../translated_images/nl/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Wat is finetuning voor taalmodellen?

Grote taalmodellen zijn per definitie _vooraf getraind_ op grote hoeveelheden tekst uit uiteenlopende bronnen, waaronder het internet. Zoals we in eerdere lessen hebben geleerd, hebben we technieken nodig zoals _prompt engineering_ en _retrieval-augmented generation_ om de kwaliteit van de antwoorden van het model op vragen van gebruikers te verbeteren (‘prompts’).

Een populaire techniek binnen prompt engineering bestaat erin het model meer aanwijzingen te geven over wat er in het antwoord wordt verwacht, bijvoorbeeld door _instructies te geven_ (expliciete aanwijzingen) of _het een paar voorbeelden te geven_ (impliciete aanwijzingen). Dit wordt _few-shot learning_ genoemd, maar het heeft twee beperkingen:

- De limieten voor modeltokens kunnen het aantal voorbeelden dat je kunt geven beperken en de effectiviteit ervan verminderen.
- De kosten van modeltokens kunnen het duur maken om aan elke prompt voorbeelden toe te voegen en de flexibiliteit beperken.

Finetuning is een gangbare praktijk in machinelearning-systemen waarbij we een vooraf getraind model met nieuwe gegevens opnieuw trainen om de prestaties ervan voor een specifieke taak te verbeteren. In de context van taalmodellen kunnen we het vooraf getrainde model finetunen _met een zorgvuldig samengestelde reeks voorbeelden voor een bepaalde taak of toepassingsdomein_ om een **aangepast model** te maken dat voor die specifieke taak of dat domein nauwkeuriger en relevanter kan zijn. Een bijkomend voordeel van finetuning is dat er ook minder voorbeelden nodig kunnen zijn voor few-shot learning, waardoor het aantal gebruikte tokens en de bijbehorende kosten afnemen.

## Wanneer en waarom zouden we modellen finetunen?

In _deze_ context bedoelen we met finetuning **begeleide** finetuning, waarbij de hertraining plaatsvindt door **nieuwe gegevens toe te voegen** die geen deel uitmaakten van de oorspronkelijke trainingsdataset. Dit verschilt van een onbegeleide finetuningaanpak, waarbij het model met de oorspronkelijke gegevens opnieuw wordt getraind, maar met andere hyperparameters.

Het belangrijkste om te onthouden is dat finetuning een geavanceerde techniek is waarvoor een bepaald niveau van expertise nodig is om de gewenste resultaten te behalen. Als het niet goed wordt uitgevoerd, levert het mogelijk niet de verwachte verbeteringen op en kunnen de prestaties van het model voor het beoogde domein zelfs achteruitgaan.

Voordat je leert ‘hoe’ je taalmodellen finetunet, moet je dus weten ‘waarom’ je voor deze aanpak zou kiezen en ‘wanneer’ je met het finetuningproces begint. Begin met jezelf de volgende vragen te stellen:

- **Toepassing**: Wat is je _toepassing_ voor finetuning? Welk aspect van het huidige vooraf getrainde model wil je verbeteren?
- **Alternatieven**: Heb je _andere technieken_ geprobeerd om de gewenste resultaten te behalen? Gebruik ze om een basislijn voor vergelijking op te stellen.
  - Prompt engineering: probeer technieken zoals few-shot prompting met voorbeelden van relevante promptantwoorden. Beoordeel de kwaliteit van de antwoorden.
  - Retrieval-augmented generation: probeer prompts aan te vullen met zoekresultaten uit je gegevens. Beoordeel de kwaliteit van de antwoorden.
- **Kosten**: Heb je de kosten van finetuning in kaart gebracht?
  - Finetunemogelijkheid: is het vooraf getrainde model beschikbaar voor finetuning?
  - Inspanning: voor het voorbereiden van trainingsgegevens en het evalueren en verfijnen van het model.
  - Rekenkracht: voor het uitvoeren van finetuning-taken en het implementeren van het gefinetunede model
  - Gegevens: toegang tot voldoende voorbeelden van goede kwaliteit om de effecten van finetuning te benutten
- **Voordelen**: Heb je de voordelen van finetuning bevestigd?
  - Kwaliteit: presteerde het gefinetunede model beter dan de basislijn?
  - Kosten: vermindert het het aantal gebruikte tokens door prompts te vereenvoudigen?
  - Uitbreidbaarheid: kun je het basismodel opnieuw inzetten voor nieuwe domeinen?

Door deze vragen te beantwoorden, kun je bepalen of finetuning de juiste aanpak is voor jouw toepassing. Idealiter is de aanpak alleen geschikt als de voordelen opwegen tegen de kosten. Zodra je besluit door te gaan, is het tijd om na te denken over _hoe_ je het vooraf getrainde model kunt finetunen.

Wil je meer inzicht in het besluitvormingsproces? Bekijk [Wel of niet finetunen](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Hoe kunnen we een vooraf getraind model finetunen?

Om een vooraf getraind model te finetunen, heb je het volgende nodig:

- een vooraf getraind model om te finetunen
- een dataset voor de finetuning
- een trainingsomgeving om de finetuning-taak uit te voeren
- een hostingomgeving om het gefinetunede model te implementeren

## Finetuning in Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) is de plek waar je tegenwoordig aangepaste modellen finetunet, implementeert en beheert in Azure (het brengt de functies samen die voorheen beschikbaar waren in Azure OpenAI Studio en Azure AI Studio). Voordat je een taak start, is het handig om te begrijpen welke keuzes Foundry biedt en welke aanbevolen werkwijzen het platform adviseert. Onder de motorkap gebruikt Foundry **LoRA (low-rank adaptation)** om modellen efficiënt te finetunen, waardoor de training sneller en betaalbaarder is dan wanneer elk gewicht opnieuw wordt getraind.

### Stap 1: Kies een trainingstechniek

Foundry ondersteunt drie finetuningtechnieken. **Begin met SFT** — dit is geschikt voor de meeste scenario's.

| Techniek | Wat de techniek doet | Wanneer je de techniek gebruikt |
| --- | --- | --- |
| **Begeleide finetuning (SFT)** | Trainen met paren van invoer- en uitvoervoorbeelden/zodat het model leert de gewenste antwoorden te geven. | De standaardkeuze voor de meeste taken: domeinspecialisatie, taakprestaties, stijl en toon, instructies opvolgen en taal aanpassen. |
| **Directe voorkeursoptimalisatie (DPO)** | Leert van paren van _voorkeurs- en niet-voorkeursantwoorden_ om uitvoer af te stemmen op menselijke voorkeuren. | De kwaliteit, veiligheid en afstemming van antwoorden verbeteren wanneer je vergelijkende feedback hebt. |
| **Versterkingsfinetuning (RFT)** | Gebruikt beloningssignalen van _beoordelaars_ om complex gedrag te optimaliseren met reinforcement learning. | Domeinen met objectieve uitkomsten en complexe redeneringen (wiskunde, scheikunde, natuurkunde) met duidelijk goede en/foute antwoorden. Vereist meer expertise op het gebied van machinelearning. |

### Stap 2: Kies een trainingsniveau

Met Foundry kun je kiezen hoe en waar de training plaatsvindt:

- **Standaard** — traint in de regio van je resource en garandeert dat gegevens in die regio blijven. Gebruik deze optie wanneer gegevens in een specifieke regio moeten blijven.
- **Wereldwijd** — goedkoper en sneller in de wachtrij dankzij capaciteit buiten je regio (gegevens en gewichten worden naar de trainingsregio gekopieerd). Een goede standaardkeuze wanneer gegevensresidentie geen vereiste is.
- **Ontwikkelaar** — de laagste kosten, met gebruik van ongebruikte capaciteit en zonder latentie/SLA-garanties (taken kunnen worden onderbroken en hervat). Ideaal voor experimenten.

### Stap 3: Kies een basismodel

> **Blokkade vanwege levenscyclus (gecontroleerd op 11 december 2026):** De `gpt-4.1-mini` SFT-oefening is niet gecertificeerd na **11 juni 2027**. Azure houdt de beëindiging van training apart (niet eerder dan **14 april 2027** voor bestaande klanten) van de beëindiging van de implementatie van gefinetunede modellen (**14 oktober 2027**). De zelfbedieningsfunctie voor finetuning van OpenAI wordt beëindigd op **15 december 2026**. Houd het leerdoel van SFT aan: een model dat inferentie of reinforcement-finetuning ondersteunt, is niet automatisch een vervanging voor SFT. Controleer de [levenscyclusbeoordeling van de provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) voordat je een taak start.

De [huidige tabel met ondersteuning voor training](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) vermeldt welke modellen SFT, DPO en RFT ondersteunen. Trainingsondersteuning staat los van ondersteuning voor het aanbieden van het resultaat: de beëindigingsdatum van een inferentiemodel is geen garantie voor ondersteuning van training.

De `gpt-oss-20b` is een mogelijke migratieroute voor SFT, maar geen goedgekeurde vervanging. Foundry documenteert Managed Training met Data zone- of Global-training en **alleen Global Standard-serverlessimplementatie**; je hoeft geen GPU's voor training in te richten. Het gecontroleerde beëindigingsschema bevestigt echter niet dat training en het aanbieden van gefinetunede modellen voor dit model worden ondersteund tot **11 juni 2027**. De datum van het `gpt-oss-120b` inferentieaanbod is niet van toepassing op `gpt-oss-20b`.

Voordat het notitieblok wordt gemigreerd, moet een beheerder de levenscyclusduur, een geschikte trainingsresource en regio, toegang tot het gekozen model en een budget voor training en het aanbieden ervan bevestigen. De [SFT-gids voor Python](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) beschrijft de Azure v1-upload- en taaks-API. Voor de migratie is ook een expliciete implementatiestap nodig voordat inferentie kan plaatsvinden; een rechtstreeks OpenAI-ID voor een gefinetuned model is geen Azure-implementatienaam. Laat de bestaande oefening als geblokkeerd gemarkeerd totdat deze controles zijn uitgevoerd, in plaats van SFT stilzwijgend te veranderen in RFT.

> Foundry biedt twee modaliteiten: **serverless** (verbruiksgebaseerde prijzen, geen GPU-quota om te beheren, OpenAI en geselecteerde modellen) en **beheerde rekenkracht** (eigen VM's via Azure Machine Learning voor de grootste keuze aan modellen). De meeste mensen kunnen het beste beginnen met serverless.

### Aanbevolen werkwijzen voor Foundry

- **Eerst een basislijn.** Meet het basismodel met prompt engineering en RAG _voordat_ je gaat finetunen, zodat je de verbetering kunt aantonen.
- **Begin klein en schaal daarna op.** Begin met 50–100 voorbeelden van hoge kwaliteit om de aanpak te valideren en breid dit vervolgens uit tot meer dan 500 voor productie. Kwaliteit gaat boven kwantiteit: verwijder voorbeelden van lage kwaliteit.
- **Formatteer gegevens correct.** Trainings- en validatiebestanden moeten JSONL en UTF-8 zijn **met een BOM**, en kleiner zijn dan 512 MB. Gebruik de berichtindeling voor chat completions. Voeg altijd een validatiebestand toe om overfitting in de gaten te houden.
- **Behoud de systeemprompt uit de training bij inferentie.** Gebruik bij het aanroepen van het model hetzelfde systeembericht als tijdens de training.
- **Evalueer controlepunten — implementeer niet blindelings het laatste.** Foundry bewaart de laatste drie epochs als implementeerbare controlepunten; kies het controlepunt dat het best generaliseert door `train_loss` / `valid_loss` en de nauwkeurigheid van tokens te volgen.
- **Meet de kosten per token naast de kwaliteit** wanneer je het gefinetunede model vergelijkt met de basislijn.
- **Werk iteratief met doorlopende finetuning.** Je kunt een al gefinetuned model verder finetunen met nieuwe gegevens (ondersteund voor OpenAI-modellen).
- **Houd rekening met hostingkosten.** Voor een geïmplementeerd aangepast model worden kosten per uur in rekening gebracht. Een inactieve implementatie wordt na 15 dagen verwijderd — ruim op wat je niet nodig hebt.

Doorloop de volledige handleiding in [Een model aanpassen met finetuning](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)en bekijk de handleidingen voor [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) en [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) wanneer je klaar bent om de andere technieken te proberen.

## Finetuning in de praktijk

De volgende bronnen illustreren de finetuningworkflow met zorgvuldig samengestelde datasets. Controleer voor je een betaalde taak start het model en de hostingservice van elke zelfstudie aan de hand van de bovenstaande levenscyclusbeoordeling. Je hebt een account nodig bij de betreffende provider en toegang tot het relevante model en de datasets.

| Provider     | Zelfstudie                                                                                                                                                                       | Beschrijving                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Chatmodellen finetunen](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Leer hoe je een recent OpenAI-chatmodel finetunet voor een specifiek domein (‘receptassistent’) door trainingsgegevens voor te bereiden, de finetuning-taak uit te voeren en het gefinetunede model voor inferentie te gebruiken.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Een model aanpassen met finetuning](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Leer hoe je een model finetunet dat momenteel wordt ondersteund, zoals `gpt-4.1-mini` **in Azure** met Microsoft Foundry: bereid trainings- en validatiegegevens voor en upload ze, voer de finetuning-taak uit en implementeer en gebruik vervolgens het nieuwe model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [LLM's finetunen met Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | In deze blogpost laten we zien hoe je een _open LLM_ (bijv.: `CodeLlama 7B`) finetunet met de [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) bibliotheek en [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) met open [datasets](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) op Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [LLM's finetunen met AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (of AutoTrain Advanced) is een Python-bibliotheek ontwikkeld door Hugging Face waarmee je allerlei taken kunt finetunen, waaronder LLM's. AutoTrain is een oplossing zonder code en je kunt finetunen in je eigen cloud, op Hugging Face Spaces of lokaal. De bibliotheek ondersteunt een webinterface, een CLI en training via YAML-configuratiebestanden.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [LLM's finetunen met Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth is een opensourceframework dat finetuning van LLM's en reinforcement learning (RL)ondersteunt. Unsloth stroomlijnt lokale training, evaluatie en implementatie met kant-en-klare [notebooks](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Het ondersteunt ook tekst-naar-spraak (TTS), BERT en multimodale modellen. Lees om te beginnen hun stapsgewijze [Handleiding voor het finetunen van LLM's](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Opdracht

Kies een van de tutorials hierboven en doorloop deze. _Mogelijk maken we in deze repository ter referentie een versie van deze tutorials in Jupyter Notebooks. Gebruik de oorspronkelijke bronnen voor de nieuwste versies_.

## Goed gedaan! Blijf leren.

Bekijk na het voltooien van deze les onze collectie [leermateriaal over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Gefeliciteerd!! Je hebt de laatste les van de v2-reeks voor deze cursus afgerond! Blijf leren en bouwen. \*\*Bekijk de pagina met [BRONNEN](RESOURCES.md?WT.mc_id=academic-105485-koreyst) voor een lijst met aanvullende suggesties over dit onderwerp.

Ook onze lessenreeks v1 is bijgewerkt met meer opdrachten en concepten. Neem dus even de tijd om je kennis op te frissen en [deel je vragen en feedback](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) om ons te helpen deze lessen voor de community te verbeteren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->