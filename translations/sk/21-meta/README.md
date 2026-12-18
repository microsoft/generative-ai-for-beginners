# Tvorba s modelmi rodiny Meta 

## Úvod 

V tejto lekcii sa budeme venovať: 

- preskúmaniu dvoch hlavných modelov rodiny Meta – Llama 3.1 a Llama 3.2, ako aj aktuálne dostupných alternatív použitých v ukážkach kódu (Llama 3.3 a Llama 4) 
- porozumeniu prípadom použitia a scenárom pre jednotlivé modely 
- ukážke kódu, ktorá predstaví jedinečné funkcie jednotlivých modelov 


## Rodina modelov Meta 

V tejto lekcii preskúmame 2 modely z rodiny Meta, nazývanej aj „stádo Llama“ – Llama 3.1 a Llama 3.2. Existujúce ukážky kódu používajú hostované ponuky Llama 3.3 a Llama 4, ktorých používanie však zostáva zablokované počas nižšie opísaného šesťmesačného obdobia vzdelávania.

Tieto modely sú dostupné v rôznych variantoch v [katalógu modelov Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Poznámka:** GitHub Models bol vyradený na konci júla 2026. Ďalšie podrobnosti o používaní nájdete v časti [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) na prototypovanie s modelmi AI.

> **Prekážka životného cyklu (overené 11. decembra 2026):** Hostované ponuky `Llama-3.3-70B-Instruct` a `Llama-4-Scout-17B-16E-Instruct` použité nižšie budú vyradené **3. februára 2027**, pred termínom **11. júna 2027** . Výber generácií zostáva nezmenený, pretože nebola overená žiadna kompatibilná náhrada od spoločnosti Meta s požadovanou dobou dostupnosti. Pozrite si [prehľad životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Neznamená to, že sa vyraďujú stiahnuteľné váhy Llama, ani že iný vydavateľ predstavuje rovnocennú náhradu pre túto lekciu o Meta.

Na odblokovanie hostovaného laboratória musí správca vybrať spôsob hostovania od rovnakého vydavateľa so zdokumentovaným životným cyklom: schválené nasadenie na spravovanej výpočtovej infraštruktúre alebo samostatne podporované lokálne prostredie. Pred zmenou kódu overte licenciu Llama, požiadavky na akcelerátor alebo lokálny hardvér, náklady a správanie pri volaní nástrojov a zadávaní obrazových vstupov opísané nižšie. V overenom harmonograme nie je pre tieto hostované ponuky uvedená žiadna náhrada; neprechádzajte na iného vydavateľa ani nepredpokladajte, že stiahnutím váh sa potvrdí funkčnosť hostovaného laboratória.

Žiadna ponuka Meta/Llama sa nenašla v katalógu Foundry Local overenom v rámci tejto
kontroly. Netvrdíme, že existuje náhrada vo Foundry Local ani funkčné lokálne laboratórium na prácu s nástrojmi a/obrazmi.
Pozrite si [maticu lokálnej kompatibility](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varianty modelov (pôvodne zahrnuté v tejto lekcii): 
- Llama 3.1 – 70B Instruct (vyradený) 
- Llama 3.1 – 405B Instruct (vyradený) 
- Llama 3.2 – 11B Vision Instruct (vyradený) 
- Llama 3.2 – 90B Vision Instruct (vyradený) 

Aktuálne dostupné alternatívy použité v ukážkach kódu: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Poznámka: Varianty Llama 3 uvedené vyššie ponechávame ako historický kontext; v Microsoft Foundry Models už nie sú dostupné.*

## Llama 3.1 

Model Llama 3.1 s 405 miliardami parametrov patrí do kategórie LLM s otvoreným zdrojovým kódom. 

Tento model predstavuje vylepšenie predchádzajúcej verzie Llama 3 a ponúka: 

- väčšie kontextové okno – 128k tokenov oproti 8k tokenom 
- vyšší maximálny počet výstupných tokenov – 4096 oproti 2048 
- lepšiu viacjazyčnú podporu vďaka väčšiemu počtu tréningových tokenov 

Vďaka týmto vlastnostiam dokáže Llama 3.1 zvládať zložitejšie prípady použitia pri vytváraní aplikácií GenAI vrátane: 
- natívneho volania funkcií – schopnosti volať externé nástroje a funkcie mimo pracovného postupu LLM
- lepšieho výkonu RAG vďaka väčšiemu kontextovému oknu 
- generovania syntetických dát – schopnosti vytvárať kvalitné dáta pre úlohy, ako je dolaďovanie 

### Natívne volanie funkcií 

Model Llama 3.1 bol doladený tak, aby efektívnejšie volal funkcie alebo nástroje. Má tiež dva vstavané nástroje, ktoré model dokáže na základe používateľského zadania rozpoznať ako potrebné. Ide o tieto nástroje: 

- **Brave Search** – možno ho použiť na získanie aktuálnych informácií, napríklad o počasí, vyhľadávaním na webe 
- **Wolfram Alpha** – možno ho použiť na zložitejšie matematické výpočty, takže nie je potrebné písať vlastné funkcie. 

Môžete tiež vytvoriť vlastné nástroje, ktoré môže LLM volať. 

V nasledujúcej ukážke kódu: 

- definujeme dostupné nástroje (brave_search, wolfram_alpha) v systémovom zadaní. 
- Odošleme používateľské zadanie s otázkou na počasie v určitom meste. 
- LLM odpovie volaním nástroja Brave Search, ktoré bude vyzerať takto `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Poznámka: Táto ukážka iba zavolá nástroj. Ak chcete získať výsledky, musíte si vytvoriť bezplatný účet na stránke rozhrania Brave API a definovať samotnú funkciu.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Napriek tomu, že ide o LLM, jedným z obmedzení modelu Llama 3.1 je nedostatok multimodality. To znamená, že nedokáže používať rôzne typy vstupov, napríklad obrázky, ako zadania a poskytovať na ne odpovede. Táto schopnosť je jednou z hlavných funkcií modelu Llama 3.2. Medzi ďalšie funkcie patria: 

- multimodalita – schopnosť vyhodnocovať zadania obsahujúce text aj obrázky 
- varianty malých až stredných veľkostí (11B a 90B) – umožňujú flexibilné možnosti nasadenia, 
- varianty určené iba na prácu s textom (1B a 3B) – umožňujú nasadenie modelu na okrajových zariadeniach / a mobilných zariadeniach a zabezpečujú nízku latenciu 

Podpora multimodality predstavuje významný krok vo svete modelov s otvoreným zdrojovým kódom. V nižšie uvedenej ukážke kódu sa na analýzu obrázka používa obrázok aj textové zadanie. Keďže model Llama 3.2 90B Vision Instruct bol vyradený, ukážka používa `Llama-4-Scout-17B-16E-Instruct`, aktuálne dostupnú natívne multimodálnu alternatívu. 


### Podpora multimodality (koncept modelu Llama 3.2; ukážka používa `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Učenie sa tu nekončí, pokračujte ďalej

Po dokončení tejto lekcie si pozrite našu kolekciu [vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v prehlbovaní svojich znalostí o generatívnej AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->