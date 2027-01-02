# Mit den Modellen der Meta-Familie entwickeln 

## Einführung 

Diese Lektion behandelt: 

- Die beiden wichtigsten Modelle der Meta-Familie erkunden – Llama 3.1 und Llama 3.2 – sowie die derzeit verfügbaren Alternativen, die in den Codebeispielen verwendet werden (Llama 3.3 und Llama 4) 
- Die Anwendungsfälle und Szenarien für jedes Modell verstehen 
- Ein Codebeispiel, das die einzigartigen Funktionen jedes Modells zeigt 


## Die Modellfamilie von Meta 

In dieser Lektion erkunden wir zwei Modelle aus der Meta-Familie oder der „Llama-Herde“ – Llama 3.1 und Llama 3.2. Die vorhandenen Codebeispiele verwenden die gehosteten Angebote Llama 3.3 und Llama 4, bleiben aber während des unten beschriebenen sechsmonatigen Lernzeitraums gesperrt.

Diese Modelle sind in verschiedenen Varianten erhältlich und finden sich im [Katalog der Microsoft Foundry-Modelle](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Hinweis:** GitHub Models wurde Ende Juli 2026 eingestellt. Weitere Informationen zur Verwendung von [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) für das Prototyping mit KI-Modellen finden Sie hier.

> **Lebenszyklusbedingte Sperre (Stand: 11. Dezember 2026):** Die unten verwendeten gehosteten `Llama-3.3-70B-Instruct` und `Llama-4-Scout-17B-16E-Instruct` Angebote werden am **3. Februar 2027**, und damit vor dem Stichtag **11. Juni 2027** eingestellt. Die Auswahl der Generation bleibt unverändert, da kein kompatibler Ersatz von Meta mit dem erforderlichen Zeithorizont bestätigt wurde. Siehe die [Überprüfung des Anbieterlebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Dadurch werden weder herunterladbare Llama-Gewichte eingestellt, noch bedeutet es, dass ein anderer Herausgeber ein gleichwertiger Ersatz für diese Meta-Lektion ist.

Um das gehostete Labor freizugeben, muss eine verantwortliche Person einen Hostingpfad desselben Herausgebers mit dokumentiertem Lebenszyklus auswählen: entweder eine genehmigte Bereitstellung auf verwalteter Compute-Infrastruktur oder eine separat unterstützte lokale Laufzeitumgebung. Prüfen Sie die Llama-Lizenz, die Anforderungen an Beschleuniger oder lokale Hardware, die Kosten sowie das Verhalten bei Tool-Aufrufen und Bildeingaben, das weiter unten verwendet wird, bevor Sie den Code ändern. Im geprüften Zeitplan ist für diese gehosteten Angebote kein Ersatz aufgeführt. Wechseln Sie nicht zu einem anderen Herausgeber und gehen Sie nicht davon aus, dass der Download von Gewichten belegt, dass das gehostete Labor weiterhin funktioniert.

Kein Meta/Llama-Eintrag wurde im Foundry Local-Katalog gefunden, der für diese
Überprüfung geprüft wurde. Es wird weder ein Foundry Local-Ersatz noch ein funktionsfähiges lokales Tool-/Vision-Labor behauptet.
Siehe die [lokale Kompatibilitätsmatrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modellvarianten (wie ursprünglich in dieser Lektion behandelt): 
- Llama 3.1 – 70B Instruct (eingestellt) 
- Llama 3.1 – 405B Instruct (eingestellt) 
- Llama 3.2 – 11B Vision Instruct (eingestellt) 
- Llama 3.2 – 90B Vision Instruct (eingestellt) 

Derzeit verfügbare Alternativen, die in den Codebeispielen verwendet werden: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Hinweis: Die oben besprochenen Llama-3-Varianten bleiben als historischer Kontext erhalten und sind in Microsoft Foundry Models nicht mehr verfügbar.*

## Llama 3.1 

Mit 405 Milliarden Parametern fällt Llama 3.1 in die Kategorie der Open-Source-LLMs. 

Das Modell ist eine Weiterentwicklung der vorherigen Version Llama 3 und bietet: 

- Größeres Kontextfenster – 128k statt 8k Tokens 
- Höhere maximale Anzahl an Ausgabetokens – 4096 statt 2048 
- Bessere mehrsprachige Unterstützung – dank einer größeren Anzahl von Trainingstokens 

Dadurch kann Llama 3.1 bei der Entwicklung generativer KI-Anwendungen komplexere Anwendungsfälle bewältigen, darunter: 
- Native Funktionsaufrufe – die Möglichkeit, externe Tools und Funktionen außerhalb des LLM-Workflows aufzurufen
- Bessere RAG-Leistung – dank des größeren Kontextfensters 
- Synthetische Datengenerierung – die Möglichkeit, effektive Daten für Aufgaben wie Fine-Tuning zu erstellen 

### Native Funktionsaufrufe 

Llama 3.1 wurde so optimiert, dass es Funktions- oder Tool-Aufrufe effektiver ausführen kann. Außerdem verfügt es über zwei integrierte Tools, deren Verwendung das Modell anhand der Eingabeaufforderung des Benutzers erkennen kann. Diese Tools sind: 

- **Brave Search** – Kann verwendet werden, um durch eine Websuche aktuelle Informationen wie das Wetter abzurufen 
- **Wolfram Alpha** – Kann für komplexere mathematische Berechnungen verwendet werden, sodass keine eigenen Funktionen geschrieben werden müssen. 

Sie können auch eigene benutzerdefinierte Tools erstellen, die das LLM aufrufen kann. 

Im folgenden Codebeispiel: 

- Definieren wir die verfügbaren Tools (brave_search, wolfram_alpha) in der Systemeingabeaufforderung. 
- Senden Sie eine Benutzereingabeaufforderung, in der nach dem Wetter in einer bestimmten Stadt gefragt wird. 
- Das LLM antwortet mit einem Tool-Aufruf an das Brave Search-Tool, der etwa so aussieht `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Hinweis: Dieses Beispiel führt nur den Tool-Aufruf aus. Wenn Sie die Ergebnisse abrufen möchten, müssen Sie auf der Brave-API-Seite ein kostenloses Konto erstellen und die Funktion selbst definieren.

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

Obwohl Llama 3.1 ein LLM ist, besteht eine seiner Einschränkungen darin, dass es nicht multimodal ist. Das heißt, es kann keine verschiedenen Eingabetypen wie Bilder als Eingabeaufforderungen verwenden und darauf antworten. Diese Fähigkeit ist eines der Hauptmerkmale von Llama 3.2. Dazu gehören außerdem: 

- Multimodalität – ermöglicht die Auswertung von Text- und Bildeingaben 
- Varianten in kleinen bis mittleren Größen (11B und 90B) – dies bietet flexible Bereitstellungsoptionen, 
- Varianten ausschließlich mit Text (1B und 3B) – dadurch kann das Modell am Netzwerkrand bereitgestellt werden / und auf Mobilgeräten eingesetzt werden, mit niedriger Latenz 

Die Unterstützung multimodaler Eingaben ist ein großer Schritt für Open-Source-Modelle. Das folgende Codebeispiel verwendet sowohl ein Bild als auch eine Texteingabe, um das Bild analysieren zu lassen. Da Llama 3.2 90B Vision Instruct eingestellt wurde, verwendet das Beispiel `Llama-4-Scout-17B-16E-Instruct`, eine derzeit verfügbare, von Haus aus multimodale Alternative. 


### Multimodale Unterstützung (Llama-3.2-Konzept; im Beispiel wird `Llama-4-Scout-17B-16E-Instruct`)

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

## Das Lernen endet hier nicht – setzen Sie Ihre Lernreise fort

Nach Abschluss dieser Lektion können Sie sich unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ansehen, um Ihre Kenntnisse in generativer KI weiter auszubauen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->