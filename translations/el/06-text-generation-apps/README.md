# Δημιουργία εφαρμογών δημιουργίας κειμένου

[![Δημιουργία εφαρμογών δημιουργίας κειμένου](../../../translated_images/el/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Κάντε κλικ στην παραπάνω εικόνα για να δείτε το βίντεο αυτού του μαθήματος)_

Μέχρι τώρα, σε αυτό το πρόγραμμα σπουδών, έχετε δει ότι υπάρχουν βασικές έννοιες, όπως οι προτροπές, καθώς και ένας ολόκληρος κλάδος που ονομάζεται «μηχανική προτροπών». Πολλά εργαλεία με τα οποία μπορείτε να αλληλεπιδράσετε, όπως το ChatGPT, το Office 365, το Microsoft Power Platform και άλλα, υποστηρίζουν τη χρήση προτροπών για την επίτευξη κάποιου σκοπού.

Για να προσθέσετε μια τέτοια εμπειρία σε μια εφαρμογή, πρέπει να κατανοήσετε έννοιες όπως οι προτροπές και οι συμπληρώσεις, καθώς και να επιλέξετε μια βιβλιοθήκη για να εργαστείτε. Αυτό ακριβώς θα μάθετε σε αυτό το κεφάλαιο.

## Εισαγωγή

Σε αυτό το κεφάλαιο, θα:

- Μάθετε για τη βιβλιοθήκη openai και τις βασικές έννοιές της.
- Δημιουργήσετε μια εφαρμογή δημιουργίας κειμένου χρησιμοποιώντας το openai.
- Κατανοήσετε πώς να χρησιμοποιείτε έννοιες όπως η προτροπή, η θερμοκρασία και τα διακριτικά για να δημιουργήσετε μια εφαρμογή δημιουργίας κειμένου.

## Στόχοι μάθησης

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγείτε τι είναι μια εφαρμογή δημιουργίας κειμένου.
- Δημιουργείτε μια εφαρμογή δημιουργίας κειμένου χρησιμοποιώντας το openai.
- Διαμορφώνετε την εφαρμογή σας ώστε να χρησιμοποιεί περισσότερα ή λιγότερα διακριτικά και να αλλάζει επίσης τη θερμοκρασία, για ποικίλα αποτελέσματα.

## Τι είναι μια εφαρμογή δημιουργίας κειμένου;

Συνήθως, όταν δημιουργείτε μια εφαρμογή, αυτή διαθέτει κάποιο είδος διεπαφής, όπως οι παρακάτω:

- Βασισμένη σε εντολές. Οι εφαρμογές κονσόλας είναι τυπικές εφαρμογές στις οποίες πληκτρολογείτε μια εντολή και αυτή εκτελεί μια εργασία. Για παράδειγμα, η `git` είναι μια εφαρμογή βασισμένη σε εντολές.
- Διεπαφή χρήστη (UI). Ορισμένες εφαρμογές έχουν γραφικές διεπαφές χρήστη (GUI), όπου κάνετε κλικ σε κουμπιά, εισάγετε κείμενο, επιλέγετε επιλογές και άλλα.

### Οι εφαρμογές κονσόλας και οι εφαρμογές UI έχουν περιορισμούς

Συγκρίνετέ την με μια εφαρμογή βασισμένη σε εντολές, όπου πληκτρολογείτε μια εντολή:

- **Έχει περιορισμούς**. Δεν μπορείτε απλώς να πληκτρολογήσετε οποιαδήποτε εντολή, παρά μόνο αυτές που υποστηρίζει η εφαρμογή.
- **Ειδική για τη γλώσσα**. Ορισμένες εφαρμογές υποστηρίζουν πολλές γλώσσες, αλλά από προεπιλογή η εφαρμογή είναι σχεδιασμένη για μια συγκεκριμένη γλώσσα, ακόμη κι αν μπορείτε να προσθέσετε υποστήριξη για περισσότερες γλώσσες.

### Πλεονεκτήματα των εφαρμογών δημιουργίας κειμένου

Τι διαφορετικό έχει, λοιπόν, μια εφαρμογή δημιουργίας κειμένου;

Σε μια εφαρμογή δημιουργίας κειμένου, έχετε μεγαλύτερη ευελιξία και δεν περιορίζεστε σε ένα σύνολο εντολών ή σε μια συγκεκριμένη γλώσσα εισόδου. Αντίθετα, μπορείτε να χρησιμοποιήσετε φυσική γλώσσα για να αλληλεπιδράσετε με την εφαρμογή. Ένα ακόμη πλεονέκτημα είναι ότι αλληλεπιδράτε ήδη με μια πηγή δεδομένων που έχει εκπαιδευτεί σε ένα τεράστιο σώμα πληροφοριών, ενώ μια παραδοσιακή εφαρμογή μπορεί να περιορίζεται στα δεδομένα μιας βάσης δεδομένων.

### Τι μπορώ να δημιουργήσω με μια εφαρμογή δημιουργίας κειμένου;

Υπάρχουν πολλά πράγματα που μπορείτε να δημιουργήσετε. Για παράδειγμα:

- **Ένα chatbot**. Ένα chatbot που απαντά σε ερωτήσεις σχετικά με θέματα όπως η εταιρεία σας και τα προϊόντα της θα μπορούσε να είναι μια καλή επιλογή.
- **Βοηθός**. Τα LLM είναι εξαιρετικά σε εργασίες όπως η σύνοψη κειμένου, η εξαγωγή συμπερασμάτων από κείμενο, η δημιουργία κειμένων όπως βιογραφικά και άλλα.
- **Βοηθός κώδικα**. Ανάλογα με το γλωσσικό μοντέλο που χρησιμοποιείτε, μπορείτε να δημιουργήσετε έναν βοηθό κώδικα που σας βοηθά να γράφετε κώδικα. Για παράδειγμα, μπορείτε να χρησιμοποιήσετε ένα προϊόν όπως το GitHub Copilot, καθώς και το ChatGPT, για να σας βοηθήσει να γράψετε κώδικα.

## Πώς μπορώ να ξεκινήσω;

Θα χρειαστεί να βρείτε έναν τρόπο ενσωμάτωσης με ένα LLM, κάτι που συνήθως περιλαμβάνει τις δύο ακόλουθες προσεγγίσεις:

- Χρησιμοποιήστε ένα API. Εδώ δημιουργείτε αιτήματα ιστού με την προτροπή σας και λαμβάνετε πίσω το κείμενο που δημιουργήθηκε.
- Χρησιμοποιήστε μια βιβλιοθήκη. Οι βιβλιοθήκες βοηθούν στην ενθυλάκωση των κλήσεων API και διευκολύνουν τη χρήση τους.

## Βιβλιοθήκες/SDK

Υπάρχουν μερικές γνωστές βιβλιοθήκες για εργασία με LLM, όπως:

- **openai**, αυτή η βιβλιοθήκη διευκολύνει τη σύνδεση με το μοντέλο σας και την αποστολή προτροπών.

Έπειτα, υπάρχουν βιβλιοθήκες που λειτουργούν σε υψηλότερο επίπεδο, όπως:

- **Langchain**. Το Langchain είναι ευρέως γνωστό και υποστηρίζει την Python.
- **Semantic Kernel**. Το Semantic Kernel είναι μια βιβλιοθήκη της Microsoft που υποστηρίζει τις γλώσσες C#, Python και Java.

## Η πρώτη εφαρμογή με το openai

Ας δούμε πώς μπορούμε να δημιουργήσουμε την πρώτη μας εφαρμογή, ποιες βιβλιοθήκες χρειαζόμαστε, πόση δουλειά απαιτείται και ούτω καθεξής.

### Εγκατάσταση του openai

Υπάρχουν πολλές βιβλιοθήκες για αλληλεπίδραση με το OpenAI ή το Azure OpenAI. Μπορούν επίσης να χρησιμοποιηθούν πολλές γλώσσες προγραμματισμού, όπως C#, Python, JavaScript, Java και άλλες. Επιλέξαμε να χρησιμοποιήσουμε τη βιβλιοθήκη Python `openai`, οπότε θα χρησιμοποιήσουμε το `pip` για να την εγκαταστήσουμε.

```bash
pip install openai
```

### Δημιουργία πόρου

Πρέπει να εκτελέσετε τα ακόλουθα βήματα:

- Δημιουργήστε έναν λογαριασμό στο Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Αποκτήστε πρόσβαση στο Azure OpenAI. Μεταβείτε στη διεύθυνση [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) και ζητήστε πρόσβαση.

  > [!NOTE]
  > Κατά τη στιγμή της σύνταξης, πρέπει να υποβάλετε αίτηση για πρόσβαση στο Azure OpenAI.

- Εγκαταστήστε την Python <https://www.python.org/>
- Δημιουργήστε έναν πόρο Azure OpenAI Service. Δείτε αυτόν τον οδηγό για το πώς να [δημιουργήσετε έναν πόρο](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Εύρεση κλειδιού API και τελικού σημείου

Σε αυτό το σημείο, πρέπει να υποδείξετε στη βιβλιοθήκη `openai` ποιο κλειδί API να χρησιμοποιήσει. Για να βρείτε το κλειδί API, μεταβείτε στην ενότητα "Keys and Endpoint" του πόρου σας Azure OpenAI και αντιγράψτε την τιμή "Key 1".

![Παράθυρο πόρου Keys and Endpoint στην πύλη Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Τώρα που αντιγράψατε αυτές τις πληροφορίες, ας δώσουμε στις βιβλιοθήκες οδηγίες να τις χρησιμοποιήσουν.

> [!NOTE]
> Καλό είναι να διαχωρίζετε το κλειδί API από τον κώδικά σας. Μπορείτε να το κάνετε χρησιμοποιώντας μεταβλητές περιβάλλοντος.
>
> - Ορίστε τη μεταβλητή περιβάλλοντος `OPENAI_API_KEY` στο κλειδί API σας.
>   `export OPENAI_API_KEY='sk-...'`

### Ρύθμιση παραμέτρων του Azure

Αν χρησιμοποιείτε το Azure OpenAI (που αποτελεί πλέον μέρος του Microsoft Foundry), δείτε πώς μπορείτε να ρυθμίσετε τις παραμέτρους. Χρησιμοποιούμε τον τυπικό πελάτη `OpenAI`, ο οποίος δείχνει στο τελικό σημείο Azure OpenAI `/openai/v1/`, λειτουργεί με το Responses API και δεν χρειάζεται `api_version`:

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
- `base_url`, αυτό είναι το τελικό σημείο του πόρου σας στο Foundry με προσθήκη του `/openai/v1/`. Το σταθερό τελικό σημείο v1 λειτουργεί τόσο με το OpenAI όσο και με το Azure OpenAI χωρίς διαχείριση `api_version`.

> [!NOTE] > Το `os.environ` διαβάζει μεταβλητές περιβάλλοντος. Μπορείτε να το χρησιμοποιήσετε για να διαβάσετε μεταβλητές περιβάλλοντος όπως οι `AZURE_OPENAI_API_KEY` και `AZURE_OPENAI_ENDPOINT`. Ορίστε αυτές τις μεταβλητές περιβάλλοντος στο τερματικό σας ή χρησιμοποιώντας μια βιβλιοθήκη όπως το `dotenv`.

## Δημιουργία κειμένου

Ο τρόπος δημιουργίας κειμένου είναι η χρήση του Responses API μέσω της μεθόδου `responses.create`. Ακολουθεί ένα παράδειγμα:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Στον παραπάνω κώδικα, δημιουργούμε μια απόκριση και περνάμε το μοντέλο που θέλουμε να χρησιμοποιήσουμε και την προτροπή. Στη συνέχεια, εκτυπώνουμε το κείμενο που δημιουργήθηκε μέσω του `response.output_text`.

### Συνομιλίες πολλαπλών γύρων

Το Responses API είναι κατάλληλο τόσο για τη δημιουργία κειμένου ενός γύρου όσο και για chatbot πολλαπλών γύρων — παρέχετε μια λίστα μηνυμάτων στο `input` για να σχηματίσετε μια συνομιλία:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Θα μάθετε περισσότερα για αυτήν τη λειτουργία σε επόμενο κεφάλαιο.

## Άσκηση - η πρώτη σας εφαρμογή δημιουργίας κειμένου

Τώρα που μάθαμε πώς να ρυθμίζουμε και να διαμορφώνουμε το openai, ήρθε η ώρα να δημιουργήσετε την πρώτη σας εφαρμογή δημιουργίας κειμένου. Για να δημιουργήσετε την εφαρμογή σας, ακολουθήστε τα εξής βήματα:

1. Δημιουργήστε ένα εικονικό περιβάλλον και εγκαταστήστε το openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Αν χρησιμοποιείτε Windows, πληκτρολογήστε `venv\Scripts\activate` αντί για `source venv/bin/activate`.

   > [!NOTE]
   > Βρείτε το κλειδί Azure OpenAI μεταβαίνοντας στη διεύθυνση [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) και αναζητήστε το `Open AI`, επιλέξτε το `Open AI resource`, έπειτα επιλέξτε το `Keys and Endpoint` και αντιγράψτε την τιμή `Key 1`.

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
   > Αν χρησιμοποιείτε το απλό OpenAI (όχι το Azure), χρησιμοποιήστε το `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (χωρίς `base_url`) και περάστε ένα όνομα μοντέλου όπως το `gpt-5-mini` αντί για ένα όνομα ανάπτυξης.

   Θα πρέπει να δείτε ένα αποτέλεσμα όπως το ακόλουθο:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Διαφορετικοί τύποι προτροπών για διαφορετικούς σκοπούς

Τώρα είδατε πώς να δημιουργείτε κείμενο χρησιμοποιώντας μια προτροπή. Έχετε πλέον ένα πρόγραμμα που λειτουργεί και το οποίο μπορείτε να τροποποιήσετε και να αλλάξετε, ώστε να δημιουργεί διαφορετικούς τύπους κειμένου.

Οι προτροπές μπορούν να χρησιμοποιηθούν για κάθε είδους εργασία. Για παράδειγμα:

- **Δημιουργία ενός τύπου κειμένου**. Για παράδειγμα, μπορείτε να δημιουργήσετε ένα ποίημα, ερωτήσεις για ένα κουίζ κ.λπ.
- **Αναζήτηση πληροφοριών**. Μπορείτε να χρησιμοποιήσετε προτροπές για να αναζητήσετε πληροφορίες, όπως στο ακόλουθο παράδειγμα: «Τι σημαίνει CORS στην ανάπτυξη ιστού;».
- **Δημιουργία κώδικα**. Μπορείτε να χρησιμοποιήσετε προτροπές για να δημιουργήσετε κώδικα, για παράδειγμα, για να αναπτύξετε μια κανονική έκφραση που χρησιμοποιείται για την επικύρωση διευθύνσεων email ή, γιατί όχι, για να δημιουργήσετε ένα ολόκληρο πρόγραμμα, όπως μια εφαρμογή ιστού;

## Μια πιο πρακτική περίπτωση χρήσης: δημιουργία συνταγών

Φανταστείτε ότι έχετε υλικά στο σπίτι και θέλετε να μαγειρέψετε κάτι. Γι' αυτό χρειάζεστε μια συνταγή. Ένας τρόπος για να βρείτε συνταγές είναι να χρησιμοποιήσετε μια μηχανή αναζήτησης ή μπορείτε να χρησιμοποιήσετε ένα LLM.

Θα μπορούσατε να γράψετε μια προτροπή όπως η εξής:

> «Δείξε μου 5 συνταγές για ένα πιάτο με τα ακόλουθα υλικά: κοτόπουλο, πατάτες και καρότα. Για κάθε συνταγή, παράθεσε όλα τα υλικά που χρησιμοποιούνται»

Με βάση την παραπάνω προτροπή, μπορεί να λάβετε μια απάντηση παρόμοια με την εξής:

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

Αυτό το αποτέλεσμα είναι εξαιρετικό, ξέρω τι να μαγειρέψω. Σε αυτό το σημείο, οι χρήσιμες βελτιώσεις θα μπορούσαν να είναι:

- Να εξαιρούνται υλικά που δεν μου αρέσουν ή στα οποία είμαι αλλεργικός/ή.
- Να δημιουργείται μια λίστα αγορών, σε περίπτωση που δεν έχω όλα τα υλικά στο σπίτι.

Για τις παραπάνω περιπτώσεις, ας προσθέσουμε μια επιπλέον προτροπή:

> «Παρακαλώ αφαιρέστε τις συνταγές με σκόρδο, καθώς έχω αλλεργία, και αντικαταστήστε το με κάτι άλλο. Επίσης, δημιουργήστε μια λίστα αγορών για τις συνταγές, λαμβάνοντας υπόψη ότι έχω ήδη κοτόπουλο, πατάτες και καρότα στο σπίτι.»

Τώρα έχετε ένα νέο αποτέλεσμα, συγκεκριμένα:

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

## Άσκηση - δημιουργήστε μια εφαρμογή δημιουργίας συνταγών

Τώρα που εξετάσαμε ένα σενάριο, ας γράψουμε κώδικα που να αντιστοιχεί στο σενάριο που παρουσιάστηκε. Για να το κάνετε αυτό, ακολουθήστε τα εξής βήματα:

1. Χρησιμοποιήστε το υπάρχον αρχείο _app.py_ ως αφετηρία
1. Εντοπίστε τη μεταβλητή `prompt` και αλλάξτε τον κώδικά της ως εξής:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Αν εκτελέσετε τώρα τον κώδικα, θα πρέπει να δείτε ένα αποτέλεσμα παρόμοιο με το εξής:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ΣΗΜΕΙΩΣΗ, το LLM σας είναι μη ντετερμινιστικό, επομένως μπορεί να λαμβάνετε διαφορετικά αποτελέσματα κάθε φορά που εκτελείτε το πρόγραμμα.

   Ωραία, ας δούμε πώς μπορούμε να βελτιώσουμε τα πράγματα. Για να το πετύχουμε, θέλουμε να διασφαλίσουμε ότι ο κώδικας είναι ευέλικτος, ώστε να μπορούν να τροποποιούνται και να αλλάζουν τα υλικά και ο αριθμός των συνταγών.

1. Ας αλλάξουμε τον κώδικα με τον ακόλουθο τρόπο:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Αν εκτελέσουμε τον κώδικα για δοκιμή, το αποτέλεσμα θα μπορούσε να είναι το εξής:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Βελτίωση με προσθήκη φίλτρου και λίστας αγορών

Τώρα έχουμε μια εφαρμογή που λειτουργεί και μπορεί να δημιουργεί συνταγές, ενώ είναι ευέλικτη, καθώς βασίζεται στις εισόδους του χρήστη, τόσο ως προς τον αριθμό των συνταγών όσο και ως προς τα υλικά που χρησιμοποιούνται.

Για να τη βελτιώσουμε περαιτέρω, θέλουμε να προσθέσουμε τα εξής:

- **Εξαίρεση υλικών**. Θέλουμε να μπορούμε να εξαιρούμε υλικά που δεν μας αρέσουν ή στα οποία είμαστε αλλεργικοί. Για να κάνουμε αυτήν την αλλαγή, μπορούμε να επεξεργαστούμε την υπάρχουσα προτροπή μας και να προσθέσουμε στο τέλος της μια συνθήκη φίλτρου, ως εξής:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Παραπάνω, προσθέτουμε το `{filter}` στο τέλος της προτροπής και καταγράφουμε επίσης την τιμή φίλτρου από τον χρήστη.

  Ένα παράδειγμα εισόδου κατά την εκτέλεση του προγράμματος θα μπορούσε τώρα να είναι το εξής:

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

  Όπως βλέπετε, όλες οι συνταγές που περιέχουν γάλα έχουν εξαιρεθεί. Ωστόσο, αν έχετε δυσανεξία στη λακτόζη, ίσως θελήσετε να εξαιρέσετε και τις συνταγές που περιέχουν τυρί, επομένως πρέπει να είστε σαφείς.

- **Δημιουργία λίστας αγορών**. Θέλουμε να δημιουργήσουμε μια λίστα αγορών, λαμβάνοντας υπόψη όσα έχουμε ήδη στο σπίτι.

  Για αυτήν τη λειτουργία, θα μπορούσαμε είτε να προσπαθήσουμε να λύσουμε τα πάντα με μία προτροπή είτε να χωρίσουμε τη διαδικασία σε δύο προτροπές. Ας δοκιμάσουμε τη δεύτερη προσέγγιση. Εδώ προτείνουμε να προσθέσουμε μια επιπλέον προτροπή, αλλά για να λειτουργήσει αυτό, πρέπει να προσθέσουμε το αποτέλεσμα της προηγούμενης προτροπής ως περιεχόμενο στην επόμενη.

  Εντοπίστε το σημείο στον κώδικα που εμφανίζει το αποτέλεσμα της πρώτης προτροπής και προσθέστε από κάτω τον ακόλουθο κώδικα:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Σημειώστε τα εξής:

  1. Δημιουργούμε μια νέα προτροπή προσθέτοντας το αποτέλεσμα της πρώτης προτροπής στη νέα προτροπή:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Κάνουμε ένα νέο αίτημα, λαμβάνοντας όμως υπόψη τον αριθμό των διακριτικών που ζητήσαμε στην πρώτη προτροπή, οπότε αυτήν τη φορά ορίζουμε το `max_output_tokens` σε 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Δοκιμάζοντας αυτόν τον κώδικα, καταλήγουμε τώρα στο ακόλουθο αποτέλεσμα:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Βελτίωση της ρύθμισής σας

Όσα έχουμε μέχρι στιγμής είναι κώδικας που λειτουργεί, αλλά υπάρχουν κάποιες προσαρμογές που πρέπει να κάνουμε για να βελτιώσουμε περαιτέρω τα πράγματα. Μερικά πράγματα που πρέπει να κάνουμε είναι:

- **Διαχωρίστε τα μυστικά από τον κώδικα**, όπως το κλειδί API. Τα μυστικά δεν ανήκουν στον κώδικα και πρέπει να αποθηκεύονται σε ασφαλή τοποθεσία. Για να διαχωρίσουμε τα μυστικά από τον κώδικα, μπορούμε να χρησιμοποιήσουμε μεταβλητές περιβάλλοντος και βιβλιοθήκες όπως η `python-dotenv` για να τα φορτώσουμε από ένα αρχείο. Έτσι θα έμοιαζε αυτό στον κώδικα:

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

- **Μια σημείωση για το μήκος των token**. Πρέπει να σκεφτούμε πόσα token χρειαζόμαστε για να δημιουργήσουμε το κείμενο που θέλουμε. Τα token κοστίζουν χρήματα, επομένως, όπου είναι δυνατόν, πρέπει να προσπαθούμε να χρησιμοποιούμε όσο το δυνατόν λιγότερα. Για παράδειγμα, μπορούμε να διατυπώσουμε την προτροπή έτσι ώστε να χρησιμοποιήσουμε λιγότερα token;

  Για να αλλάξετε τα token που χρησιμοποιούνται, μπορείτε να χρησιμοποιήσετε την παράμετρο `max_output_tokens`. Για παράδειγμα, αν θέλετε να χρησιμοποιήσετε 100 token, θα γράφατε:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Πειραματιστείτε με τη θερμοκρασία**. Δεν έχουμε αναφέρει μέχρι στιγμής τη θερμοκρασία, αλλά αποτελεί σημαντικό παράγοντα για τη λειτουργία του προγράμματός μας. Όσο υψηλότερη είναι η τιμή της θερμοκρασίας, τόσο πιο τυχαία θα είναι η έξοδος. Αντίθετα, όσο χαμηλότερη είναι η τιμή της θερμοκρασίας, τόσο πιο προβλέψιμη θα είναι η έξοδος. Σκεφτείτε αν θέλετε η έξοδός σας να παρουσιάζει ποικιλία ή όχι.

  Για να αλλάξετε τη θερμοκρασία, μπορείτε να χρησιμοποιήσετε την παράμετρο `temperature`. Για παράδειγμα, αν θέλετε να χρησιμοποιήσετε θερμοκρασία 0.5, θα γράφατε:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Σημείωση: όσο πιο κοντά στο 1.0, τόσο μεγαλύτερη ποικιλία θα έχει η έξοδος.

- **Τα μοντέλα συλλογισμού δεν χρησιμοποιούν το `temperature`**. Αυτή είναι μια σημαντική αλλαγή του 2026. Τα τρέχοντα μοντέλα στο Microsoft Foundry που δεν έχουν αποσυρθεί είναι **μοντέλα συλλογισμού** (η οικογένεια GPT-5 και η σειρά o) - και **δεν υποστηρίζουν τα `temperature` ή `top_p`** (ούτε το `max_tokens`· χρησιμοποιήστε το `max_output_tokens`). Αν στείλετε το `temperature` στο `gpt-5-mini`, θα λάβετε σφάλμα «η παράμετρος δεν υποστηρίζεται». Επομένως, για να δοκιμάσετε το παραπάνω παράδειγμα θερμοκρασίας, χρησιμοποιήστε ένα μοντέλο που εξακολουθεί να υποστηρίζει ελέγχους δειγματοληψίας - για παράδειγμα, ένα ανοιχτό μοντέλο **Llama**, όπως το `Llama-3.3-70B-Instruct` από τον [κατάλογο μοντέλων του Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), μέσω του τελικού σημείου Foundry Models / Azure AI Inference (με τον ίδιο τρόπο όπως στα δείγματα `githubmodels-*`). Για μοντέλα συλλογισμού όπως το GPT-5, κατευθύνετε διαφορετικά την έξοδο:
  - **Prompt engineering** - σαφείς οδηγίες, παραδείγματα και δομημένη έξοδος (δείτε το μάθημα [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) αναλαμβάνουν τη δουλειά που έκαναν παλαιότερα τα στοιχεία ελέγχου δειγματοληψίας.
  - **Έλεγχοι συλλογισμού** - παράμετροι όπως το επίπεδο προσπάθειας συλλογισμού και η λεπτομέρεια εξισορροπούν το βάθος του συλλογισμού με την καθυστέρηση και το κόστος.

  Με λίγα λόγια: τα `temperature`/`top_p` εξακολουθούν να είναι έγκυρα σε πολλά μοντέλα (Llama, Mistral, Phi και την οικογένεια GPT-4.x - αν και τα GPT-4.x αποσύρονται), αλλά η κατεύθυνση που ακολουθούμε για μοντέλα συλλογισμού όπως το GPT-5 είναι ο συνδυασμός prompt engineering και ελέγχων συλλογισμού.

## Εργασία

Για αυτήν την εργασία, μπορείτε να επιλέξετε τι θα δημιουργήσετε.

Ακολουθούν μερικές προτάσεις:

- Προσαρμόστε την εφαρμογή δημιουργίας συνταγών για να τη βελτιώσετε περαιτέρω. Παίξτε με τις τιμές της θερμοκρασίας και τις προτροπές για να δείτε τι μπορείτε να πετύχετε.
- Δημιουργήστε έναν «συνεργάτη μελέτης». Αυτή η εφαρμογή θα πρέπει να μπορεί να απαντά σε ερωτήσεις σχετικά με ένα θέμα, για παράδειγμα την Python. Θα μπορούσατε να έχετε προτροπές όπως «Τι είναι ένα συγκεκριμένο θέμα στην Python;» ή θα μπορούσατε να έχετε μια προτροπή που λέει «δείξε μου κώδικα για ένα συγκεκριμένο θέμα» κ.λπ.
- Μποτ ιστορίας: κάντε την ιστορία να ζωντανέψει, δίνοντας εντολή στο μποτ να υποδυθεί μια συγκεκριμένη ιστορική προσωπικότητα και κάνοντάς του ερωτήσεις για τη ζωή και την εποχή της.

## Λύση

### Συνεργάτης μελέτης

Παρακάτω θα βρείτε μια αρχική προτροπή. Δείτε πώς μπορείτε να τη χρησιμοποιήσετε και να την προσαρμόσετε στις προτιμήσεις σας.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Μποτ ιστορίας

Ακολουθούν μερικές προτροπές που θα μπορούσατε να χρησιμοποιήσετε:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Έλεγχος γνώσεων

Τι κάνει η έννοια της θερμοκρασίας;

1. Ελέγχει πόσο τυχαία είναι η έξοδος.
1. Ελέγχει πόσο μεγάλη είναι η απάντηση.
1. Ελέγχει πόσα token χρησιμοποιούνται.

## 🚀 Πρόκληση

Όταν εργάζεστε στην εργασία, δοκιμάστε να αλλάξετε τη θερμοκρασία: ορίστε την σε 0, 0.5 και 1. Να θυμάστε ότι το 0 έχει τη μικρότερη ποικιλία και το 1 τη μεγαλύτερη. Ποια τιμή λειτουργεί καλύτερα για την εφαρμογή σας;

## Εξαιρετική δουλειά! Συνεχίστε τη μάθησή σας

Αφού ολοκληρώσετε αυτό το μάθημα, επισκεφτείτε τη [συλλογή εκμάθησης Γενετικής ΤΝ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να διευρύνετε τις γνώσεις σας στη Γενετική ΤΝ!

Μεταβείτε στο Μάθημα 7, όπου θα δούμε πώς να [δημιουργήσετε εφαρμογές συνομιλίας](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->