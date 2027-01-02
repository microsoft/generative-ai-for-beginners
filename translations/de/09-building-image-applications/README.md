# Erstellung von Bildgenerierungsanwendungen

[![Erstellung von Bildgenerierungsanwendungen](../../../translated_images/de/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs können mehr als nur Text generieren. Sie können auch Bilder aus Textbeschreibungen erzeugen. Bilder als Modalität sind in der Medizintechnik, Architektur, im Tourismus, in der Spieleentwicklung, im Marketing und mehr nützlich. In dieser Lektion betrachten wir die heutigen **GPT Image**-Modelle und bauen eine Bildgenerierungs-App.

## Einführung

Die Bildgenerierung ermöglicht es Ihnen, einen natürlichsprachlichen Prompt in ein Bild umzuwandeln. In dieser Lektion arbeiten wir mit der **`gpt-image`** Modellfamilie von OpenAI – der aktuellen Generation von Bildmodellen, die auf **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** und der OpenAI-Plattform verfügbar sind. Diese Modelle ersetzen die älteren DALL·E-Modelle (DALL·E 2/3 sind veraltet).

Im gesamten Verlauf der Lektion verwenden wir ein fiktives Startup namens **Edu4All**, das Lernwerkzeuge entwickelt. Das Team möchte Illustrationen für Aufgaben und Lernmaterialien generieren.

## Lernziele

Am Ende dieser Lektion sind Sie in der Lage:

- zu erklären, was Bildgenerierung ist und wo sie nützlich ist.
- die `gpt-image` Modellfamilie zu verstehen und wie sie sich von den veralteten DALL·E-Modellen unterscheidet.
- eine Bildgenerierungs-App in Python (und TypeScript / .NET) zu erstellen.
- Bilder zu bearbeiten und Sicherheitsleitplanken mit Metaprompts anzuwenden.

## Was ist Bildgenerierung?

Bildgenerierungsmodelle erschaffen Bilder aus einem Textprompt. Moderne Modelle wie `gpt-image` basieren auf Transformer- und Diffusionstechniken: Das Modell lernt während des Trainings die Beziehung zwischen Text und Bildern, dann "entstört" es iterativ zufälliges Rauschen zu einem Bild, das der Beschreibung entspricht.

Zwei bekannte Modellfamilien für Bilder sind:

- **`gpt-image` (OpenAI)** - die aktuelle Generation, die in dieser Lektion verwendet wird. Sie unterstützt die Texter-zu-Bild-Generierung und Bildbearbeitung (Inpainting mit Maske).
- **Midjourney** - ein beliebtes Drittanbietermodell mit eigenem Dienst und Discord-basiertem Workflow.

> Ältere OpenAI Bildmodelle - **DALL·E 2** und **DALL·E 3** - sind veraltet. DALL·E 3 ist für neue Bereitstellungen nicht mehr verfügbar, und Funktionen wie `create_variation` gab es nur in DALL·E 2. Verwenden Sie für neue Anwendungen die `gpt-image`-Modelle.

### Welches `gpt-image` Modell sollte ich verwenden?

**Lebenszyklusüberprüfung, 11. Dezember 2026:** Die Python- und TypeScript-Beispiele verwenden jetzt **`gpt-image-2.5-flare`**, mit den unten beschriebenen Formaten für Generierungs- und Bearbeitungsanfragen. Flare ist die schnelle Bildoption für den Alltag; wir verwenden mittlere Qualität statt der teureren maximalen Einstellung. Diese Migration beseitigt die direkte OpenAI- `gpt-image-2` Abschaltung, aber sie garantiert **nicht, dass bis zum 11. Juni 2027 keine Abkündigung erfolgt**. Azure und die direkte OpenAI-API haben unterschiedliche Zeitpläne.

| Modell | Hinweise |
| --- | --- |
| **`gpt-image-2.5-flare`** | Neue Beispielauswahl. Der allgemeine Zeitplan von Azure führt Version `2026-09-09`, GA, als Ausmusterungsdatum den 9. September 2027 auf; in der Images API-Referenz ist dagegen der Snapshot `2026-09-08`aufgeführt. Prüfen Sie die genaue Bereitstellungsversion und SKU, statt diese Daten als austauschbar zu behandeln. Bei Direct OpenAI wird der Snapshot `gpt-image-2.5-flare-2026-09-08`verwendet; im geprüften Zeitplan ist keine Abschaltung angekündigt. Das ist keine Garantie für sechs Monate. |
| `gpt-image-2` | Vorherige Beispielauswahl. Die Azure-Version `2026-04-21` wird am 21. Oktober 2027 ausgemustert. Direct OpenAI hat sie als veraltet eingestuft und schaltet sie am 10. Februar 2027 ab. |
| `gpt-image-2.5-sunburst` | Eine weitere GA-Option von Azure im Zeitplan. Für diese Übung nicht erforderlich; bewerten Sie Kosten und Qualität, bevor Sie wechseln. |
| `gpt-image-1.5` | Die Ausmusterung durch Azure am 16. Juni 2027 liegt nur fünf Tage nach dem Stichtag und ist keine Garantie dafür, dass die Version nicht als veraltet eingestuft wird. Direct OpenAI hat sie am 1. Dezember 2026 abgeschaltet. |
| `gpt-image-1-mini` | Azure mustert sie am 7. April 2027 aus; Direct OpenAI hat sie am 1. Dezember 2026 abgeschaltet. Kein Ersatz für diesen Zeitraum. |
| `gpt-image-1` | Das Azure-Preview-Angebot wurde am 28. Oktober 2026 ausgemustert. Nicht bereitstellen. |

Azure dokumentiert Flare auf dem v1- [Generierungsendpunkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) und dem [Bearbeitungsendpunkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Beide akzeptieren `1024x1024`, `quality="medium"` und `output_format="png"` und geben Base64-Bilddaten zurück. Senden Sie den veralteten `response_format` Parameter nicht. Die [OpenAI-Modellkarte](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) bestätigt Generierung, Bearbeitung und Inpainting für den direkten OpenAI-Snapshot.

Schließen Sie vor der Bereitstellung die [Überprüfung des Anbieterlebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), einschließlich der Auslaufdaten für Neukunden, der regionalen Verfügbarkeit und der Kosten. Die API-Formate wurden anhand der Dokumentation und Offline-Tests überprüft, nicht anhand einer Live-Image-Bereitstellung.

**Das Live-Lab bleibt während dieses Prüfzeitraums blockiert.** Es wurde kein Flare-Eintrag
im regionalen Katalog der geprüften Testressource gefunden, und es wurde kein Bildmodell
bereitgestellt. Die Bildrichtlinie von Direct OpenAI sieht eine Mindestkündigungsfrist von drei Monaten vor,
nicht von sechs Monaten. Die folgenden Anweisungen bewahren die Generierungs- und
Bearbeitungsübung für eine separat genehmigte Bereitstellung; weder Mock-PNG-Bytes
noch die Textgenerierung mit Foundry Local bestätigen dieses Bild-Lab.

> **Wichtig:** `gpt-image`-Modelle geben das generierte Bild als **base64** (`b64_json`) zurück, nicht als URL. Ihr Code dekodiert die base64-Zeichenfolge in Bytes und speichert sie – es gibt keine Bild-URL zum Herunterladen.

## Einrichtung

Sie können die Beispiele mit **Azure OpenAI in Microsoft Foundry** (die `aoai-*` Beispiele) oder der **OpenAI-Plattform** (die `oai-*` Beispiele) ausführen.

### 1. Erstellen und bereitstellen eines Modells

Wählen Sie für Azure eine `gpt-image-2.5-flare` Bereitstellung aus, nachdem Sie oben die genaue Version, Region und den Lebenszyklus überprüft haben. Verwenden Sie die [Anleitung zum Erstellen einer Ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) , wenn Sie noch nicht über eine kompatible Ressource verfügen. Bestätigen Sie bei direkter Verwendung von OpenAI den Zugriff auf `gpt-image-2.5-flare-2026-09-08`. Bildanfragen verursachen Kosten; das direkte OpenAI-Skript stellt eine Generierungsanfrage und eine Bearbeitungsanfrage.

### 2. Konfigurieren Sie Ihre `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Diese Werte finden Sie auf der **Bereitstellungen** Seite Ihrer Ressource im [Foundry-Portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Halten Sie die Bildbereitstellung getrennt von `AZURE_OPENAI_DEPLOYMENT`, die andere Lektionen für Text verwenden. Die eigenständigen Azure-Skripte und die TypeScript-App akzeptieren die alte Variable weiterhin als Fallback für bestehende Setups, die ausschließlich Bilder verwenden.

Für die direkte Nutzung von OpenAI setze `OPENAI_API_KEY`. Das Skript verwendet standardmäßig den datierten Flare-Snapshot; setze `OPENAI_IMAGE_MODEL` nur, wenn du bewusst ein anderes kompatibles Bildmodell auswählst, dessen Lebenszyklus geprüft wurde.

### 3. Installieren Sie die Bibliotheken

Erstellen Sie eine `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Erstellen und aktivieren Sie dann eine virtuelle Umgebung und installieren Sie:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Erstellen der App

Erstellen Sie `app.py` mit folgendem Code. Er generiert ein Bild und speichert es als PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Führen Sie es mit `python app.py` aus. Ein PNG wird unter `images/` gespeichert.

> Jeder Aufruf von `images.generate` erzeugt ein anderes Bild für denselben Prompt – Bildmodelle verwenden keinen `temperature`-Parameter (das ist eine Steuerung für die Textgenerierung). Um Vielfalt zu erhalten, rufen Sie einfach die API erneut auf; um die Vielfalt zu verringern, machen Sie Ihren Prompt spezifischer.

## Bilder bearbeiten

`gpt-image` Modelle können **bearbeiten** ein vorhandenes Bild: Stellen Sie das Bild und eine optionale **Maske** (die den zu ändernden Bereich markiert), sowie eine Eingabeaufforderung bereit, die die Änderung beschreibt. Wie bei der Generierung werden Bearbeitungen als Base64 zurückgegeben. Eine Maske muss eine PNG-Datei mit weniger als 4 MB und denselben Abmessungen wie das Eingabebild sein und transparente Pixel für den zu ändernden Bereich verwenden.

Führen Sie dieses Beispiel aus dem Verzeichnis der Lektion aus, um das Lounge-Bild und die passende Maske in `images/`. Es verwendet denselben Client und dasselbe Deployment wie das Generierungsbeispiel. Verwenden Sie `images.edit`, nicht die eingestellte DALL-E `images.create_variation` Operation.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/de/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/de/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/de/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Grenzen setzen mit Metaprompts

Sobald Sie Bilder generieren können, benötigen Sie Schutzmechanismen, damit Ihre App keine unsicheren oder nicht markenkonformen Inhalte produziert. Ein **Metaprompt** ist ein Text, den Sie dem Prompt des Benutzers voranstellen, um die Ausgabe des Modells einzuschränken.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# Übergib `prompt` an client.images.generate(...)
```

Jedes Bild wird nun innerhalb der durch den Metaprompt gesetzten Grenzen generiert. Kombinieren Sie dies mit den integrierten Inhaltsfiltern in Microsoft Foundry für eine mehrstufige Verteidigung.

## Aufgabe – Helfen wir den Schülern

Die Schüler von Edu4All benötigen Bilder für ihre Aufgaben. Erstellen Sie eine App, die Bilder von **Denkmalen** generiert (welche Denkmäler, das entscheiden Sie) und diese in verschiedenen, kreativen Kontexten platziert – etwa ein berühmtes Wahrzeichen bei Sonnenuntergang mit einem Kind, das es betrachtet.

Probieren Sie es selbst aus und vergleichen Sie dann mit den Referenzlösungen:

- **Python (Azure) Lösung:** Vergleichen Sie Ihre Arbeit mit [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) App:** Entdecken Sie das vollständige Generierungsbeispiel in [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) App:** Sehen Sie sich das direkte OpenAI-Beispiel in [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) App:** Erkunden Sie [das Bildgenerierungsprojekt](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) Notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) behält seinen älteren SDK-Pfad bei. Sein Flare-Anfragevertrag und seine Laufzeit müssen noch validiert werden; verwenden Sie für diese Migration das Python- oder TypeScript-v1-Beispiel.

Für angeleitete Übungen arbeiten Sie die Notebooks im [Python-Ordner](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` für Azure oder `oai-assignment.ipynb` für OpenAI.

## Gute Arbeit! Setzen Sie Ihr Lernen fort

Nach Abschluss dieser Lektion sehen Sie sich unsere [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um Ihr Wissen im Bereich generative KI weiter zu vertiefen!

Gehen Sie zu Lektion 10, um weiterzulernen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->