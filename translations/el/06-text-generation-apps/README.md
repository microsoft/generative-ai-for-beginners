# Δημιουργία εφαρμογών παραγωγής κειμένου

[![Δημιουργία εφαρμογών παραγωγής κειμένου](../../../translated_images/el/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Κάντε κλικ στην παραπάνω εικόνα για να δείτε το βίντεο αυτού του μαθήματος)_

Όπως είδατε μέχρι τώρα σε αυτό το πρόγραμμα σπουδών, υπάρχουν βασικές έννοιες όπως οι προτροπές, καθώς και ένας ολόκληρος κλάδος που ονομάζεται «μηχανική προτροπών». Πολλά εργαλεία με τα οποία μπορείτε να αλληλεπιδράσετε, όπως το ChatGPT, το Office 365, το Microsoft Power Platform και άλλα, υποστηρίζουν τη χρήση προτροπών για την εκτέλεση εργασιών.

Για να προσθέσετε μια τέτοια εμπειρία σε μια εφαρμογή, πρέπει να κατανοήσετε έννοιες όπως οι προτροπές και οι συμπληρώσεις, καθώς και να επιλέξετε μια βιβλιοθήκη για να χρησιμοποιήσετε. Αυτό ακριβώς θα μάθετε σε αυτό το κεφάλαιο.

## Εισαγωγή

Σε αυτό το κεφάλαιο θα:

- Μάθετε για τη βιβλιοθήκη openai και τις βασικές έννοιές της.
- Δημιουργήσετε μια εφαρμογή παραγωγής κειμένου χρησιμοποιώντας το openai.
- Κατανοήσετε πώς να χρησιμοποιείτε έννοιες όπως η προτροπή, η θερμοκρασία και τα διακριτικά για να δημιουργήσετε μια εφαρμογή παραγωγής κειμένου.

## Μαθησιακοί στόχοι

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγήσετε τι είναι μια εφαρμογή παραγωγής κειμένου.
- Δημιουργήσετε μια εφαρμογή παραγωγής κειμένου χρησιμοποιώντας το openai.
- Ρυθμίσετε την εφαρμογή σας ώστε να χρησιμοποιεί περισσότερα ή λιγότερα διακριτικά και να αλλάζετε επίσης τη θερμοκρασία για ποικίλα αποτελέσματα.

## Τι είναι μια εφαρμογή παραγωγής κειμένου;

Συνήθως, όταν δημιουργείτε μια εφαρμογή, διαθέτει κάποιο είδος διεπαφής, όπως η παρακάτω:

- Βασισμένη σε εντολές. Οι εφαρμογές κονσόλας είναι τυπικές εφαρμογές στις οποίες πληκτρολογείτε μια εντολή και εκτελείται μια εργασία. Για παράδειγμα, `git` είναι μια εφαρμογή βασισμένη σε εντολές.
- Διεπαφή χρήστη (ΔΧ). Ορισμένες εφαρμογές διαθέτουν γραφικές διεπαφές χρήστη (ΓΔΧ) στις οποίες κάνετε κλικ σε κουμπιά, εισάγετε κείμενο, επιλέγετε επιλογές και άλλα.

### Οι εφαρμογές κονσόλας και διεπαφής χρήστη έχουν περιορισμούς

Συγκρίνετέ τη με μια εφαρμογή βασισμένη σε εντολές, στην οποία πληκτρολογείτε μια εντολή:

- **Έχει περιορισμούς**. Δεν μπορείτε απλώς να πληκτρολογήσετε οποιαδήποτε εντολή, παρά μόνο εκείνες που υποστηρίζει η εφαρμογή.
- **Ειδική για τη γλώσσα**. Ορισμένες εφαρμογές υποστηρίζουν πολλές γλώσσες, αλλά από προεπιλογή η εφαρμογή έχει δημιουργηθεί για μια συγκεκριμένη γλώσσα, ακόμη κι αν μπορείτε να προσθέσετε υποστήριξη για περισσότερες γλώσσες.

### Πλεονεκτήματα των εφαρμογών παραγωγής κειμένου

Πώς διαφέρει, λοιπόν, μια εφαρμογή παραγωγής κειμένου;

Σε μια εφαρμογή παραγωγής κειμένου, έχετε μεγαλύτερη ευελιξία και δεν περιορίζεστε σε ένα σύνολο εντολών ή σε μια συγκεκριμένη γλώσσα εισόδου. Αντίθετα, μπορείτε να αλληλεπιδράτε με την εφαρμογή σε φυσική γλώσσα. Ένα ακόμη πλεονέκτημα είναι ότι αλληλεπιδράτε ήδη με μια πηγή δεδομένων που έχει εκπαιδευτεί σε ένα τεράστιο σύνολο πληροφοριών, ενώ μια παραδοσιακή εφαρμογή μπορεί να περιορίζεται από τα δεδομένα μιας βάσης δεδομένων.

### Τι μπορώ να δημιουργήσω με μια εφαρμογή παραγωγής κειμένου;

Μπορείτε να δημιουργήσετε πολλά πράγματα. Για παράδειγμα:

- **Ένα chatbot**. Ένα chatbot που απαντά σε ερωτήσεις σχετικά με θέματα όπως η εταιρεία σας και τα προϊόντα της θα μπορούσε να είναι κατάλληλο.
- **Βοηθός**. Τα LLM είναι εξαιρετικά σε εργασίες όπως η σύνοψη κειμένου, η εξαγωγή πληροφοριών από κείμενο, η δημιουργία κειμένων όπως βιογραφικά και πολλά άλλα.
- **Βοηθός κώδικα**. Ανάλογα με το γλωσσικό μοντέλο που χρησιμοποιείτε, μπορείτε να δημιουργήσετε έναν βοηθό κώδικα που θα σας βοηθά να γράφετε κώδικα. Για παράδειγμα, μπορείτε να χρησιμοποιήσετε ένα προϊόν όπως το GitHub Copilot, καθώς και το ChatGPT, για να σας βοηθήσει να γράψετε κώδικα.

## Πώς μπορώ να ξεκινήσω;

Αρχικά, πρέπει να βρείτε έναν τρόπο ενσωμάτωσης με ένα LLM, κάτι που συνήθως περιλαμβάνει τις δύο ακόλουθες προσεγγίσεις:

- Χρησιμοποιήστε ένα API. Σε αυτήν την περίπτωση, δημιουργείτε αιτήματα web με την προτροπή σας και λαμβάνετε το παραγόμενο κείμενο.
- Χρησιμοποιήστε μια βιβλιοθήκη. Οι βιβλιοθήκες ενσωματώνουν τις κλήσεις API και διευκολύνουν τη χρήση τους.

Για το Microsoft Foundry, ακολουθήστε τις οδηγίες για τη [ρύθμιση παρόχου και κύκλου ζωής](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
πριν από την ανάπτυξη. Το [αυτόνομο δείγμα συνταγής Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
υποστηρίζει είτε ένα επιτρεπόμενο κλειδί πόρου είτε τον [έλεγχο ταυτότητας Microsoft Entra ID χωρίς κλειδί](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Αυτή η εναλλαγή ελέγχου ταυτότητας ισχύει μόνο για αυτό το σενάριο· τα σημειωματάρια και τα
παραδείγματα TypeScript εξακολουθούν να χρησιμοποιούν την τεκμηριωμένη ρύθμιση με κλειδί.

## Βιβλιοθήκες/SDK

Υπάρχουν μερικές γνωστές βιβλιοθήκες για την εργασία με LLM, όπως οι εξής:

- **openai**, αυτή η βιβλιοθήκη διευκολύνει τη σύνδεση με το μοντέλο σας και την υποβολή προτροπών.

Υπάρχουν επίσης βιβλιοθήκες που λειτουργούν σε υψηλότερο επίπεδο, όπως οι εξής:

- **Langchain**. Το Langchain είναι γνωστό και υποστηρίζει την Python.
- **Semantic Kernel**. Το Semantic Kernel είναι μια βιβλιοθήκη της Microsoft που υποστηρίζει τις γλώσσες C#, Python και Java.

## Η πρώτη εφαρμογή με το openai

Ας δούμε πώς μπορούμε να δημιουργήσουμε την πρώτη μας εφαρμογή, ποιες βιβλιοθήκες χρειαζόμαστε, πόσα απαιτούνται και ούτω καθεξής.

### Εγκατάσταση του openai

Υπάρχουν πολλές βιβλιοθήκες για αλληλεπίδραση με το OpenAI ή το Azure OpenAI. Μπορείτε επίσης να χρησιμοποιήσετε πολλές γλώσσες προγραμματισμού, όπως C#, Python, JavaScript, Java και άλλες. Επιλέξαμε να χρησιμοποιήσουμε τη `openai` βιβλιοθήκη Python, επομένως θα χρησιμοποιήσουμε την εντολή `pip` για να την εγκαταστήσουμε.

```bash
pip install openai
```

### Δημιουργία πόρου

Πρέπει να εκτελέσετε τα ακόλουθα βήματα:

- Δημιουργήστε έναν λογαριασμό στο Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Αποκτήστε πρόσβαση στο Azure OpenAI. Μεταβείτε στη διεύθυνση [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) και ζητήστε πρόσβαση.

  > [!NOTE]
  > Κατά τη σύνταξη αυτού του κειμένου, πρέπει να υποβάλετε αίτηση για πρόσβαση στο Azure OpenAI.

- Εγκαταστήστε την Python <https://www.python.org/>
- Δημιουργήστε έναν πόρο Azure OpenAI Service. Δείτε αυτόν τον οδηγό για το πώς να [δημιουργήσετε έναν πόρο](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Εντοπισμός κλειδιού API και τελικού σημείου

Σε αυτό το σημείο, πρέπει να υποδείξετε στη βιβλιοθήκη `openai` ποιο κλειδί API θα χρησιμοποιήσει. Για να βρείτε το κλειδί API, μεταβείτε στην ενότητα «Κλειδιά και τελικό σημείο» του πόρου Azure OpenAI και αντιγράψτε την τιμή «Κλειδί 1».

![Η καρτέλα πόρου «Κλειδιά και τελικό σημείο» στην πύλη Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Τώρα που αντιγράψατε αυτές τις πληροφορίες, ας ρυθμίσουμε τις βιβλιοθήκες ώστε να τις χρησιμοποιούν.

> [!NOTE]
> Συνιστάται να διαχωρίζετε το κλειδί API από τον κώδικά σας. Μπορείτε να το κάνετε χρησιμοποιώντας μεταβλητές περιβάλλοντος.
>
> - Ορίστε τη μεταβλητή περιβάλλοντος `OPENAI_API_KEY` στην τιμή του κλειδιού API σας.
>   `export OPENAI_API_KEY='sk-...'`

### Ρύθμιση παραμέτρων του Azure

Αν χρησιμοποιείτε το Azure OpenAI (που αποτελεί πλέον μέρος του Microsoft Foundry), δείτε πώς μπορείτε να ρυθμίσετε τις παραμέτρους. Χρησιμοποιούμε τον τυπικό `OpenAI` client με στόχο το τελικό σημείο του Azure OpenAI `/openai/v1/` , ο οποίος λειτουργεί με το Responses API και δεν χρειάζεται `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Παραπάνω ορίζουμε τα εξής:

- `api_key`, αυτό είναι το κλειδί API που βρίσκεται στην πύλη Azure ή στην πύλη Microsoft Foundry.
- `base_url`, αυτό είναι το τελικό σημείο του πόρου Foundry σας με προσθήκη του `/openai/v1/` . Το σταθερό τελικό σημείο v1 λειτουργεί τόσο με το OpenAI όσο και με το Azure OpenAI, χωρίς `api_version` διαχείριση.

> [!NOTE] > `os.environ` διαβάζει μεταβλητές περιβάλλοντος. Μπορείτε να το χρησιμοποιήσετε για να διαβάσετε μεταβλητές περιβάλλοντος όπως η `AZURE_OPENAI_API_KEY` και η `AZURE_OPENAI_ENDPOINT`. Ορίστε αυτές τις μεταβλητές περιβάλλοντος στο τερματικό σας ή χρησιμοποιώντας μια βιβλιοθήκη όπως η `dotenv`.

## Δημιουργία κειμένου

Για να δημιουργήσετε κείμενο, χρησιμοποιήστε το Responses API μέσω της μεθόδου `responses.create` . Ακολουθεί ένα παράδειγμα:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Στον παραπάνω κώδικα, δημιουργούμε μια απόκριση και περνάμε το μοντέλο που θέλουμε να χρησιμοποιήσουμε μαζί με την προτροπή. Στη συνέχεια, εκτυπώνουμε το παραγόμενο κείμενο μέσω της `response.output_text`.

### Συνομιλίες πολλαπλών γύρων

Το Responses API είναι κατάλληλο τόσο για τη δημιουργία κειμένου ενός γύρου όσο και για chatbot πολλαπλών γύρων — παρέχετε μια λίστα μηνυμάτων στην `input` για να δημιουργήσετε μια συνομιλία:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Περισσότερα για αυτήν τη λειτουργικότητα σε επόμενο κεφάλαιο.

## Άσκηση - η πρώτη σας εφαρμογή παραγωγής κειμένου

Τώρα που μάθαμε πώς να ρυθμίζουμε και να διαμορφώνουμε το openai, ήρθε η ώρα να δημιουργήσετε την πρώτη σας εφαρμογή παραγωγής κειμένου. Για να δημιουργήσετε την εφαρμογή σας, ακολουθήστε τα εξής βήματα:

1. Δημιουργήστε ένα εικονικό περιβάλλον και εγκαταστήστε το openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Αν χρησιμοποιείτε Windows, πληκτρολογήστε `venv\Scripts\activate` αντί για `source venv/bin/activate`.

   > [!NOTE]
   > Εντοπίστε το κλειδί Azure OpenAI μεταβαίνοντας στη διεύθυνση [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) και αναζητήστε `Open AI` και επιλέξτε το `Open AI resource` και, στη συνέχεια, επιλέξτε `Keys and Endpoint` και αντιγράψτε την τιμή `Key 1` .

1. Δημιουργήστε ένα αρχείο _app.py_ και προσθέστε τον ακόλουθο κώδικα:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Αν χρησιμοποιείτε το απλό OpenAI (και όχι το Azure), χρησιμοποιήστε `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (χωρίς `base_url`) και περάστε ένα όνομα μοντέλου όπως το `gpt-6-luna` αντί για ένα όνομα ανάπτυξης. Ελέγξτε την [ανασκόπηση κύκλου ζωής για τον συγκεκριμένο πάροχο](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)· το Azure και το άμεσο OpenAI έχουν διαφορετικά χρονοδιαγράμματα.

   Θα πρέπει να δείτε μια έξοδο όπως η ακόλουθη:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Διαφορετικοί τύποι προτροπών για διαφορετικές εργασίες

Τώρα είδατε πώς να δημιουργείτε κείμενο χρησιμοποιώντας μια προτροπή. Έχετε ήδη ένα πρόγραμμα που εκτελείται και το οποίο μπορείτε να τροποποιήσετε και να αλλάξετε, ώστε να δημιουργεί διαφορετικούς τύπους κειμένου.

Οι προτροπές μπορούν να χρησιμοποιηθούν για κάθε είδους εργασίες. Για παράδειγμα:

- **Δημιουργία ενός τύπου κειμένου**. Για παράδειγμα, μπορείτε να δημιουργήσετε ένα ποίημα, ερωτήσεις για ένα κουίζ κ.λπ.
- **Αναζήτηση πληροφοριών**. Μπορείτε να χρησιμοποιήσετε προτροπές για να αναζητήσετε πληροφορίες, όπως στο ακόλουθο παράδειγμα: «Τι σημαίνει CORS στην ανάπτυξη web;».
- **Δημιουργία κώδικα**. Μπορείτε να χρησιμοποιήσετε προτροπές για να δημιουργήσετε κώδικα, για παράδειγμα, να αναπτύξετε μια κανονική έκφραση για την επικύρωση διευθύνσεων email ή, γιατί όχι, να δημιουργήσετε ένα ολόκληρο πρόγραμμα, όπως μια εφαρμογή web;

## Μια πιο πρακτική περίπτωση χρήσης: δημιουργία συνταγών

Φανταστείτε ότι έχετε υλικά στο σπίτι και θέλετε να μαγειρέψετε κάτι. Για αυτό χρειάζεστε μια συνταγή. Ένας τρόπος να βρείτε συνταγές είναι να χρησιμοποιήσετε μια μηχανή αναζήτησης ή ένα LLM.

Θα μπορούσατε να γράψετε μια προτροπή όπως η εξής:

> «Δείξε μου 5 συνταγές για ένα πιάτο με τα ακόλουθα υλικά: κοτόπουλο, πατάτες και καρότα. Για κάθε συνταγή, παράθεσε όλα τα υλικά που χρησιμοποιούνται»

Με βάση την παραπάνω προτροπή, ενδέχεται να λάβετε μια παρόμοια απάντηση:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Αυτό το αποτέλεσμα είναι εξαιρετικό, ξέρω τι να μαγειρέψω. Σε αυτό το σημείο, χρήσιμες βελτιώσεις θα μπορούσαν να είναι:

- Αφαίρεση υλικών που δεν μου αρέσουν ή στα οποία έχω αλλεργία.
- Δημιουργία λίστας αγορών, σε περίπτωση που δεν έχω όλα τα υλικά στο σπίτι.

Για τις παραπάνω περιπτώσεις, ας προσθέσουμε μια επιπλέον προτροπή:

> «Παρακαλώ αφαίρεσε τις συνταγές με σκόρδο, καθώς έχω αλλεργία, και αντικατάστησέ το με κάτι άλλο. Επίσης, δημιούργησε μια λίστα αγορών για τις συνταγές, λαμβάνοντας υπόψη ότι έχω ήδη κοτόπουλο, πατάτες και καρότα στο σπίτι.»

Τώρα έχετε ένα νέο αποτέλεσμα, δηλαδή:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Αυτές είναι οι πέντε συνταγές σας, χωρίς να αναφέρεται σκόρδο, και έχετε επίσης μια λίστα αγορών που λαμβάνει υπόψη όσα έχετε ήδη στο σπίτι.

## Άσκηση - δημιουργία εφαρμογής παραγωγής συνταγών

Τώρα που εξετάσαμε ένα σενάριο, ας γράψουμε κώδικα που να υλοποιεί το σενάριο που παρουσιάστηκε. Για να το κάνετε αυτό, ακολουθήστε τα εξής βήματα:

1. Χρησιμοποιήστε το υπάρχον αρχείο _app.py_ ως αφετηρία
1. Εντοπίστε τη μεταβλητή `prompt` και αλλάξτε τον κώδικά της ως εξής:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Αν εκτελέσετε τώρα τον κώδικα, θα πρέπει να δείτε μια παρόμοια έξοδο:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ΣΗΜΕΙΩΣΗ: το LLM σας είναι μη ντετερμινιστικό, επομένως μπορεί να λαμβάνετε διαφορετικά αποτελέσματα κάθε φορά που εκτελείτε το πρόγραμμα.

   Ωραία, ας δούμε πώς μπορούμε να βελτιώσουμε τα πράγματα. Θέλουμε ο κώδικας να είναι ευέλικτος, ώστε να μπορούμε να αλλάζουμε τα υλικά και τον αριθμό των συνταγών.

1. Ας αλλάξουμε τον κώδικα με τον ακόλουθο τρόπο:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Μια δοκιμαστική εκτέλεση του κώδικα θα μπορούσε να μοιάζει με την εξής:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Βελτίωση με την προσθήκη φίλτρου και λίστας αγορών

Τώρα έχουμε μια λειτουργική εφαρμογή που μπορεί να δημιουργεί συνταγές και είναι ευέλικτη, καθώς βασίζεται στις εισόδους του χρήστη τόσο για τον αριθμό των συνταγών όσο και για τα υλικά που χρησιμοποιούνται.

Για να τη βελτιώσουμε περαιτέρω, θέλουμε να προσθέσουμε τα εξής:

- **Φιλτράρισμα υλικών**. Θέλουμε να μπορούμε να φιλτράρουμε υλικά που δεν μας αρέσουν ή στα οποία έχουμε αλλεργία. Για να το πετύχουμε, μπορούμε να επεξεργαστούμε την υπάρχουσα προτροπή μας και να προσθέσουμε στο τέλος της μια συνθήκη φίλτρου, όπως παρακάτω:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Παραπάνω, προσθέτουμε `{filter}` στο τέλος της προτροπής και λαμβάνουμε επίσης την τιμή του φίλτρου από τον χρήστη.

  Ένα παράδειγμα εισόδου κατά την εκτέλεση του προγράμματος μπορεί πλέον να μοιάζει με το εξής:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Όπως βλέπετε, όλες οι συνταγές που περιέχουν γάλα έχουν φιλτραριστεί. Αν όμως έχετε δυσανεξία στη λακτόζη, ίσως θελήσετε να φιλτράρετε και τις συνταγές που περιέχουν τυρί, επομένως πρέπει να είστε σαφείς.

- **Δημιουργία λίστας αγορών**. Θέλουμε να δημιουργήσουμε μια λίστα αγορών, λαμβάνοντας υπόψη όσα έχουμε ήδη στο σπίτι.

  Για αυτήν τη λειτουργικότητα, θα μπορούσαμε είτε να προσπαθήσουμε να λύσουμε τα πάντα με μία προτροπή είτε να το χωρίσουμε σε δύο προτροπές. Ας δοκιμάσουμε τη δεύτερη προσέγγιση. Προτείνουμε να προσθέσουμε μια επιπλέον προτροπή, αλλά για να λειτουργήσει αυτό, πρέπει να προσθέσουμε το αποτέλεσμα της προηγούμενης προτροπής ως περιεχόμενο στην επόμενη.

  Εντοπίστε στο τμήμα του κώδικα που εκτυπώνει το αποτέλεσμα της πρώτης προτροπής και προσθέστε από κάτω τον ακόλουθο κώδικα:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Σημειώστε τα εξής:

  1. Δημιουργούμε ένα νέο prompt προσθέτοντας το αποτέλεσμα από το πρώτο prompt στο νέο prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Κάνουμε ένα νέο αίτημα, λαμβάνοντας όμως υπόψη και τον αριθμό των token που ζητήσαμε στο πρώτο prompt, οπότε αυτή τη φορά λέμε `max_output_tokens` είναι 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Δοκιμάζοντας αυτόν τον κώδικα, φτάνουμε τώρα στην ακόλουθη έξοδο:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Βελτιώστε τη ρύθμισή σας

Μέχρι στιγμής έχουμε κώδικα που λειτουργεί, αλλά υπάρχουν ορισμένες προσαρμογές που πρέπει να κάνουμε για να βελτιώσουμε ακόμη περισσότερο τα πράγματα. Μερικά από όσα πρέπει να κάνουμε είναι:

- **Διαχωρίστε τα μυστικά από τον κώδικα**, όπως το κλειδί API. Τα μυστικά δεν ανήκουν στον κώδικα και πρέπει να αποθηκεύονται σε ασφαλή τοποθεσία. Για να διαχωρίσουμε τα μυστικά από τον κώδικα, μπορούμε να χρησιμοποιήσουμε μεταβλητές περιβάλλοντος και βιβλιοθήκες όπως τη `python-dotenv` για να τα φορτώσουμε από ένα αρχείο. Δείτε πώς θα φαινόταν αυτό στον κώδικα:

  1. Δημιουργήστε ένα αρχείο `.env` με το ακόλουθο περιεχόμενο:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Σημείωση: για το Azure OpenAI στο Microsoft Foundry, πρέπει να ορίσετε τις ακόλουθες μεταβλητές περιβάλλοντος:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Στον κώδικα, θα φορτώνατε τις μεταβλητές περιβάλλοντος ως εξής:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Μια σημείωση για το μήκος των token**. Πρέπει να λάβουμε υπόψη πόσα token χρειάζεται να δημιουργήσουμε το κείμενο που θέλουμε. Τα token κοστίζουν χρήματα, επομένως, όπου είναι δυνατό, πρέπει να προσπαθούμε να χρησιμοποιούμε όσο το δυνατόν λιγότερα token. Για παράδειγμα, μπορούμε να διατυπώσουμε το prompt έτσι ώστε να χρησιμοποιούμε λιγότερα token;

  Για να αλλάξετε τα token που χρησιμοποιούνται, μπορείτε να χρησιμοποιήσετε την παράμετρο `max_output_tokens` . Για παράδειγμα, αν θέλετε να χρησιμοποιήσετε 100 token, θα το κάνατε ως εξής:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Πειραματισμός με τη θερμοκρασία**. Δεν έχουμε αναφέρει μέχρι τώρα τη θερμοκρασία, αλλά αποτελεί σημαντικό παράγοντα για τον τρόπο με τον οποίο λειτουργεί το πρόγραμμά μας. Όσο υψηλότερη είναι η τιμή της θερμοκρασίας, τόσο πιο τυχαία θα είναι η έξοδος. Αντίθετα, όσο χαμηλότερη είναι η τιμή της θερμοκρασίας, τόσο πιο προβλέψιμη θα είναι η έξοδος. Σκεφτείτε αν θέλετε ή όχι ποικιλία στην έξοδό σας.

  Για να αλλάξετε τη θερμοκρασία, μπορείτε να χρησιμοποιήσετε την παράμετρο `temperature` . Για παράδειγμα, αν θέλετε να χρησιμοποιήσετε θερμοκρασία 0.5, θα το κάνατε ως εξής:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Σημείωση: όσο πιο κοντά στο 1.0, τόσο μεγαλύτερη η ποικιλία στην έξοδο.

- **Η δειγματοληψία εξαρτάται από το μοντέλο και τη ρύθμιση συλλογισμού**. Αυτά τα παραδείγματα χρησιμοποιούν `gpt-6-luna` με απενεργοποιημένο τον συλλογισμό. Τα σημειωματάρια `githubmodels-*` θερμοκρασίας και το δείγμα JavaScript χρησιμοποιούν το Chat Completions, επομένως ορίζουν `reasoning_effort="none"` και `max_completion_tokens` αντίστοιχα. Διατηρήστε αυτή τη ρύθμιση όταν συγκρίνετε θερμοκρασίες. Τα παλαιότερα `gpt-5-mini` δείγματα δεν υποστήριζαν αυτούς τους ελέγχους δειγματοληψίας, ενώ η προηγούμενη επιλογή φιλοξενούμενου Llama αποσύρεται πριν από την καταληκτική ημερομηνία της αξιολόγησής μας. Για ένα μοντέλο που εκτελείται με ενεργοποιημένο τον συλλογισμό, χρησιμοποιήστε:
  - **Σχεδιασμός prompt** - σαφείς οδηγίες, παραδείγματα και δομημένη έξοδο (δείτε το μάθημα [04 - Σχεδιασμός prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) εκτελούν τη λειτουργία που παλαιότερα επιτελούσαν οι παράμετροι δειγματοληψίας.
  - **Έλεγχοι συλλογισμού** - παράμετροι όπως η προσπάθεια συλλογισμού/και η λεπτομέρεια ανταλλάσσουν το βάθος του συλλογισμού με τον χρόνο απόκρισης και το κόστος.

  Δείτε τις οδηγίες για τις παραμέτρους του [GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) και την [υποστήριξη συλλογισμού στο Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) πριν αλλάξετε μοντέλα. Ένα μοντέλο με δυνατότητα συλλογισμού δεν δέχεται αυτόματα ελέγχους δειγματοληψίας. Ένα μικρό όριο token περιλαμβάνει επίσης token συλλογισμού, επομένως σε αυτές τις σύντομες ασκήσεις απενεργοποιείται ο συλλογισμός ώστε να υπάρχει χώρος για ορατή έξοδο.

## Εργασία

Για αυτή την εργασία, μπορείτε να επιλέξετε τι θα δημιουργήσετε.

Ακολουθούν μερικές προτάσεις:

- Προσαρμόστε την εφαρμογή δημιουργίας συνταγών για να τη βελτιώσετε ακόμη περισσότερο. Παίξτε με τις τιμές θερμοκρασίας και τα prompt για να δείτε τι μπορείτε να πετύχετε.
- Δημιουργήστε έναν «βοηθό μελέτης». Αυτή η εφαρμογή θα πρέπει να μπορεί να απαντά σε ερωτήσεις για ένα θέμα, όπως για παράδειγμα την Python. Θα μπορούσατε να έχετε prompt όπως «Τι είναι το τάδε θέμα στην Python;» ή ένα prompt που να λέει «Δείξε μου κώδικα για το τάδε θέμα» κ.λπ.
- Bot ιστορίας: ζωντανέψτε την ιστορία, δίνοντας εντολή στο bot να υποδυθεί έναν συγκεκριμένο ιστορικό χαρακτήρα και κάνοντάς του ερωτήσεις για τη ζωή και την εποχή του.

## Λύση

### Βοηθός μελέτης

Παρακάτω θα βρείτε ένα αρχικό prompt. Δείτε πώς μπορείτε να το χρησιμοποιήσετε και να το προσαρμόσετε σύμφωνα με τις προτιμήσεις σας.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot ιστορίας

Ακολουθούν μερικά prompt που θα μπορούσατε να χρησιμοποιήσετε:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Έλεγχος γνώσεων

Τι κάνει η έννοια της θερμοκρασίας;

1. Ελέγχει πόσο τυχαία είναι η έξοδος.
1. Ελέγχει το μέγεθος της απάντησης.
1. Ελέγχει πόσα token χρησιμοποιούνται.

## 🚀 Πρόκληση

Καθώς εργάζεστε στην εργασία, δοκιμάστε διαφορετικές τιμές θερμοκρασίας: 0, 0.5 και 1. Να θυμάστε ότι το 0 δίνει τη μικρότερη ποικιλία, ενώ το 1 τη μεγαλύτερη. Ποια τιμή λειτουργεί καλύτερα για την εφαρμογή σας;

## Εξαιρετική δουλειά! Συνεχίστε τη μάθησή σας

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη συλλογή μας [Μάθηση για τη Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να εμπλουτίζετε τις γνώσεις σας σχετικά με τη Generative AI!

Μεταβείτε στο μάθημα 7, όπου θα δούμε πώς να [δημιουργείτε εφαρμογές συνομιλίας](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->