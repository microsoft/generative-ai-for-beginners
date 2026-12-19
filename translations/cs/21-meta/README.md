# Tvorba s modely rodiny Meta 

## Úvod 

V této lekci se zaměříme na: 

- Prozkoumání dvou hlavních modelů rodiny Meta – Llama 3.1 a Llama 3.2 – a také aktuálně dostupných alternativ použitých v ukázkách kódu (Llama 3.3 a Llama 4) 
- Porozumění případům použití a scénářům pro jednotlivé modely 
- Ukázku kódu, která představuje jedinečné vlastnosti jednotlivých modelů 


## Rodina modelů Meta 

V této lekci prozkoumáme 2 modely z rodiny Meta neboli „stáda Llama“ – Llama 3.1 a Llama 3.2. Stávající ukázky kódu používají hostované nabídky Llama 3.3 a Llama 4, ale po dobu šestiměsíčního vzdělávacího období popsaného níže zůstávají zablokované.

Tyto modely jsou dostupné v různých variantách a najdete je v katalogu [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Poznámka:** GitHub Models byl vyřazen na konci července 2026. Další informace o používání najdete zde: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pro prototypování s modely AI.

> **Překážka životního cyklu (ověřeno 11. prosince 2026):** Hostované nabídky `Llama-3.3-70B-Instruct` a `Llama-4-Scout-17B-16E-Instruct` použité níže budou vyřazeny **3. února 2027**, před uzávěrkou **11. června 2027** jejich možnosti generování zůstávají beze změny, protože nebyla ověřena žádná kompatibilní náhrada Meta s požadovanou dobou dostupnosti. Viz [přehled životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Tím se nevyřazují stažitelné váhy Llama ani to neznamená, že jiný vydavatel představuje rovnocennou náhradu pro tuto lekci o Meta.

K odblokování hostované laboratorní úlohy musí správce zvolit způsob hostování od stejného vydavatele s doloženým životním cyklem: schválené nasazení na spravovaných výpočetních prostředcích nebo samostatně podporované místní prostředí. Před změnou kódu ověřte licenci Llama, požadavky na akcelerátor nebo místní hardware, náklady a chování při volání nástrojů a zadávání obrázků popsané níže. V ověřeném plánu není pro tyto hostované nabídky uvedena žádná náhrada; nepřecházejte k jinému vydavateli ani nepředpokládejte, že stažení vah dokazuje funkčnost hostované laboratorní úlohy.

Žádná položka Meta/Llama nebyla vrácena katalogem Foundry Local ověřeným pro tuto
kontrolu. Žádná náhrada Foundry Local ani funkční místní laboratorní úloha s nástroji/a vizí se neuvádí.
Viz [matice místní kompatibility](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varianty modelů (původně popsané v této lekci): 
- Llama 3.1 - 70B Instruct (vyřazeno) 
- Llama 3.1 - 405B Instruct (vyřazeno) 
- Llama 3.2 - 11B Vision Instruct (vyřazeno) 
- Llama 3.2 - 90B Vision Instruct (vyřazeno) 

Aktuálně dostupné alternativy použité v ukázkách kódu: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Poznámka: Varianty Llama 3 probírané výše jsou zde uvedeny pro historický kontext a v Microsoft Foundry Models již nejsou dostupné.*

## Llama 3.1 

S 405 miliardami parametrů se Llama 3.1 řadí mezi LLM s otevřeným zdrojovým kódem. 

Tento model představuje vylepšení oproti dřívější verzi Llama 3 a nabízí: 

- Větší kontextové okno – 128 tisíc tokenů oproti 8 tisícům tokenů 
- Vyšší maximální počet výstupních tokenů – 4096 oproti 2048 
- Lepší vícejazyčnou podporu díky navýšení počtu trénovacích tokenů 

Díky tomu Llama 3.1 zvládá složitější případy použití při vytváření aplikací GenAI, včetně: 
- Nativního volání funkcí – schopnosti volat externí nástroje a funkce mimo pracovní postup LLM
- Lepšího výkonu RAG díky většímu kontextovému oknu 
- Generování syntetických dat – schopnosti vytvářet účinná data pro úlohy, jako je dolaďování 

### Nativní volání funkcí 

Model Llama 3.1 byl doladěn tak, aby efektivněji volal funkce nebo nástroje. Obsahuje také dva vestavěné nástroje, u kterých model na základě výzvy uživatele dokáže rozpoznat, že je má použít. Jsou to: 

- **Brave Search** – Lze jej použít k získání aktuálních informací, například o počasí, prostřednictvím vyhledávání na webu 
- **Wolfram Alpha** – Lze jej použít ke složitějším matematickým výpočtům, takže není nutné psát vlastní funkce. 

Můžete také vytvořit vlastní nástroje, které může LLM volat. 

V následujícím příkladu kódu: 

- Definujeme dostupné nástroje (brave_search, wolfram_alpha) v systémové výzvě. 
- Odešleme uživatelskou výzvu s dotazem na počasí v určitém městě. 
- LLM odpoví voláním nástroje Brave Search, které bude vypadat takto `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Poznámka: Tento příklad pouze zavolá nástroj. Pokud chcete získat výsledky, musíte si vytvořit bezplatný účet na stránce rozhraní API Brave a definovat samotnou funkci.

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

Přestože je Llama 3.1 LLM, jedním z jejích omezení je absence multimodality. To znamená, že nedokáže používat různé typy vstupů, například obrázky ve výzvách, a poskytovat na ně odpovědi. Tato schopnost je jednou z hlavních vlastností Llama 3.2. Mezi její další vlastnosti patří: 

- Multimodalita – schopnost vyhodnocovat textové i obrazové výzvy 
- Varianty malých až středních velikostí (11B a 90B) – poskytuje flexibilní možnosti nasazení, 
- Varianty pouze s textem (1B a 3B) – model tak lze nasadit na okrajových zařízeních / a mobilních zařízeních a dosáhnout nízké latence 

Podpora multimodality představuje ve světě modelů s otevřeným zdrojovým kódem významný krok vpřed. Níže uvedený příklad kódu přijímá obrázek i textovou výzvu a analyzuje obrázek. Protože model Llama 3.2 90B Vision Instruct byl vyřazen, příklad používá `Llama-4-Scout-17B-16E-Instruct`, aktuálně dostupnou nativně multimodální alternativu. 


### Podpora multimodality (koncept Llama 3.2; příklad používá `Llama-4-Scout-17B-16E-Instruct`)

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

## Učení zde nekončí, pokračujte dál na své cestě

Po dokončení této lekce si prohlédněte naši kolekci [výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->