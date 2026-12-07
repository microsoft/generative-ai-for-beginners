# Budowanie z modelami rodziny Meta

## Wprowadzenie

Ta lekcja będzie obejmować:

- Poznanie dwóch głównych modeli z rodziny Meta — Llama 3.1 i Llama 3.2 — oraz obecnie dostępnych alternatyw używanych w przykładach kodu (Llama 3.3 i Llama 4) 
- Zrozumienie zastosowań i scenariuszy dla każdego modelu 
- Przykład kodu pokazujący unikalne funkcje każdego modelu 


## Rodzina modeli Meta

W tej lekcji przyjrzymy się 2 modelom z rodziny Meta, czyli „stada Llama” — Llama 3.1 i Llama 3.2. Przykłady kodu do uruchomienia korzystają z Llama 3.3 i Llama 4, które są obecnie dostępnymi alternatywami w katalogu modeli Microsoft Foundry.

Modele te występują w różnych wariantach i są dostępne w [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Uwaga:** Usługa GitHub Models została wycofana pod koniec lipca 2026 r. Więcej informacji na temat korzystania z [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) do prototypowania z użyciem modeli AI.

> **Uwaga:** Konkretne wersje modeli, w odniesieniu do których pierwotnie napisano tę lekcję (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), zostały już wycofane z katalogu Microsoft Foundry Models. Poniższe przykłady kodu korzystają z `Llama-3.3-70B-Instruct` i `Llama-4-Scout-17B-16E-Instruct` jako obecnie dostępnych alternatyw w katalogu Microsoft Foundry Models, więc nadal działają.

Warianty modeli (omówione pierwotnie w tej lekcji): 
- Llama 3.1 - 70B Instruct (wycofany) 
- Llama 3.1 - 405B Instruct (wycofany) 
- Llama 3.2 - 11B Vision Instruct (wycofany) 
- Llama 3.2 - 90B Vision Instruct (wycofany) 

Obecnie dostępne alternatywy używane w przykładach kodu: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Uwaga: Omówione powyżej warianty Llama 3 są zachowane ze względu na kontekst historyczny i nie są już dostępne w usłudze Microsoft Foundry Models.*

## Llama 3.1

Posiadając 405 miliardów parametrów, Llama 3.1 mieści się w kategorii open source LLM.

Model jest ulepszeniem wcześniejszego wydania Llama 3, oferując:

- Większe okno kontekstu - 128k tokenów w porównaniu do 8k tokenów
- Większą maksymalną liczbę tokenów wyjściowych - 4096 w porównaniu do 2048
- Lepsze wsparcie wielojęzyczne - dzięki zwiększonej liczbie tokenów treningowych

To pozwala Llama 3.1 obsługiwać bardziej złożone przypadki użycia przy budowie aplikacji GenAI, w tym:
- Natywne wywoływanie funkcji - możliwość wywoływania zewnętrznych narzędzi i funkcji poza przepływem pracy LLM
- Lepsza wydajność RAG - dzięki większemu oknu kontekstu
- Generowanie danych syntetycznych - możliwość tworzenia skutecznych danych do zadań takich jak fine-tuning

### Natywne wywoływanie funkcji

Llama 3.1 została udoskonalona, by skuteczniej wykonywać wywołania funkcji lub narzędzi. Ma również dwa wbudowane narzędzia, które model może zidentyfikować jako potrzebne do użycia na podstawie polecenia użytkownika. Te narzędzia to:

- **Brave Search** - może być używany do uzyskania aktualnych informacji, takich jak pogoda, wykonując wyszukiwanie w sieci
- **Wolfram Alpha** - może być używany do bardziej złożonych obliczeń matematycznych, więc nie jest konieczne pisanie własnych funkcji

Możesz również tworzyć własne niestandardowe narzędzia, które LLM może wywoływać.

W poniższym przykładzie kodu:

- Definiujemy dostępne narzędzia (brave_search, wolfram_alpha) w poleceniu systemowym.
- Wysyłamy polecenie użytkownika z pytaniem o pogodę w określonym mieście.
- LLM odpowie wywołaniem narzędzia Brave Search, które będzie wyglądać tak: `<|python_tag|>brave_search.call(query="Stockholm weather")`

*Uwaga: ten przykład tylko wykonuje wywołanie narzędzia, jeśli chcesz uzyskać wyniki, musisz założyć darmowe konto na stronie Brave API i zdefiniować samą funkcję.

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

Mimo że jest to LLM, jednym z ograniczeń Llama 3.1 jest brak multimodalności. To znaczy, brak możliwości użycia różnych typów wejściowych, takich jak obrazy jako polecenia, oraz udzielania odpowiedzi. Ta zdolność jest jedną z głównych cech Llama 3.2. Funkcje te obejmują również:

- Multimodalność - możliwość oceny zarówno tekstowych, jak i obrazkowych poleceń
- Warianty małe do średnich (11B i 90B) - co zapewnia elastyczne opcje wdrożenia,
- Warianty tylko tekstowe (1B i 3B) - pozwalają na wdrożenie modelu na urządzeniach edge / mobilnych i zapewniają niską latencję

Obsługa multimodalna stanowi duży krok naprzód w świecie modeli open source. Poniższy przykład kodu wykorzystuje zarówno obraz, jak i prompt tekstowy, aby uzyskać analizę obrazu. Ponieważ model Llama 3.2 90B Vision Instruct został wycofany, w przykładzie użyto `Llama-4-Scout-17B-16E-Instruct`, obecnie dostępnej, natywnie multimodalnej alternatywy. 


### Obsługa multimodalna (koncepcja Llama 3.2; przykład używa `Llama-4-Scout-17B-16E-Instruct`)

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

## Nauka tu się nie kończy, kontynuuj podróż

Po ukończeniu tej lekcji sprawdź naszą [kolekcję nauki Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej rozwijać swoją wiedzę o Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->