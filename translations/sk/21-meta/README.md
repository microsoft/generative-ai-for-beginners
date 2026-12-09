# Práca s modelmi rodiny Meta 

## Úvod 

Táto lekcia pokryje: 

- Preskúmanie dvoch hlavných modelov rodiny Meta - Llama 3.1 a Llama 3.2, plus aktuálne dostupných alternatív použitých v kódových príkladoch (Llama 3.3 a Llama 4) 
- Pochopenie využitia a scenárov pre každý model 
- Kódový príklad ukazujúci jedinečné vlastnosti každého modelu 


## Rodina modelov Meta 

V tejto lekcii preskúmame 2 modely z rodiny Meta alebo „Llama Herd“ - Llama 3.1 a Llama 3.2. Spustiteľné kódové príklady používajú Llama 3.3 a Llama 4, ktoré sú momentálne dostupné alternatívy v katalógu modelov Microsoft Foundry.

Tieto modely prichádzajú v rôznych variantoch a sú dostupné v [katalógu modelov Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Poznámka:** GitHub Models bol ukončený na konci júla 2026. Tu sú ďalšie podrobnosti o používaní [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) na prototypovanie s AI modelmi.

> **Poznámka:** Konkrétne verzie modelov, na ktoré bola táto lekcia pôvodne napísaná (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), už boli vyradené z katalógu modelov Microsoft Foundry. Kódové príklady nižšie používajú `Llama-3.3-70B-Instruct` a `Llama-4-Scout-17B-16E-Instruct` ako aktuálne dostupné alternatívy v katalógu modelov Microsoft Foundry, takže stále fungujú dnes.

Varianty modelov (pôvodne pokryté v tejto lekcii): 
- Llama 3.1 - 70B Instruct (vyradený) 
- Llama 3.1 - 405B Instruct (vyradený) 
- Llama 3.2 - 11B Vision Instruct (vyradený) 
- Llama 3.2 - 90B Vision Instruct (vyradený) 

Aktuálne dostupné alternatívy použité v kódových príkladoch: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Poznámka: Varianty Llama 3 uvedené vyššie sú zachované z historického hľadiska a už nie sú dostupné v Microsoft Foundry Models.*

## Llama 3.1 

S 405 miliardami parametrov patrí Llama 3.1 do kategórie open source LLM. 

Model je vylepšením oproti predchádzajúcej verzii Llama 3, ponúkajúc: 

- Väčšie kontextové okno - 128k tokenov oproti 8k tokenom 
- Väčší maximálny počet výstupných tokenov - 4096 oproti 2048 
- Lepšiu podporu viacerých jazykov - vďaka zvýšeniu počtu trénovacích tokenov 

Toto umožňuje Llama 3.1 zvládnuť zložitejšie prípady použitia pri budovaní GenAI aplikácií vrátane: 
- Nativne volanie funkcií - schopnosť volať externé nástroje a funkcie mimo LLM workflow
- Lepší výkon RAG - vďaka väčšiemu kontextovému oknu 
- Generovanie syntetických dát - schopnosť vytvárať efektívne dáta pre úlohy ako jemné doladenie 

### Nativne volanie funkcií 

Llama 3.1 bol doladený tak, aby efektívnejšie vykonával volania funkcií alebo nástrojov. Tiež má dva vstavané nástroje, ktoré model dokáže identifikovať ako potrebné na základe promptu od používateľa. Tieto nástroje sú: 

- **Brave Search** - Môže byť použitý na získanie aktuálnych informácií, ako je počasie, vykonaním webového vyhľadávania 
- **Wolfram Alpha** - Môže byť použitý na zložitejšie matematické výpočty, takže nie je potrebné písať vlastné funkcie. 

Môžete si tiež vytvoriť vlastné vlastné nástroje, ktoré môže LLM volať. 

V príklade kódu nižšie: 

- Definujeme dostupné nástroje (brave_search, wolfram_alpha) v systémovom promptu. 
- Posielame používateľský prompt, ktorý sa pýta na počasie v určitom meste. 
- LLM odpovie volaním nástroja Brave Search, ktoré bude vyzerať takto `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Poznámka: Tento príklad iba vykonáva volanie nástroja, ak chcete získať výsledky, budete si musieť vytvoriť bezplatný účet na Brave API stránke a definovať samotnú funkciu.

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

Napriek tomu, že je to LLM, jedným z obmedzení Llama 3.1 je jeho ne-multimodalita. To znamená, že nemôže používať rôzne typy vstupu, ako sú obrázky ako prompt a poskytovať odpovede. Táto schopnosť je jednou z hlavných vlastností Llama 3.2. Tieto vlastnosti tiež zahŕňajú: 

- Multimodalita - schopnosť vyhodnocovať textové aj obrazové prompty 
- Variácie malej až strednej veľkosti (11B a 90B) - poskytujú flexibilné možnosti nasadenia, 
- Variácie len s textom (1B a 3B) - umožňujú nasadenie na edge / mobilných zariadeniach a poskytujú nízku latenciu 

Podpora multimodality predstavuje veľký krok vo svete open source modelov. Kódový príklad nižšie používa aj obrazový, aj textový prompt na analýzu obrázka. Pretože Llama 3.2 90B Vision Instruct bol vyradený, príklad používa `Llama-4-Scout-17B-16E-Instruct`, aktuálne dostupnú nativne multimodálnu alternatívu. 


### Podpora multimodality (koncept Llama 3.2; príklad používa `Llama-4-Scout-17B-16E-Instruct`)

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

## Učenie tu nekončí, pokračujte vo vývoji

Po dokončení tejto lekcie si pozrite našu [kolekciu Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste pokračovali v zvyšovaní svojich znalostí o generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->