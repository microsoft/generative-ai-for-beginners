[![Open-sourcemodellen](../../../translated_images/nl/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Inleiding

De wereld van open-source-LLM's is boeiend en voortdurend in ontwikkeling. Deze les biedt een diepgaande blik op open-sourcemodellen. Als je wilt weten hoe propriëtaire modellen zich verhouden tot open-sourcemodellen, ga dan naar de les [‘Verschillende LLM's verkennen en vergelijken’](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Deze les behandelt ook fine-tuning, maar een uitgebreidere uitleg vind je in de les [‘LLM's fine-tunen’](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Leerdoelen

- Inzicht krijgen in open-sourcemodellen
- De voordelen begrijpen van werken met open-sourcemodellen
- De open modellen verkennen die beschikbaar zijn op Hugging Face en in de modelcatalogus van Microsoft Foundry

## Wat zijn open-sourcemodellen?

Open-sourcesoftware heeft een cruciale rol gespeeld in de groei van technologie op verschillende gebieden. Het Open Source Initiative (OSI) heeft [10 criteria voor software](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) vastgesteld om software als open source te classificeren. De broncode moet openbaar worden gedeeld onder een door de OSI goedgekeurde licentie.

Hoewel de ontwikkeling van LLM's overeenkomsten vertoont met softwareontwikkeling, verloopt het proces niet precies hetzelfde. Dit heeft binnen de gemeenschap tot veel discussie geleid over de definitie van open source in de context van LLM's. Om aan de traditionele definitie van open source te voldoen, moet de volgende informatie openbaar beschikbaar zijn:

- De datasets die zijn gebruikt om het model te trainen.
- De volledige modelgewichten die bij de training zijn gebruikt.
- De evaluatiecode.
- De fine-tuningcode.
- De volledige modelgewichten en trainingsstatistieken.

Er zijn momenteel maar een paar modellen die aan deze criteria voldoen. Het [OLMo-model, ontwikkeld door Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) is een model dat in deze categorie past.

In deze les noemen we de modellen voortaan ‘open modellen’, omdat ze op het moment van schrijven mogelijk niet aan de bovenstaande criteria voldoen.

## Voordelen van open modellen

**Zeer aanpasbaar** - Omdat open modellen worden uitgebracht met gedetailleerde trainingsinformatie, kunnen onderzoekers en ontwikkelaars de interne werking van het model aanpassen. Zo kunnen zeer gespecialiseerde modellen worden gemaakt die zijn gefinetuned voor een specifieke taak of een bepaald onderzoeksgebied. Voorbeelden hiervan zijn codegeneratie, wiskundige bewerkingen en biologie.

**Kosten** - De kosten per token voor het gebruik en de implementatie van deze modellen zijn lager dan die van propriëtaire modellen. Bij het bouwen van generatieve AI-toepassingen is het verstandig om bij het gebruik van deze modellen voor jouw toepassing de prestaties af te wegen tegen de prijs.

![Modelkosten](../../../translated_images/nl/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Bron: Artificial Analysis

**Flexibiliteit** - Werken met open modellen biedt flexibiliteit om verschillende modellen te gebruiken of te combineren. Een voorbeeld hiervan zijn de [HuggingChat-assistenten ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) waarbij een gebruiker in de gebruikersinterface rechtstreeks het gebruikte model kan selecteren:

![Model kiezen](../../../translated_images/nl/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Verschillende open modellen verkennen

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), ontwikkeld door Meta, is een open model dat is geoptimaliseerd voor chattoepassingen. Dit komt door de fine-tuningmethode, waarbij veel dialooggegevens en menselijke feedback zijn gebruikt. Met deze methode levert het model meer resultaten die aansluiten bij de verwachtingen van mensen, wat zorgt voor een betere gebruikerservaring.

Enkele voorbeelden van gefinetunede versies van Llama zijn [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), dat is gespecialiseerd in het Japans, en [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), een verbeterde versie van het basismodel.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) is een open model dat sterk gericht is op hoge prestaties en efficiëntie. Het gebruikt de Mixture-of-Experts-aanpak, waarbij een groep gespecialiseerde expertmodellen wordt gecombineerd in één systeem. Afhankelijk van de invoer worden bepaalde modellen geselecteerd. Dit maakt de berekeningen efficiënter, omdat modellen alleen de invoer verwerken waarvoor ze zijn gespecialiseerd.

Enkele voorbeelden van gefinetunede versies van Mistral zijn [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), dat is gericht op het medische domein, en [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), dat wiskundige berekeningen uitvoert.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) is een LLM ontwikkeld door het Technology Innovation Institute (**TII**). Falcon-40B is getraind met 40 miljard parameters en presteert aantoonbaar beter dan GPT-3 met een kleiner rekenbudget. Dit komt door het gebruik van het FlashAttention-algoritme en multiquery-attentie, waarmee de geheugenvereisten tijdens inferentie worden verlaagd. Dankzij deze kortere inferentietijd is Falcon-40B geschikt voor chattoepassingen.

Enkele voorbeelden van gefinetunede versies van Falcon zijn [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), een assistent gebouwd op open modellen, en [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), dat beter presteert dan het basismodel.

## Hoe kies je een model?

Er is niet één juist antwoord op de vraag welk open model je moet kiezen. Een goed beginpunt is de filterfunctie voor taken in de modelcatalogus van Microsoft Foundry. Zo krijg je inzicht in de soorten taken waarvoor het model is getraind. Hugging Face houdt ook een LLM-leaderboard bij waarop de best presterende modellen worden weergegeven op basis van bepaalde statistieken.

Als je LLM's van verschillende typen met elkaar wilt vergelijken, is [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) ook een uitstekende bron:

![Modelkwaliteit](../../../translated_images/nl/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Bron: Artificial Analysis

Als je aan een specifieke toepassing werkt, kan het nuttig zijn te zoeken naar gefinetunede versies die op hetzelfde gebied zijn gericht. Ook is het een goede gewoonte om met meerdere open modellen te experimenteren en te kijken hoe ze presteren volgens jouw verwachtingen en die van je gebruikers

## Volgende stappen

Het mooie van open modellen is dat je er vrij snel mee aan de slag kunt. Bekijk de [modelcatalogus van Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), met een speciale Hugging Face-verzameling van de modellen die we hier hebben besproken.

## Leren houdt hier niet op: vervolg je leertraject

Bekijk na het voltooien van deze les onze [verzameling leermateriaal over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->