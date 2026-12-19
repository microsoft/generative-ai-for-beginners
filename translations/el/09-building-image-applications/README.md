# Δημιουργία Εφαρμογών Γεννήτριας Εικόνας

[![Δημιουργία Εφαρμογών Γεννήτριας Εικόνας](../../../translated_images/el/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Υπάρχει περισσότερα στα LLM πέρα από τη γεννήτρια κειμένου. Μπορείτε επίσης να δημιουργήσετε εικόνες από περιγραφές κειμένου. Οι εικόνες ως μέσο είναι χρήσιμες σε MedTech, αρχιτεκτονική, τουρισμό, ανάπτυξη παιχνιδιών, μάρκετινγκ και άλλα. Σε αυτό το μάθημα εξετάζουμε τα σημερινά μοντέλα **GPT Image** και δημιουργούμε μια εφαρμογή γεννήτριας εικόνας.

## Εισαγωγή

Η γεννήτρια εικόνας σας επιτρέπει να μετατρέψετε ένα φυσικό γλωσσικό αίτημα σε εικόνα. Σε αυτό το μάθημα δουλεύουμε με την οικογένεια μοντέλων **`gpt-image`** της OpenAI - τη σημερινή γενιά μοντέλων εικόνας που διατίθενται στην **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** και στην πλατφόρμα OpenAI. Αυτά τα μοντέλα αντικαθιστούν τα παλαιότερα μοντέλα DALL·E (DALL·E 2/3 είναι παλαιάς μορφής).

Καθ’ όλη τη διάρκεια του μαθήματος χρησιμοποιούμε μια φανταστική startup, την **Edu4All**, που δημιουργεί εργαλεία μάθησης. Η ομάδα θέλει να δημιουργήσει εικονογραφήσεις για εργασίες και υλικό μελέτης.

## Στόχοι μάθησης

Μέχρι το τέλος του μαθήματος θα μπορείτε να:

- Εξηγήσετε τι είναι η γεννήτρια εικόνας και πού είναι χρήσιμη.
- Κατανοήσετε την οικογένεια μοντέλων `gpt-image` και πώς διαφέρει από τα παλαιά μοντέλα DALL·E.
- Δημιουργήσετε μια εφαρμογή γεννήτριας εικόνας σε Python (και TypeScript / .NET).
- Επεξεργαστείτε εικόνες και εφαρμόσετε ασφάλεια με metaprompts.

## Τι είναι η γεννήτρια εικόνας;

Τα μοντέλα γεννήτριας εικόνας δημιουργούν εικόνες από κείμενο. Τα σύγχρονα μοντέλα όπως το `gpt-image` βασίζονται σε τεχνικές μετασχηματιστών και διάχυσης: το μοντέλο μαθαίνει τη σχέση μεταξύ κειμένου και εικόνων κατά την εκπαίδευση, μετά, με δεδομένο ένα αίτημα, σταδιακά «καθαρίζει» τον τυχαίο θόρυβο σε μια εικόνα που ταιριάζει με την περιγραφή.

Δύο δημοφιλείς οικογένειες μοντέλων εικόνας είναι:

- **`gpt-image` (OpenAI)** - η τρέχουσα γενιά, που χρησιμοποιείται σε αυτό το μάθημα. Υποστηρίζει γεννήτρια εικόνας από κείμενο και επεξεργασία εικόνων (inpainting με μάσκα).
- **Midjourney** - ένα δημοφιλές τρίτο μοντέλο με τη δική του υπηρεσία και ροή εργασίας στο Discord.

> Παλιότερα μοντέλα εικόνας OpenAI - **DALL·E 2** και **DALL·E 3** - είναι παλαιάς μορφής. Το DALL·E 3 δεν είναι πλέον διαθέσιμο για νέες αναπτύξεις, και λειτουργίες όπως `create_variation` υπήρχαν μόνο στο DALL·E 2. Χρησιμοποιήστε τα μοντέλα `gpt-image` για νέες εφαρμογές.

### Ποιο μοντέλο `gpt-image` να χρησιμοποιήσω;

**Ανασκόπηση κύκλου ζωής, 11 Δεκεμβρίου 2026:** Τα δείγματα Python και TypeScript χρησιμοποιούν πλέον **`gpt-image-2.5-flare`**, με τις μορφές αιτημάτων δημιουργίας και επεξεργασίας που περιγράφονται παρακάτω. Το Flare είναι η γρήγορη, καθημερινή επιλογή εικόνας· χρησιμοποιούμε μεσαία ποιότητα αντί για την ακριβότερη μέγιστη ρύθμιση. Αυτή η μετεγκατάσταση καταργεί τη διακοπή λειτουργίας του απευθείας OpenAI `gpt-image-2` διακοπή λειτουργίας, αλλά αυτό δεν **εγγυάται ότι δεν θα υπάρξει απόσυρση έως τις 11 Ιουνίου 2027**. Το Azure και το απευθείας OpenAI έχουν διαφορετικά χρονοδιαγράμματα.

| Μοντέλο | Σημειώσεις |
| --- | --- |
| **`gpt-image-2.5-flare`** | Νέα επιλογή δείγματος. Το γενικό χρονοδιάγραμμα της Azure αναφέρει την έκδοση `2026-09-09`, GA, απόσυρση στις 9 Σεπτεμβρίου 2027· η αναφορά Images API της παραθέτει το snapshot `2026-09-08`. Ελέγξτε την ακριβή έκδοση ανάπτυξης και το SKU αντί να θεωρείτε αυτές τις ημερομηνίες εναλλάξιμες. Το Direct OpenAI χρησιμοποιεί snapshot `gpt-image-2.5-flare-2026-09-08`, χωρίς ανακοινωμένο τερματισμό στο χρονοδιάγραμμα που ελέγχθηκε· αυτό δεν αποτελεί εγγύηση έξι μηνών. |
| `gpt-image-2` | Προηγούμενη επιλογή δείγματος. Η έκδοση Azure `2026-04-21` αποσύρεται στις 21 Οκτωβρίου 2027. Το Direct OpenAI την έχει καταργήσει και θα διακόψει τη λειτουργία της στις 10 Φεβρουαρίου 2027. |
| `gpt-image-2.5-sunburst` | Άλλη επιλογή Azure με GA στο χρονοδιάγραμμα. Δεν είναι απαραίτητη για αυτή την άσκηση· αξιολογήστε το κόστος και την ποιότητά της πριν από την αλλαγή. |
| `gpt-image-1.5` | Η απόσυρση από την Azure στις 16 Ιουνίου 2027 αφήνει μόνο πέντε ημέρες μετά το όριο, χωρίς να εγγυάται ότι δεν θα καταργηθεί. Το Direct OpenAI διέκοψε τη λειτουργία της την 1η Δεκεμβρίου 2026. |
| `gpt-image-1-mini` | Η Azure την αποσύρει στις 7 Απριλίου 2027· το Direct OpenAI διέκοψε τη λειτουργία της την 1η Δεκεμβρίου 2026. Δεν αποτελεί αντικατάσταση για αυτό το χρονικό διάστημα. |
| `gpt-image-1` | Η προσφορά προεπισκόπησης της Azure αποσύρθηκε στις 28 Οκτωβρίου 2026. Μην την αναπτύξετε. |

Η Azure τεκμηριώνει το Flare στο v1 [τελικό σημείο δημιουργίας](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) και [τελικό σημείο επεξεργασίας](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Και τα δύο δέχονται `1024x1024`, `quality="medium"` και `output_format="png"` και επιστρέφουν δεδομένα εικόνας base64. Μην στέλνετε την παρωχημένη `response_format` παράμετρο. [Κάρτα μοντέλου OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) επιβεβαιώνει τη δημιουργία, την επεξεργασία και το inpainting για το άμεσο στιγμιότυπο OpenAI.

Πριν από την παροχή, ολοκληρώστε την [επισκόπηση του κύκλου ζωής του παρόχου](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), συμπεριλαμβανομένων των ημερομηνιών απόσυρσης για νέους πελάτες, της περιφερειακής διαθεσιμότητας και του κόστους. Οι μορφές API ελέγχθηκαν με βάση την τεκμηρίωση και δοκιμές εκτός σύνδεσης, όχι μέσω ζωντανής ανάπτυξης εικόνας.

**Το ζωντανό εργαστήριο παραμένει αποκλεισμένο για αυτό το χρονικό διάστημα αξιολόγησης.** Δεν επιστράφηκε καταχώριση Flare
στον περιφερειακό κατάλογο του ελεγμένου δοκιμαστικού πόρου, και κανένα μοντέλο εικόνας δεν
αναπτύχθηκε. Η πολιτική εικόνων της OpenAI προβλέπει ελάχιστη προειδοποίηση απόσυρσης τριών μηνών,
όχι έξι μηνών. Οι παρακάτω οδηγίες διατηρούν την άσκηση δημιουργίας και
επεξεργασίας για μια ξεχωριστά εγκεκριμένη ανάπτυξη· ούτε τα εικονικά byte PNG
ούτε η δημιουργία κειμένου μέσω Foundry Local επαληθεύει αυτό το εργαστήριο εικόνων.

> **Σημαντικό:** Τα μοντέλα `gpt-image` επιστρέφουν την παραγόμενη εικόνα ως **base64** (`b64_json`), όχι ως URL. Ο κώδικάς σας αποκωδικοποιεί τη συμβολοσειρά base64 σε bytes και τη σώζει - δεν υπάρχει URL εικόνας για λήψη.

## Ρυθμίσεις

Μπορείτε να τρέξετε τα παραδείγματα στην **Azure OpenAI στο Microsoft Foundry** (τα δείγματα `aoai-*`) ή στην **πλατφόρμα OpenAI** (τα δείγματα `oai-*`).

### 1. Δημιουργία και ανάπτυξη μοντέλου

Για το Azure, επιλέξτε μια `gpt-image-2.5-flare` ανάπτυξη αφού ελέγξετε την ακριβή έκδοση, περιοχή και διάρκεια υποστήριξης παραπάνω. Χρησιμοποιήστε τον [οδηγό δημιουργίας πόρου](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) αν δεν διαθέτετε ήδη έναν συμβατό πόρο. Για απευθείας χρήση του OpenAI, επιβεβαιώστε ότι έχετε πρόσβαση σε `gpt-image-2.5-flare-2026-09-08`. Οι αιτήσεις δημιουργίας εικόνων χρεώνονται· το απευθείας σενάριο OpenAI πραγματοποιεί ένα αίτημα δημιουργίας και ένα αίτημα επεξεργασίας.

### 2. Ρυθμίστε το `.env` σας

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Βρείτε αυτές τις τιμές στη σελίδα **Αναπτύξεις** του πόρου σας στην [πύλη Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Διατηρήστε την ανάπτυξη εικόνας ξεχωριστή από `AZURE_OPENAI_DEPLOYMENT`, την οποία χρησιμοποιούν άλλα μαθήματα για κείμενο. Τα αυτόνομα σκριπτ Azure και η εφαρμογή TypeScript εξακολουθούν να δέχονται την παλιά μεταβλητή ως εφεδρική επιλογή για υπάρχουσες ρυθμίσεις μόνο για εικόνες.

Για απευθείας χρήση του OpenAI, ορίστε `OPENAI_API_KEY`. Το σενάριο χρησιμοποιεί από προεπιλογή το στιγμιότυπο Flare με ημερομηνία· ορίστε `OPENAI_IMAGE_MODEL` μόνο όταν επιλέγετε σκόπιμα κάποιο άλλο συμβατό μοντέλο εικόνας με ελεγμένο κύκλο ζωής.

### 3. Εγκαταστήστε τις βιβλιοθήκες

Δημιουργήστε ένα `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Μετά δημιουργήστε και ενεργοποιήστε ένα virtual environment και εγκαταστήστε:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Δημιουργία της εφαρμογής

Δημιουργήστε το `app.py` με τον παρακάτω κώδικα. Δημιουργεί μια εικόνα και την αποθηκεύει ως PNG.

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

Τρέξτε το με `python app.py`. Θα λάβετε ένα αρχείο PNG αποθηκευμένο στο `images/`.

> Κάθε κλήση στο `images.generate` παράγει διαφορετική εικόνα για το ίδιο αίτημα - τα μοντέλα εικόνας δεν δέχονται παράμετρο `temperature` (που ελέγχει τη γεννήτρια κειμένου). Για ποικιλία καλέστε απλά την API ξανά· για λιγότερη ποικιλία, κάντε το αίτημά σας πιο συγκεκριμένο.

## Επεξεργασία εικόνων

`gpt-image` τα μοντέλα μπορούν να **επεξεργαστούν** μια υπάρχουσα εικόνα: δώστε την εικόνα, ένα προαιρετικό **μάσκα** (που υποδεικνύει την περιοχή προς αλλαγή), και μια προτροπή που περιγράφει την αλλαγή. Όπως και στη δημιουργία, οι επεξεργασίες επιστρέφονται ως base64. Η μάσκα πρέπει να είναι αρχείο PNG μικρότερο από 4 MB, να έχει τις ίδιες διαστάσεις με την εικόνα εισόδου και να χρησιμοποιεί διαφανή pixel για την περιοχή προς αλλαγή.

Εκτελέστε αυτό το παράδειγμα από τον κατάλογο του μαθήματος για να χρησιμοποιήσετε την εικόνα του lounge και την αντίστοιχη μάσκα στο `images/`. Χρησιμοποιεί το ίδιο πρόγραμμα-πελάτη και την ίδια ανάπτυξη με το παράδειγμα δημιουργίας. Χρησιμοποιήστε `images.edit`, όχι το καταργημένο DALL-E `images.create_variation` λειτουργία.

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
  <img src="../../../translated_images/el/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/el/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/el/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Ορισμός ορίων με metaprompts

Μόλις μπορείτε να δημιουργείτε εικόνες, χρειάζεστε κανόνες ασφάλειας ώστε η εφαρμογή σας να μην παράγει μη ασφαλές ή μη σύμφωνο με την εταιρεία περιεχόμενο. Ένα **metaprompt** είναι κείμενο που προσθέτετε πριν από το αίτημα χρήστη για να περιορίσετε την έξοδο του μοντέλου.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# περάστε το `prompt` στο client.images.generate(...)
```

Κάθε εικόνα παράγεται τώρα εντός των ορίων που θέτει το metaprompt. Συνδυάστε αυτό με τα φίλτρα περιεχομένου που είναι ενσωματωμένα στο Microsoft Foundry για βαθιά προστασία.

## Εργασία - ας υποστηρίξουμε τους μαθητές

Οι μαθητές της Edu4All χρειάζονται εικόνες για τις αξιολογήσεις τους. Δημιουργήστε μια εφαρμογή που παράγει εικόνες **μνημείων** (ποια μνημεία περιλαμβάνονται είναι δική σας επιλογή) τοποθετημένα σε διαφορετικά, δημιουργικά περιβάλλοντα - για παράδειγμα, ένα διάσημο σημείο κατά το ηλιοβασίλεμα με ένα παιδί να κοιτάζει.

Δοκιμάστε το μόνοι σας και μετά συγκρίνετε με τις λύσεις αναφοράς:

- **Python (Azure) λύση:** Συγκρίνετε την εργασία σας με [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) εφαρμογή:** Εξερευνήστε το πλήρες παράδειγμα δημιουργίας στο [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) εφαρμογή:** Δείτε το άμεσο παράδειγμα OpenAI στο [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) εφαρμογή:** Εξερευνήστε [το έργο δημιουργίας εικόνων](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) σημειωματάριο:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) εξακολουθεί να χρησιμοποιεί την παλαιότερη διαδρομή SDK. Το συμβόλαιο αιτημάτων Flare και το runtime του εξακολουθούν να χρειάζονται επικύρωση· για αυτήν τη μετάβαση, χρησιμοποιήστε το παράδειγμα v1 σε Python ή TypeScript.

Για καθοδηγούμενη εξάσκηση, εργαστείτε με τα σημειωματάρια στον [φάκελο Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` για το Azure ή `oai-assignment.ipynb` για το OpenAI.

## Υπέροχη δουλειά! Συνεχίστε τη μάθησή σας

Μετά την ολοκλήρωση αυτού του μαθήματος, δείτε τη [συλλογή μάθησης Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να αναβαθμίζετε τις γνώσεις σας στη Γεννητική AI!

Προχωρήστε στο μάθημα 10 για να συνεχίσετε τη μάθηση.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->