# Tvorba s modely rodiny Meta 

## Úvod 

V této lekci se budeme věnovat: 

- Prozkoumáme dva hlavní modely rodiny Meta – Llama 3.1 a Llama 3.2 – a také aktuálně dostupné alternativy použité v ukázkách kódu (Llama 3.3 a Llama 4) 
- Porozumíme případům použití a scénářům pro jednotlivé modely 
- Ukážeme jedinečné funkce jednotlivých modelů na příkladech kódu 


## Rodina modelů Meta 

V této lekci prozkoumáme 2 modely z rodiny Meta, neboli „Llama Herd“ – Llama 3.1 a Llama 3.2. Spustitelné příklady kódu používají Llama 3.3 a Llama 4, které jsou aktuálně dostupnými alternativami v katalogu Microsoft Foundry Models.

Tyto modely jsou dostupné v různých variantách v [katalogu Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Poznámka:** GitHub Models byl na konci července 2026 vyřazen. Další informace o používání [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) k vytváření prototypů s modely AI najdete zde.

> **Poznámka:** Konkrétní verze modelů, pro které byla tato lekce původně napsána (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), byly od té doby z katalogu Microsoft Foundry Models vyřazeny. Níže uvedené příklady kódu používají `Llama-3.3-70B-Instruct` a `Llama-4-Scout-17B-16E-Instruct` jako aktuálně dostupné alternativy v katalogu Microsoft Foundry Models, takže je lze používat i dnes.

Varianty modelů (původně probírané v této lekci): 
- Llama 3.1 - 70B Instruct (vyřazeno) 
- Llama 3.1 - 405B Instruct (vyřazeno) 
- Llama 3.2 - 11B Vision Instruct (vyřazeno) 
- Llama 3.2 - 90B Vision Instruct (vyřazeno) 

Aktuálně dostupné alternativy použité v příkladech kódu: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Poznámka: Varianty Llama 3 uvedené výše jsou zde zachovány z historického kontextu a v Microsoft Foundry Models již nejsou dostupné.*

## Llama 3.1 

S 405 miliardami parametrů spadá Llama 3.1 do kategorie open source LLM. 

Tento model představuje vylepšení předchozí verze Llama 3, protože nabízí: 

- Větší kontextové okno – 128 tisíc tokenů oproti 8 tisícům 
- Vyšší maximální počet výstupních tokenů – 4096 oproti 2048 
- Lepší vícejazyčnou podporu – díky navýšení počtu trénovacích tokenů 

Díky těmto vlastnostem dokáže Llama 3.1 zpracovávat složitější případy použití při tvorbě aplikací GenAI, například: 
- Nativní volání funkcí – možnost volat externí nástroje a funkce mimo pracovní postup LLM
- Lepší výkon RAG – díky většímu kontextovému oknu 
- Generování syntetických dat – možnost vytvářet kvalitní data pro úlohy, jako je dolaďování 

### Nativní volání funkcí 

Model Llama 3.1 byl dolaďován tak, aby efektivněji volal funkce nebo nástroje. Má také dva vestavěné nástroje, které model dokáže na základě uživatelského zadání rozpoznat jako potřebné. Jsou to: 

- **Brave Search** – Lze jej použít k získání aktuálních informací, například o počasí, prostřednictvím vyhledávání na webu 
- **Wolfram Alpha** – Lze jej použít ke složitějším matematickým výpočtům, takže není nutné psát vlastní funkce. 

Můžete také vytvořit vlastní nástroje, které LLM může volat. 

V následujícím příkladu kódu: 

- V systémové výzvě definujeme dostupné nástroje (brave_search, wolfram_alpha). 
- Odešleme uživatelskou výzvu s dotazem na počasí v určitém městě. 
- LLM odpoví voláním nástroje Brave Search, které bude vypadat takto `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Poznámka: Tento příklad pouze volá nástroj. Pokud chcete získat výsledky, musíte si vytvořit bezplatný účet na stránce Brave API a definovat samotnou funkci.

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

Jedním z omezení modelu Llama 3.1, přestože jde o LLM, je absence multimodality. To znamená, že nedokáže používat různé typy vstupů, například obrázky v zadání, ani na ně reagovat. Tato schopnost je jednou z hlavních vlastností modelu Llama 3.2. Mezi jeho další vlastnosti patří: 

- Multimodalita – dokáže zpracovávat zadání obsahující text i obrázky 
- Varianty malé až střední velikosti (11B a 90B) – poskytují flexibilní možnosti nasazení, 
- Varianty pouze pro text (1B a 3B) – umožňují nasazení modelu na okrajových / mobilních zařízeních a zajišťují nízkou latenci 

Podpora multimodality představuje velký krok ve světě modelů s otevřeným zdrojovým kódem. Níže uvedený příklad kódu používá obrázek i textové zadání k analýze obrázku. Protože model Llama 3.2 90B Vision Instruct byl vyřazen, příklad používá `Llama-4-Scout-17B-16E-Instruct`, aktuálně dostupnou nativně multimodální alternativu. 


### Multimodální podpora (koncept Llama 3.2; příklad používá `Llama-4-Scout-17B-16E-Instruct`)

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

## Učení zde nekončí, pokračujte dál

Po dokončení této lekce navštivte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->