# Tworzenie aplikacji do generowania obrazów

[![Tworzenie aplikacji do generowania obrazów](../../../translated_images/pl/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-y oferują nie tylko generowanie tekstu. Możesz także generować obrazy na podstawie opisów tekstowych. Obrazy jako modalność są użyteczne w MedTech, architekturze, turystyce, tworzeniu gier, marketingu i innych dziedzinach. W tej lekcji przyjrzymy się obecnym modelom **GPT Image** i stworzymy aplikację do generowania obrazów.

## Wprowadzenie

Generowanie obrazów pozwala zamienić polecenie w języku naturalnym na obraz. W tej lekcji pracujemy z rodziną modeli **`gpt-image`** od OpenAI – najnowszą generacją modeli obrazów dostępną na **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** i platformie OpenAI. Modele te zastępują starsze DALL·E (DALL·E 2/3 to modele legacy).

W trakcie lekcji korzystamy z fikcyjnego startupu, **Edu4All**, który tworzy narzędzia edukacyjne. Zespół chce generować ilustracje do zadań i materiałów do nauki.

## Cele nauki

Po ukończeniu tej lekcji będziesz potrafił:

- Wyjaśnić, czym jest generowanie obrazów i gdzie jest przydatne.
- Zrozumieć rodzinę modeli `gpt-image` i jak różnią się od modeli legacy DALL·E.
- Zbudować aplikację do generowania obrazów w Pythonie (oraz TypeScript / .NET).
- Edytować obrazy i stosować zabezpieczenia za pomocą metapromptów.

## Czym jest generowanie obrazów?

Modele generowania obrazów tworzą obrazy na podstawie tekstowego polecenia. Nowoczesne modele takie jak `gpt-image` opierają się na technikach transformera i dyfuzji: model uczy się związku między tekstem a obrazami podczas szkolenia, następnie, na podstawie polecenia, iteracyjnie "odszumia" losowy szum, tworząc obraz pasujący do opisu.

Dwie dobrze znane rodziny modeli obrazów to:

- **`gpt-image` (OpenAI)** – obecna generacja, używana w tej lekcji. Obsługuje generowanie tekst-na-obraz i edycję obrazów (inpainting z maską).
- **Midjourney** – popularny model zewnętrzny z własną usługą i workflow bazującym na Discordzie.

> Starsze modele obrazów OpenAI - **DALL·E 2** i **DALL·E 3** - to modele legacy. DALL·E 3 nie jest już dostępny dla nowych wdrożeń, a funkcje takie jak `create_variation` istniały tylko w DALL·E 2. Dla nowych aplikacji używaj modeli `gpt-image`.

### Który model `gpt-image` wybrać?

**Przegląd cyklu życia, 11 grudnia 2026 r.:** Przykłady w Pythonie i TypeScript korzystają teraz z **`gpt-image-2.5-flare`**, przy użyciu formatów żądań generowania i edycji opisanych poniżej. Flare to szybka, codzienna opcja do obrazów; używamy średniej jakości zamiast droższego ustawienia maksymalnego. Ta migracja eliminuje bezpośrednie `gpt-image-2` wyłączenie, ale nie daje **gwarancji, że do 11 czerwca 2027 r. nie nastąpi wycofanie**. Azure i bezpośrednie OpenAI mają różne harmonogramy.

| Model | Uwagi |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nowy wybór próbki. Ogólny harmonogram Azure wymienia wersję `2026-09-09`, ogólnodostępną (GA), z datą wycofania 9 września 2027 r.; dokumentacja Images API wymienia migawkę `2026-09-08`. Sprawdź dokładną wersję wdrożenia i jednostkę SKU, zamiast traktować te daty jako równoważne. Bezpośrednia usługa OpenAI korzysta z migawki `gpt-image-2.5-flare-2026-09-08`, której zamknięcia nie ogłoszono w sprawdzonym harmonogramie; nie stanowi to gwarancji na sześć miesięcy. |
| `gpt-image-2` | Poprzedni wybór próbki. Wersja Azure `2026-04-21` zostanie wycofana 21 października 2027 r. Bezpośrednia usługa OpenAI uznała ją za przestarzałą i zamknie ją 10 lutego 2027 r. |
| `gpt-image-2.5-sunburst` | Kolejna ogólnodostępna opcja Azure wymieniona w harmonogramie. Nie jest potrzebna w tym ćwiczeniu; przed zmianą oceń jej koszt i jakość. |
| `gpt-image-1.5` | Wycofanie w Azure 16 czerwca 2027 r. daje tylko pięć dni zapasu względem terminu granicznego, a nie gwarancję, że wersja nie zostanie uznana za przestarzałą. Bezpośrednia usługa OpenAI zamknęła ją 1 grudnia 2026 r. |
| `gpt-image-1-mini` | Azure wycofa tę wersję 7 kwietnia 2027 r.; bezpośrednia usługa OpenAI zamknęła ją 1 grudnia 2026 r. Nie zastąpi ona wersji na ten okres. |
| `gpt-image-1` | Oferta Azure w wersji zapoznawczej została wycofana 28 października 2026 r. Nie wdrażaj jej. |

Azure dokumentuje Flare w wersji v1 [punkt końcowy generowania](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) i [punkt końcowy edycji](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Oba akceptują `1024x1024`, `quality="medium"` i `output_format="png"` i zwracają dane obrazu w formacie base64. Nie wysyłaj przestarzałego `response_format` parametru. [Karta modelu OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) potwierdza obsługę generowania, edycji i inpaintingu w bezpośredniej migawce OpenAI.

Przed aprowizacją przeprowadź [przegląd cyklu życia dostawcy](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), w tym daty wycofania dla nowych klientów, dostępność regionalną i koszty. Formaty API sprawdzono na podstawie dokumentacji i testów offline, a nie podczas rzeczywistego wdrożenia obrazu.

**Laboratorium na żywo pozostaje niedostępne w tym okresie przeglądu.** Nie zwrócono żadnego wpisu Flare
w regionalnym katalogu sprawdzanego zasobu testowego i nie wdrożono żadnego modelu obrazów.
Zasady OpenAI dotyczące obrazów przewidują minimalny trzymiesięczny okres
powiadomienia o wycofaniu, a nie sześciomiesięczny. Poniższe instrukcje zachowują ćwiczenie z generowania i
edycji dla osobno zatwierdzonego wdrożenia; ani bajty mock PNG,
ani generowanie tekstu w Foundry Local nie weryfikują tego laboratorium obrazów.

> **Ważne:** modele `gpt-image` zwracają wygenerowany obraz jako **base64** (`b64_json`), a nie jako URL. Twój kod dekoduje ciąg base64 do bajtów i zapisuje obraz – nie ma URL do pobrania.

## Konfiguracja

Możesz uruchomić przykłady przeciwko **Azure OpenAI w Microsoft Foundry** (przykłady `aoai-*`) lub platformie **OpenAI** (przykłady `oai-*`).

### 1. Utwórz i wdroż model

W przypadku platformy Azure wybierz `gpt-image-2.5-flare` wdrożenie po sprawdzeniu powyżej dokładnej wersji, regionu i cyklu życia. Skorzystaj z [przewodnika tworzenia zasobu](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) jeśli nie masz jeszcze zgodnego zasobu. W przypadku bezpośredniego dostępu do OpenAI potwierdź dostęp do `gpt-image-2.5-flare-2026-09-08`. Żądania obrazów są płatne; skrypt bezpośredniego dostępu do OpenAI wykonuje jedno żądanie generowania i jedno żądanie edycji.

### 2. Skonfiguruj plik `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Wartości te znajdziesz na stronie **Wdrożenia** dotyczącej zasobu w [portalu Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Wdrożenie obrazu trzymaj oddzielnie od `AZURE_OPENAI_DEPLOYMENT`, której inne lekcje używają do tekstu. Samodzielne skrypty Azure i aplikacja TypeScript nadal akceptują starą zmienną jako zmienną rezerwową dla istniejących konfiguracji obsługujących wyłącznie obrazy.

W przypadku bezpośredniego korzystania z OpenAI ustaw `OPENAI_API_KEY`. Skrypt domyślnie korzysta z migawki Flare oznaczonej datą; ustaw `OPENAI_IMAGE_MODEL` wyłącznie wtedy, gdy celowo wybierasz inny zgodny model obrazu, którego cykl życia został zweryfikowany.

### 3. Zainstaluj biblioteki

Utwórz plik `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Następnie utwórz i aktywuj środowisko wirtualne i zainstaluj:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Zbuduj aplikację

Utwórz plik `app.py` z poniższym kodem. Generuje obraz i zapisuje go jako PNG.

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

Uruchom go z `python app.py`. Otrzymasz PNG zapisany w folderze `images/`.

> Każde wywołanie `images.generate` daje inny obraz dla tego samego polecenia – modele obrazów nie używają parametru `temperature` (to kontrolka generowania tekstu). Aby uzyskać różnorodność, wywołaj API ponownie; aby ją zmniejszyć, doprecyzuj polecenie.

## Edycja obrazów

`gpt-image` modele mogą **edytować** istniejący obraz: podaj obraz, opcjonalną **maskę** (która oznacza obszar do zmiany), oraz prompt opisujący zmianę. Podobnie jak w przypadku generowania, edycje są zwracane w postaci base64. Maska musi być plikiem PNG mniejszym niż 4 MB, mieć takie same wymiary jak obraz wejściowy i używać przezroczystych pikseli w obszarze do zmiany.

Uruchom ten przykład z katalogu lekcji, aby użyć obrazu salonu i pasującej maski w `images/`. Wykorzystuje tego samego klienta i wdrożenie co przykład generowania. Użyj `images.edit`, a nie wycofanej operacji DALL-E `images.create_variation` operacji.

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
  <img src="../../../translated_images/pl/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pl/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pl/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Ustalanie ograniczeń za pomocą metapromptów

Gdy potrafisz już generować obrazy, potrzebujesz zabezpieczeń, by aplikacja nie tworzyła niebezpiecznych lub niezgodnych z marką treści. **Metaprompt** to tekst, który dopisujesz przed poleceniem użytkownika, aby ograniczyć output modelu.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# przekaż `prompt` do client.images.generate(...)
```

Każdy obraz jest teraz generowany w ramach granic wyznaczonych przez metaprompt. Połącz to z filtrami treści wbudowanymi w Microsoft Foundry, aby zapewnić wielowarstwową ochronę.

## Zadanie – pomóż uczniom

Uczniowie Edu4All potrzebują obrazów do swoich ocen. Zbuduj aplikację generującą obrazy **pomników** (które pomniki wybierzesz, zależy od Ciebie) umieszczonych w różnych, kreatywnych kontekstach – na przykład słynna budowla o zachodzie słońca z dzieckiem patrzącym na nią.

Spróbuj sam, a potem porównaj z rozwiązaniami referencyjnymi:

- **Python (Azure) rozwiązanie:** Porównaj swoją pracę z [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplikacja:** Zapoznaj się z pełnym przykładem generowania w [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplikacja:** Zobacz bezpośredni przykład OpenAI w [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplikacja:** Zapoznaj się z [projektem generowania obrazów](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notatnik:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) zachowuje starszą ścieżkę SDK. Jego kontrakt żądania Flare i środowisko uruchomieniowe nadal wymagają weryfikacji; na potrzeby tej migracji użyj przykładu v1 w Pythonie lub TypeScript.

Aby przećwiczyć materiał, wykonaj ćwiczenia w notesach w [folderze Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` dla platformy Azure lub `oai-assignment.ipynb` dla OpenAI.

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji sprawdź naszą kolekcję [Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej rozwijać swoją wiedzę na temat Generatywnej AI!

Przejdź do lekcji 10, aby kontynuować naukę.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->