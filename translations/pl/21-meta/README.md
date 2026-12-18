# Tworzenie z wykorzystaniem modeli z rodziny Meta 

## Wprowadzenie 

Ta lekcja obejmuje: 

- Omówienie dwóch głównych modeli z rodziny Meta — Llama 3.1 i Llama 3.2 — oraz dostępnych obecnie alternatyw używanych w przykładach kodu (Llama 3.3 i Llama 4) 
- Zrozumienie zastosowań i scenariuszy użycia poszczególnych modeli 
- Przykład kodu pokazujący unikatowe funkcje każdego modelu 


## Modele z rodziny Meta 

W tej lekcji omówimy 2 modele z rodziny Meta, czyli „stada Llama” — Llama 3.1 i Llama 3.2. Istniejące przykłady kodu korzystają z hostowanych ofert Llama 3.3 i Llama 4, ale pozostają zablokowane na okres sześciu miesięcy nauki opisany poniżej.

Modele te występują w różnych wariantach i są dostępne w katalogu [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Uwaga:** Usługa GitHub Models została wycofana z końcem lipca 2026 r. Więcej informacji na temat korzystania z [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) do tworzenia prototypów z wykorzystaniem modeli AI.

> **Blokada związana z cyklem życia (stan na 11 grudnia 2026 r.):** Hostowane oferty `Llama-3.3-70B-Instruct` i `Llama-4-Scout-17B-16E-Instruct` używane poniżej zostaną wycofane **3 lutego 2027 r.**, przed **11 czerwca 2027 r.** terminem granicznym. Dostępne opcje generowania pozostają bez zmian, ponieważ nie potwierdzono dostępności zgodnego zamiennika Meta z wymaganym okresem działania. Zobacz [przegląd cyklu życia dostawców](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Nie oznacza to wycofania modeli Llama dostępnych do pobrania ani tego, że inny wydawca stanowi równoważny zamiennik na potrzeby tej lekcji o Meta.

Aby odblokować hostowane środowisko laboratoryjne, opiekun musi wybrać ścieżkę hostowania u tego samego wydawcy, której cykl życia jest udokumentowany: zatwierdzone wdrożenie na zarządzanych zasobach obliczeniowych albo osobno wspierane lokalne środowisko uruchomieniowe. Przed zmianą kodu należy potwierdzić licencję Llama, wymagania dotyczące akceleratora lub lokalnego sprzętu, koszty oraz używane poniżej funkcje wywoływania narzędzi i przyjmowania obrazów. W sprawdzonym harmonogramie nie wymieniono zamiennika tych hostowanych ofert; nie przechodź na ofertę innego wydawcy ani nie zakładaj, że pobranie wag dowodzi, iż hostowane środowisko laboratoryjne nadal działa.

Żaden wpis dotyczący Meta/Llama nie pojawił się w sprawdzonym katalogu Foundry Local podczas tego
przeglądu. Nie potwierdzono zamiennika w Foundry Local ani działającego lokalnego środowiska laboratoryjnego do obsługi narzędzi i/wizji komputerowej.
Zobacz [macierz zgodności lokalnej](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Warianty modeli (omówione pierwotnie w tej lekcji): 
- Llama 3.1 — 70B Instruct (wycofany) 
- Llama 3.1 — 405B Instruct (wycofany) 
- Llama 3.2 — 11B Vision Instruct (wycofany) 
- Llama 3.2 — 90B Vision Instruct (wycofany) 

Obecnie dostępne alternatywy używane w przykładach kodu: 
- Llama 3.3 — 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout — 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Uwaga: omówione powyżej warianty Llama 3 pozostawiono ze względu na kontekst historyczny; nie są już dostępne w Microsoft Foundry Models.*

## Llama 3.1 

Przy 405 miliardach parametrów Llama 3.1 zalicza się do kategorii otwartoźródłowych dużych modeli językowych (LLM). 

Model stanowi ulepszenie wcześniejszej wersji Llama 3, oferując: 

- Większe okno kontekstu — 128 tys. tokenów zamiast 8 tys. 
- Większą maksymalną liczbę tokenów wyjściowych — 4096 zamiast 2048 
- Lepszą obsługę wielu języków — dzięki zwiększeniu liczby tokenów użytych do trenowania 

Dzięki temu Llama 3.1 może obsługiwać bardziej złożone przypadki użycia podczas tworzenia aplikacji GenAI, w tym: 
- Natywne wywoływanie funkcji — możliwość wywoływania narzędzi i funkcji zewnętrznych, spoza przepływu pracy LLM
- Lepsza wydajność RAG — dzięki większemu oknu kontekstu 
- Generowanie danych syntetycznych — możliwość tworzenia skutecznych danych do zadań takich jak dostrajanie 

### Natywne wywoływanie funkcji 

Model Llama 3.1 został dostrojony tak, aby skuteczniej wywoływać funkcje lub narzędzia. Ma też dwa wbudowane narzędzia, których potrzebę użycia model może rozpoznać na podstawie promptu użytkownika. Są to: 

- **Brave Search** — umożliwia wyszukiwanie w sieci aktualnych informacji, takich jak prognoza pogody 
- **Wolfram Alpha** — można go używać do bardziej złożonych obliczeń matematycznych, dzięki czemu nie trzeba pisać własnych funkcji. 

Możesz również tworzyć własne narzędzia, które LLM będzie mógł wywoływać. 

W poniższym przykładzie kodu: 

- Definiujemy dostępne narzędzia (brave_search, wolfram_alpha) w prompcie systemowym. 
- Wysyłamy prompt użytkownika z pytaniem o pogodę w określonym mieście. 
- LLM odpowie wywołaniem narzędzia Brave Search, które będzie wyglądać tak `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Uwaga: ten przykład jedynie wywołuje narzędzie. Aby uzyskać wyniki, musisz utworzyć bezpłatne konto na stronie Brave API i samodzielnie zdefiniować funkcję.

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

Mimo że Llama 3.1 jest LLM, jej ograniczeniem jest brak multimodalności, czyli możliwości korzystania z różnych rodzajów danych wejściowych, takich jak obrazy w promptach, i udzielania odpowiedzi na ich podstawie. Ta możliwość to jedna z głównych funkcji Llama 3.2. Do pozostałych należą: 

- Multimodalność — możliwość analizowania promptów tekstowych i obrazowych 
- Warianty o małym i średnim rozmiarze (11B i 90B) — zapewniają elastyczne opcje wdrażania, 
- Warianty obsługujące wyłącznie tekst (1B i 3B) — umożliwiają wdrażanie modelu na urządzeniach brzegowych / i urządzeniach mobilnych oraz zapewniają niskie opóźnienia 

Obsługa multimodalności to duży krok w rozwoju modeli open source. Poniższy przykład kodu wykorzystuje zarówno obraz, jak i prompt tekstowy, aby uzyskać analizę obrazu. Ponieważ Llama 3.2 90B Vision Instruct została wycofana, przykład korzysta z modelu `Llama-4-Scout-17B-16E-Instruct`, obecnie dostępnej natywnej alternatywy multimodalnej. 


### Obsługa multimodalności (koncepcja Llama 3.2; w przykładzie użyto `Llama-4-Scout-17B-16E-Instruct`)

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

## Nauka na tym się nie kończy — kontynuuj swoją przygodę

Po ukończeniu tej lekcji sprawdź naszą kolekcję [materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i dalej rozwijaj swoją wiedzę na temat generatywnej AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->