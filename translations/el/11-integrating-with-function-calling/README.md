# Ενσωμάτωση με κλήση συναρτήσεων

[![Ενσωμάτωση με κλήση συναρτήσεων](../../../translated_images/el/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Έχετε μάθει αρκετά μέχρι στιγμής στα προηγούμενα μαθήματα. Ωστόσο, μπορούμε να προχωρήσουμε ακόμη περισσότερο. Ορισμένα ζητήματα που μπορούμε να αντιμετωπίσουμε είναι το πώς μπορούμε να έχουμε μια πιο συνεπή μορφή απόκρισης, ώστε να διευκολύνουμε την επεξεργασία της απόκρισης στη συνέχεια. Επίσης, ίσως θέλουμε να προσθέσουμε δεδομένα από άλλες πηγές, για να εμπλουτίσουμε περαιτέρω την εφαρμογή μας.

Τα προβλήματα που αναφέρθηκαν παραπάνω είναι αυτά που θα εξετάσει αυτό το κεφάλαιο.

## Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε:

- Εξηγήστε τι είναι η κλήση συναρτήσεων και ποιες είναι οι περιπτώσεις χρήσης της.
- Δημιουργία κλήσης συνάρτησης με χρήση του Azure OpenAI.
- Πώς να ενσωματώσετε μια κλήση συνάρτησης σε μια εφαρμογή.

## Στόχοι μάθησης

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγήσετε τον σκοπό της χρήσης κλήσης συναρτήσεων.
- Ρυθμίσετε μια κλήση συνάρτησης χρησιμοποιώντας την υπηρεσία Azure OpenAI.
- Σχεδιάσετε αποτελεσματικές κλήσεις συναρτήσεων για την περίπτωση χρήσης της εφαρμογής σας.

## Σενάριο: Βελτίωση του chatbot μας με συναρτήσεις

Σε αυτό το μάθημα, θέλουμε να δημιουργήσουμε μια λειτουργία για τη νεοφυή εκπαιδευτική επιχείρησή μας, η οποία θα επιτρέπει στους χρήστες να χρησιμοποιούν ένα chatbot για να βρίσκουν τεχνικά μαθήματα. Θα προτείνουμε μαθήματα που ταιριάζουν στο επίπεδο δεξιοτήτων, τον τρέχοντα ρόλο και το ενδιαφέρον τους για την τεχνολογία.

Για να ολοκληρώσουμε αυτό το σενάριο, θα χρησιμοποιήσουμε έναν συνδυασμό των εξής:

- `Azure OpenAI` για τη δημιουργία μιας εμπειρίας συνομιλίας για τον χρήστη.
- `Microsoft Learn Catalog API` για να βοηθήσουμε τους χρήστες να βρίσκουν μαθήματα με βάση το αίτημά τους.
- `Function Calling` για να λάβουμε το ερώτημα του χρήστη και να το στείλουμε σε μια συνάρτηση, ώστε να πραγματοποιηθεί το αίτημα API.

Για να ξεκινήσουμε, ας δούμε πρώτα γιατί θα θέλαμε να χρησιμοποιήσουμε κλήση συναρτήσεων:

## Γιατί να χρησιμοποιήσετε κλήση συναρτήσεων

Πριν από την κλήση συναρτήσεων, οι απαντήσεις ενός LLM ήταν μη δομημένες και ασυνεπείς. Οι προγραμματιστές έπρεπε να γράφουν σύνθετο κώδικα επικύρωσης, ώστε να είναι βέβαιοι ότι μπορούσαν να διαχειριστούν κάθε παραλλαγή μιας απάντησης. Οι χρήστες δεν μπορούσαν να λάβουν απαντήσεις σε ερωτήματα όπως «Ποιος είναι ο τρέχων καιρός στη Στοκχόλμη;». Αυτό συνέβαινε επειδή τα μοντέλα περιορίζονταν στα δεδομένα που υπήρχαν όταν εκπαιδεύτηκαν.

Η κλήση συναρτήσεων είναι μια δυνατότητα της υπηρεσίας Azure OpenAI που αντιμετωπίζει τους ακόλουθους περιορισμούς:

- **Συνεπής μορφή απόκρισης**. Αν μπορούμε να ελέγχουμε καλύτερα τη μορφή της απόκρισης, μπορούμε ευκολότερα να την ενσωματώνουμε στη συνέχεια σε άλλα συστήματα.
- **Εξωτερικά δεδομένα**. Δυνατότητα χρήσης δεδομένων από άλλες πηγές μιας εφαρμογής στο πλαίσιο μιας συνομιλίας.

## Παρουσίαση του προβλήματος μέσα από ένα σενάριο

> Σας προτείνουμε να χρησιμοποιήσετε το [συνοδευτικό notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) αν θέλετε να εκτελέσετε το παρακάτω σενάριο. Μπορείτε επίσης απλώς να συνεχίσετε την ανάγνωση, καθώς προσπαθούμε να παρουσιάσουμε ένα πρόβλημα που μπορούν να βοηθήσουν να αντιμετωπιστεί οι συναρτήσεις.

Ας δούμε το παράδειγμα που παρουσιάζει το πρόβλημα της μορφής απόκρισης:

Ας υποθέσουμε ότι θέλουμε να δημιουργήσουμε μια βάση δεδομένων με στοιχεία φοιτητών, ώστε να μπορούμε να τους προτείνουμε το κατάλληλο μάθημα. Παρακάτω έχουμε δύο περιγραφές φοιτητών με πολύ παρόμοια δεδομένα.

1. Δημιουργήστε μια σύνδεση με τον πόρο Azure OpenAI:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Παρακάτω υπάρχει κώδικας Python για τη ρύθμιση της σύνδεσής μας με το Azure OpenAI. Επειδή χρησιμοποιούμε το τελικό σημείο v1, χρειάζεται μόνο να ορίσουμε τα `api_key` και `base_url` (δεν `api_version` απαιτείται).

1. Δημιουργία δύο περιγραφών φοιτητών με χρήση μεταβλητών `student_1_description` και `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Θέλουμε να στείλουμε τις παραπάνω περιγραφές φοιτητών σε ένα LLM για να αναλύσει τα δεδομένα. Αυτά τα δεδομένα μπορούν αργότερα να χρησιμοποιηθούν στην εφαρμογή μας και να σταλούν σε ένα API ή να αποθηκευτούν σε μια βάση δεδομένων.

1. Ας δημιουργήσουμε δύο πανομοιότυπες προτροπές, στις οποίες θα δώσουμε οδηγίες στο LLM σχετικά με τις πληροφορίες που μας ενδιαφέρουν:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Οι παραπάνω προτροπές δίνουν οδηγίες στο LLM να εξαγάγει πληροφορίες και να επιστρέψει την απόκριση σε μορφή JSON.

1. Αφού ρυθμίσαμε τις προτροπές και τη σύνδεση με το Azure OpenAI, θα στείλουμε τώρα τις προτροπές στο LLM χρησιμοποιώντας `client.responses.create`. Αποθηκεύουμε την προτροπή στη `input` μεταβλητή και αντιστοιχίζουμε τον ρόλο στο `user`. Αυτό γίνεται για να προσομοιώσουμε την καταχώριση ενός μηνύματος από χρήστη σε ένα chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Τώρα μπορούμε να στείλουμε και τα δύο αιτήματα στο LLM και να εξετάσουμε την απόκριση που λαμβάνουμε, εντοπίζοντάς την ως εξής `openai_response1.output_text`.

1. Τέλος, μπορούμε να μετατρέψουμε την απόκριση σε μορφή JSON καλώντας το `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Απόκριση 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Απόκριση 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Παρόλο που οι προτροπές είναι ίδιες και οι περιγραφές παρόμοιες, βλέπουμε ότι οι τιμές της ιδιότητας `Grades` έχουν διαφορετική μορφοποίηση, καθώς μερικές φορές λαμβάνουμε τη μορφή `3.7` ή `3.7 GPA` για παράδειγμα.

   Αυτό συμβαίνει επειδή το LLM λαμβάνει μη δομημένα δεδομένα με τη μορφή γραπτής προτροπής και επιστρέφει επίσης μη δομημένα δεδομένα. Χρειαζόμαστε μια δομημένη μορφή, ώστε να γνωρίζουμε τι να περιμένουμε όταν αποθηκεύουμε ή χρησιμοποιούμε αυτά τα δεδομένα

Πώς μπορούμε, λοιπόν, να λύσουμε το πρόβλημα της μορφοποίησης; Με τη χρήση κλήσης συναρτήσεων μπορούμε να διασφαλίσουμε ότι θα λαμβάνουμε δομημένα δεδομένα. Όταν χρησιμοποιούμε κλήση συναρτήσεων, το LLM δεν καλεί ούτε εκτελεί στην πραγματικότητα συναρτήσεις. Αντίθετα, δημιουργούμε μια δομή που πρέπει να ακολουθεί το LLM στις απαντήσεις του. Στη συνέχεια, χρησιμοποιούμε αυτές τις δομημένες απαντήσεις για να γνωρίζουμε ποια συνάρτηση πρέπει να εκτελεστεί στις εφαρμογές μας.

![ροή συναρτήσεων](../../../translated_images/el/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Έπειτα μπορούμε να πάρουμε ό,τι επιστρέφει η συνάρτηση και να το στείλουμε πίσω στο LLM. Στη συνέχεια, το LLM θα απαντήσει σε φυσική γλώσσα στο ερώτημα του χρήστη.

## Περιπτώσεις χρήσης κλήσεων συναρτήσεων

Υπάρχουν πολλές διαφορετικές περιπτώσεις χρήσης στις οποίες οι κλήσεις συναρτήσεων μπορούν να βελτιώσουν την εφαρμογή σας, όπως:

- **Κλήση εξωτερικών εργαλείων**. Τα chatbot είναι εξαιρετικά στην παροχή απαντήσεων σε ερωτήσεις χρηστών. Με τη χρήση κλήσης συναρτήσεων, τα chatbot μπορούν να αξιοποιούν τα μηνύματα των χρηστών για να ολοκληρώνουν ορισμένες εργασίες. Για παράδειγμα, ένας φοιτητής μπορεί να ζητήσει από το chatbot: «Στείλε ένα μήνυμα ηλεκτρονικού ταχυδρομείου στον διδάσκοντά μου, λέγοντας ότι χρειάζομαι περισσότερη βοήθεια με αυτό το μάθημα». Αυτό μπορεί να προκαλέσει κλήση μιας συνάρτησης για `send_email(to: string, body: string)`

- **Δημιουργία ερωτημάτων API ή βάσης δεδομένων**. Οι χρήστες μπορούν να βρίσκουν πληροφορίες χρησιμοποιώντας φυσική γλώσσα, η οποία μετατρέπεται σε μορφοποιημένο ερώτημα ή αίτημα API. Ένα παράδειγμα θα μπορούσε να είναι ένας εκπαιδευτικός που ζητά «Ποιοι φοιτητές ολοκλήρωσαν την τελευταία εργασία;», κάτι που θα μπορούσε να καλέσει μια συνάρτηση με όνομα `get_completed(student_name: string, assignment: int, current_status: string)`

- **Δημιουργία δομημένων δεδομένων**. Οι χρήστες μπορούν να δώσουν ένα τμήμα κειμένου ή ένα CSV και να χρησιμοποιήσουν το LLM για να εξαγάγουν σημαντικές πληροφορίες από αυτό. Για παράδειγμα, ένας φοιτητής μπορεί να μετατρέψει ένα άρθρο της Wikipedia σχετικά με ειρηνευτικές συμφωνίες σε κάρτες μελέτης τεχνητής νοημοσύνης. Αυτό μπορεί να γίνει με τη χρήση μιας συνάρτησης που ονομάζεται `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Δημιουργία της πρώτης κλήσης συνάρτησης

Η διαδικασία δημιουργίας μιας κλήσης συνάρτησης περιλαμβάνει 3 κύρια βήματα:

1. **Κλήση του** Responses API με μια λίστα συναρτήσεων (εργαλείων) και ένα μήνυμα χρήστη.
2. **Ανάγνωση της** απόκρισης του μοντέλου για την εκτέλεση μιας ενέργειας, δηλαδή μιας συνάρτησης ή μιας κλήσης API.
3. **Πραγματοποίηση** μιας ακόμη κλήσης στο Responses API με την απόκριση της συνάρτησής σας, ώστε να χρησιμοποιηθούν αυτές οι πληροφορίες για τη δημιουργία απάντησης προς τον χρήστη.

![Ροή LLM](../../../translated_images/el/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Βήμα 1 - δημιουργία μηνυμάτων

Το πρώτο βήμα είναι να δημιουργήσουμε ένα μήνυμα χρήστη. Μπορεί να οριστεί δυναμικά λαμβάνοντας την τιμή μιας εισόδου κειμένου ή μπορείτε να ορίσετε εδώ μια τιμή. Αν αυτή είναι η πρώτη φορά που εργάζεστε με το Responses API, πρέπει να ορίσουμε το `role` και το `content` του μηνύματος.

Το `role` μπορεί να είναι είτε `system` (για τη δημιουργία κανόνων), `assistant` (για το μοντέλο) είτε `user` (για τον τελικό χρήστη). Για την κλήση συναρτήσεων, θα ορίσουμε αυτή την τιμή σε `user` και σε ένα ενδεικτικό ερώτημα.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Με την ανάθεση διαφορετικών ρόλων, γίνεται σαφές στο LLM αν μιλά το σύστημα ή ο χρήστης, κάτι που βοηθά στη δημιουργία ιστορικού συνομιλίας στο οποίο μπορεί να βασιστεί το LLM.

### Βήμα 2 - δημιουργία συναρτήσεων

Στη συνέχεια, θα ορίσουμε μια συνάρτηση και τις παραμέτρους της. Εδώ θα χρησιμοποιήσουμε μόνο μία συνάρτηση με όνομα `search_courses` αλλά μπορείτε να δημιουργήσετε πολλές συναρτήσεις.

> **Σημαντικό** : Οι συναρτήσεις περιλαμβάνονται στο μήνυμα συστήματος προς το LLM και συνυπολογίζονται στον αριθμό των διαθέσιμων token.

Παρακάτω δημιουργούμε τις συναρτήσεις ως πίνακα στοιχείων. Κάθε στοιχείο είναι ένα εργαλείο σε μορφή flat Responses API, με ιδιότητες `type`, `name`, `description` και `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Ας περιγράψουμε παρακάτω κάθε στιγμιότυπο συνάρτησης με περισσότερες λεπτομέρειες:

- `name` - Το όνομα της συνάρτησης που θέλουμε να κληθεί.
- `description` - Αυτή είναι η περιγραφή του τρόπου λειτουργίας της συνάρτησης. Εδώ είναι σημαντικό να είμαστε συγκεκριμένοι και σαφείς.
- `parameters` - Μια λίστα τιμών και μορφής που θέλετε να παράγει το μοντέλο στην απόκρισή του. Ο πίνακας παραμέτρων αποτελείται από στοιχεία που έχουν τις ακόλουθες ιδιότητες:
  1.  `type` - Ο τύπος δεδομένων στον οποίο θα αποθηκεύονται οι ιδιότητες.
  1.  `properties` - Λίστα των συγκεκριμένων τιμών που θα χρησιμοποιήσει το μοντέλο στην απόκρισή του
      1. `name` - Το κλειδί είναι το όνομα της ιδιότητας που θα χρησιμοποιήσει το μοντέλο στη μορφοποιημένη απόκρισή του, για παράδειγμα, `product`.
      1. `type` - Ο τύπος δεδομένων αυτής της ιδιότητας, για παράδειγμα, `string`.
      1. `description` - Περιγραφή της συγκεκριμένης ιδιότητας.

Υπάρχει επίσης μια προαιρετική ιδιότητα `required` - ιδιότητα required για να ολοκληρωθεί η κλήση συνάρτησης.

### Βήμα 3 - πραγματοποίηση της κλήσης συνάρτησης

Αφού ορίσουμε μια συνάρτηση, πρέπει τώρα να τη συμπεριλάβουμε στην κλήση προς το Responses API. Αυτό το κάνουμε προσθέτοντας το `tools` στο αίτημα. Σε αυτή την περίπτωση `tools=functions`.

Υπάρχει επίσης η δυνατότητα να ορίσουμε το `tool_choice` σε `auto`. Αυτό σημαίνει ότι θα αφήσουμε το LLM να αποφασίσει ποια συνάρτηση θα κληθεί, με βάση το μήνυμα του χρήστη, αντί να την επιλέξουμε εμείς.

Παρακάτω υπάρχει κώδικας όπου καλούμε το `client.responses.create`, προσέξτε ότι ορίζουμε τα `tools=functions` και `tool_choice="auto"` δίνοντας έτσι στο LLM τη δυνατότητα να επιλέξει πότε θα καλέσει τις συναρτήσεις που του παρέχουμε:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Η απόκριση που λαμβάνουμε τώρα περιλαμβάνει ένα στοιχείο `function_call` στο `response.output` που μοιάζει με το εξής:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Εδώ μπορούμε να δούμε πώς κλήθηκε η συνάρτηση `search_courses` και με ποια ορίσματα, όπως παρατίθενται στην ιδιότητα `arguments` της απόκρισης JSON.

Το συμπέρασμα είναι ότι το LLM μπόρεσε να βρει τα δεδομένα που αντιστοιχούν στα ορίσματα της συνάρτησης, εξάγοντάς τα από την τιμή που δόθηκε στην παράμετρο `input` στην κλήση του Responses API. Παρακάτω υπενθυμίζεται η τιμή `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Όπως μπορείτε να δείτε, τα `student`, `Azure` και `beginner` εξήχθησαν από το `messages` και ορίστηκαν ως είσοδος στη συνάρτηση. Η χρήση συναρτήσεων με αυτόν τον τρόπο είναι εξαιρετική μέθοδος για την εξαγωγή πληροφοριών από μια προτροπή, αλλά και για την παροχή δομής στο LLM και τη δημιουργία επαναχρησιμοποιήσιμης λειτουργικότητας.

Στη συνέχεια, πρέπει να δούμε πώς μπορούμε να το χρησιμοποιήσουμε στην εφαρμογή μας.

## Ενσωμάτωση κλήσεων συναρτήσεων σε μια εφαρμογή

Αφού δοκιμάσαμε τη μορφοποιημένη απόκριση του LLM, μπορούμε τώρα να την ενσωματώσουμε σε μια εφαρμογή.

### Διαχείριση της ροής

Για να το ενσωματώσουμε στην εφαρμογή μας, ας ακολουθήσουμε τα εξής βήματα:

1. Αρχικά, ας καλέσουμε τις υπηρεσίες OpenAI και ας εξαγάγουμε τα στοιχεία κλήσης συνάρτησης από την απόκριση `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Τώρα θα ορίσουμε τη συνάρτηση που θα καλεί το Microsoft Learn API για να λάβει μια λίστα μαθημάτων:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Παρατηρήστε ότι τώρα δημιουργούμε μια πραγματική συνάρτηση Python που αντιστοιχεί στα ονόματα συναρτήσεων που εισαγάγαμε στη μεταβλητή `functions` . Πραγματοποιούμε επίσης πραγματικές κλήσεις εξωτερικού API για να λάβουμε τα δεδομένα που χρειαζόμαστε. Σε αυτή την περίπτωση, χρησιμοποιούμε το Microsoft Learn API για να αναζητήσουμε εκπαιδευτικές ενότητες.

Ωραία, δημιουργήσαμε μεταβλητές `functions` και μια αντίστοιχη συνάρτηση Python. Πώς ενημερώνουμε το LLM για το πώς να αντιστοιχίσει αυτά τα δύο μεταξύ τους, ώστε να κληθεί η συνάρτηση Python;

1. Για να διαπιστώσουμε αν πρέπει να καλέσουμε μια συνάρτηση Python, πρέπει να εξετάσουμε την απόκριση του LLM και να δούμε αν περιλαμβάνει ένα στοιχείο `function_call` και να καλέσουμε τη συνάρτηση που υποδεικνύεται. Παρακάτω θα δείτε πώς να πραγματοποιήσετε τον σχετικό έλεγχο:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Αυτές οι τρεις γραμμές διασφαλίζουν ότι εξάγουμε το όνομα της συνάρτησης και τα ορίσματά της και πραγματοποιούμε την κλήση:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Παρακάτω είναι το αποτέλεσμα από την εκτέλεση του κώδικά μας:

   **Έξοδος**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Τώρα θα στείλουμε το ενημερωμένο μήνυμα, `messages` στο LLM, ώστε να λάβουμε μια απόκριση σε φυσική γλώσσα αντί για μια απόκριση μορφοποιημένη ως JSON από API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Έξοδος**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Εργασία

Για να συνεχίσετε να μαθαίνετε για το Azure OpenAI Function Calling, μπορείτε να δημιουργήσετε:

- Περισσότερες παραμέτρους για τη συνάρτηση, οι οποίες θα μπορούσαν να βοηθήσουν τους εκπαιδευόμενους να βρουν περισσότερα μαθήματα.
- Δημιουργήστε άλλη μία κλήση συνάρτησης, η οποία θα ζητά περισσότερες πληροφορίες από τον εκπαιδευόμενο, όπως τη μητρική του γλώσσα
- Δημιουργήστε διαχείριση σφαλμάτων όταν η κλήση συνάρτησης και/ή η κλήση API δεν επιστρέφουν κατάλληλα μαθήματα

Υπόδειξη: Ακολουθήστε τη [τεκμηρίωση αναφοράς του Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) για να δείτε πώς και πού είναι διαθέσιμα αυτά τα δεδομένα.

## Εξαιρετική δουλειά! Συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη [συλλογή εκμάθησης Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να εμπλουτίζετε τις γνώσεις σας στο Generative AI!

Μεταβείτε στο μάθημα 12, όπου θα δούμε πώς να [σχεδιάζετε UX για εφαρμογές AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->