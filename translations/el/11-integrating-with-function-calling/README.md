# Ενσωμάτωση με κλήση συναρτήσεων

[![Ενσωμάτωση με κλήση συναρτήσεων](../../../translated_images/el/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Έχετε μάθει αρκετά πράγματα μέχρι στιγμής στα προηγούμενα μαθήματα. Ωστόσο, μπορούμε να βελτιωθούμε περαιτέρω. Μερικά ζητήματα που μπορούμε να αντιμετωπίσουμε είναι το πώς μπορούμε να έχουμε μια πιο συνεπή μορφή απόκρισης, ώστε να είναι ευκολότερη η επεξεργασία της απόκρισης σε επόμενα στάδια. Επίσης, μπορεί να θέλουμε να προσθέσουμε δεδομένα από άλλες πηγές, ώστε να εμπλουτίσουμε περαιτέρω την εφαρμογή μας.

Αυτό το κεφάλαιο έχει ως στόχο να αντιμετωπίσει τα προβλήματα που αναφέρθηκαν παραπάνω.

## Εισαγωγή

Αυτό το μάθημα θα καλύψει τα εξής:

- Εξηγήστε τι είναι η κλήση συναρτήσεων και ποιες είναι οι περιπτώσεις χρήσης της.
- Δημιουργία κλήσης συνάρτησης με χρήση του Azure OpenAI.
- Τρόπος ενσωμάτωσης μιας κλήσης συνάρτησης σε μια εφαρμογή.

## Μαθησιακοί στόχοι

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγείτε τον σκοπό της χρήσης κλήσης συναρτήσεων.
- Ρυθμίζετε μια κλήση συνάρτησης χρησιμοποιώντας την υπηρεσία Azure OpenAI.
- Σχεδιάζετε αποτελεσματικές κλήσεις συναρτήσεων για την περίπτωση χρήσης της εφαρμογής σας.

## Σενάριο: Βελτίωση του chatbot μας με συναρτήσεις

Σε αυτό το μάθημα, θέλουμε να δημιουργήσουμε μια δυνατότητα για την εκπαιδευτική startup μας, η οποία επιτρέπει στους χρήστες να χρησιμοποιούν ένα chatbot για να βρίσκουν τεχνικά μαθήματα. Θα προτείνουμε μαθήματα που ταιριάζουν στο επίπεδο δεξιοτήτων τους, στον τρέχοντα ρόλο τους και στην τεχνολογία που τους ενδιαφέρει.

Για να ολοκληρώσουμε αυτό το σενάριο, θα χρησιμοποιήσουμε έναν συνδυασμό των εξής:

- `Azure OpenAI` για τη δημιουργία μιας εμπειρίας συνομιλίας για τον χρήστη.
- `Microsoft Learn Catalog API` για να βοηθήσουμε τους χρήστες να βρίσκουν μαθήματα με βάση το αίτημά τους.
- `Function Calling` για να λάβουμε το ερώτημα του χρήστη και να το στείλουμε σε μια συνάρτηση, ώστε να γίνει το αίτημα API.

Για να ξεκινήσουμε, ας δούμε γιατί θα θέλαμε εξαρχής να χρησιμοποιήσουμε κλήση συναρτήσεων:

## Γιατί να χρησιμοποιείτε κλήση συναρτήσεων

Πριν από την κλήση συναρτήσεων, οι αποκρίσεις ενός LLM ήταν μη δομημένες και ασυνεπείς. Οι προγραμματιστές έπρεπε να γράφουν σύνθετο κώδικα επικύρωσης για να διασφαλίζουν ότι μπορούσαν να χειριστούν κάθε παραλλαγή μιας απόκρισης. Οι χρήστες δεν μπορούσαν να λάβουν απαντήσεις σε ερωτήματα όπως «Ποιος είναι ο τρέχων καιρός στη Στοκχόλμη;». Αυτό συμβαίνει επειδή τα μοντέλα περιορίζονταν στην περίοδο κατά την οποία εκπαιδεύτηκαν τα δεδομένα.

Η κλήση συναρτήσεων είναι μια δυνατότητα της υπηρεσίας Azure OpenAI που αντιμετωπίζει τους παρακάτω περιορισμούς:

- **Συνεπής μορφή απόκρισης**. Αν μπορούμε να ελέγχουμε καλύτερα τη μορφή της απόκρισης, μπορούμε να την ενσωματώνουμε πιο εύκολα σε επόμενα στάδια με άλλα συστήματα.
- **Εξωτερικά δεδομένα**. Δυνατότητα χρήσης δεδομένων από άλλες πηγές μιας εφαρμογής στο πλαίσιο μιας συνομιλίας.

## Παρουσίαση του προβλήματος μέσα από ένα σενάριο

> Συνιστούμε να χρησιμοποιήσετε το [συμπεριλαμβανόμενο σημειωματάριο](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) αν θέλετε να εκτελέσετε το παρακάτω σενάριο. Μπορείτε επίσης απλώς να διαβάσετε παρακάτω, καθώς προσπαθούμε να παρουσιάσουμε ένα πρόβλημα που οι συναρτήσεις μπορούν να βοηθήσουν να αντιμετωπιστεί.

Ας δούμε το παράδειγμα που παρουσιάζει το πρόβλημα με τη μορφή της απόκρισης:

Ας υποθέσουμε ότι θέλουμε να δημιουργήσουμε μια βάση δεδομένων με στοιχεία φοιτητών, ώστε να μπορούμε να τους προτείνουμε το κατάλληλο μάθημα. Παρακάτω έχουμε δύο περιγραφές φοιτητών, οι οποίες περιέχουν πολύ παρόμοια δεδομένα.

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

   Παρακάτω παρατίθεται κώδικας Python για τη ρύθμιση της σύνδεσής μας με το Azure OpenAI. Επειδή χρησιμοποιούμε το τελικό σημείο v1, χρειάζεται να ορίσουμε μόνο τα `api_key` και `base_url` (δεν απαιτείται `api_version`).

1. Δημιουργία δύο περιγραφών φοιτητών με χρήση των μεταβλητών `student_1_description` και `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Θέλουμε να στείλουμε τις παραπάνω περιγραφές φοιτητών σε ένα LLM, ώστε να αναλύσει τα δεδομένα. Αυτά τα δεδομένα μπορούν αργότερα να χρησιμοποιηθούν στην εφαρμογή μας και να σταλούν σε ένα API ή να αποθηκευτούν σε μια βάση δεδομένων.

1. Ας δημιουργήσουμε δύο πανομοιότυπα μηνύματα προτροπής, στα οποία δίνουμε οδηγίες στο LLM σχετικά με τις πληροφορίες που μας ενδιαφέρουν:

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

   Τα παραπάνω μηνύματα προτροπής δίνουν οδηγίες στο LLM να εξαγάγει πληροφορίες και να επιστρέψει την απόκριση σε μορφή JSON.

1. Αφού ρυθμίσουμε τα μηνύματα προτροπής και τη σύνδεση με το Azure OpenAI, θα τα στείλουμε τώρα στο LLM χρησιμοποιώντας το `client.responses.create`. Αποθηκεύουμε το μήνυμα προτροπής στη μεταβλητή `input` και αντιστοιχίζουμε τον ρόλο στο `user`. Αυτό μιμείται ένα μήνυμα που γράφει ένας χρήστης σε ένα chatbot.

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

Τώρα μπορούμε να στείλουμε και τα δύο αιτήματα στο LLM και να εξετάσουμε την απόκριση που λαμβάνουμε, βρίσκοντάς την ως εξής `openai_response1.output_text`.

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

   Παρόλο που τα μηνύματα προτροπής είναι ίδια και οι περιγραφές παρόμοιες, βλέπουμε ότι οι τιμές της ιδιότητας `Grades` έχουν διαφορετική μορφοποίηση, καθώς μερικές φορές μπορεί να λάβουμε, για παράδειγμα, τη μορφή `3.7` ή `3.7 GPA`.

   Αυτό το αποτέλεσμα οφείλεται στο ότι το LLM λαμβάνει μη δομημένα δεδομένα με τη μορφή του γραπτού μηνύματος προτροπής και επιστρέφει επίσης μη δομημένα δεδομένα. Χρειαζόμαστε μια δομημένη μορφή, ώστε να γνωρίζουμε τι να περιμένουμε κατά την αποθήκευση ή τη χρήση αυτών των δεδομένων

Πώς λύνουμε, λοιπόν, το πρόβλημα της μορφοποίησης; Χρησιμοποιώντας κλήση συναρτήσεων, μπορούμε να διασφαλίσουμε ότι λαμβάνουμε δομημένα δεδομένα. Κατά τη χρήση κλήσης συναρτήσεων, το LLM δεν καλεί ούτε εκτελεί στην πραγματικότητα συναρτήσεις. Αντίθετα, δημιουργούμε μια δομή που πρέπει να ακολουθεί το LLM στις αποκρίσεις του. Στη συνέχεια, χρησιμοποιούμε αυτές τις δομημένες αποκρίσεις για να γνωρίζουμε ποια συνάρτηση πρέπει να εκτελεστεί στις εφαρμογές μας.

![ροή συναρτήσεων](../../../translated_images/el/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Στη συνέχεια, μπορούμε να πάρουμε αυτό που επιστρέφει η συνάρτηση και να το στείλουμε πίσω στο LLM. Τότε το LLM θα απαντήσει χρησιμοποιώντας φυσική γλώσσα για να απαντήσει στο ερώτημα του χρήστη.

## Περιπτώσεις χρήσης κλήσεων συναρτήσεων

Υπάρχουν πολλές διαφορετικές περιπτώσεις χρήσης στις οποίες οι κλήσεις συναρτήσεων μπορούν να βελτιώσουν την εφαρμογή σας, όπως:

- **Κλήση εξωτερικών εργαλείων**. Τα chatbot είναι εξαιρετικά στην παροχή απαντήσεων σε ερωτήσεις χρηστών. Χρησιμοποιώντας κλήση συναρτήσεων, τα chatbot μπορούν να χρησιμοποιούν μηνύματα χρηστών για να ολοκληρώνουν ορισμένες εργασίες. Για παράδειγμα, ένας φοιτητής μπορεί να ζητήσει από το chatbot «Στείλε ένα μήνυμα ηλεκτρονικού ταχυδρομείου στον καθηγητή μου και πες του ότι χρειάζομαι περισσότερη βοήθεια σε αυτό το μάθημα». Αυτό μπορεί να οδηγήσει σε κλήση συνάρτησης προς το `send_email(to: string, body: string)`

- **Δημιουργία ερωτημάτων API ή βάσης δεδομένων**. Οι χρήστες μπορούν να βρίσκουν πληροφορίες χρησιμοποιώντας φυσική γλώσσα, η οποία μετατρέπεται σε μορφοποιημένο ερώτημα ή αίτημα API. Για παράδειγμα, ένας εκπαιδευτικός μπορεί να ρωτήσει «Ποιοι είναι οι φοιτητές που ολοκλήρωσαν την τελευταία εργασία;», κάτι που θα μπορούσε να καλέσει μια συνάρτηση με το όνομα `get_completed(student_name: string, assignment: int, current_status: string)`

- **Δημιουργία δομημένων δεδομένων**. Οι χρήστες μπορούν να πάρουν ένα τμήμα κειμένου ή ένα αρχείο CSV και να χρησιμοποιήσουν το LLM για να εξαγάγουν σημαντικές πληροφορίες από αυτό. Για παράδειγμα, ένας φοιτητής μπορεί να μετατρέψει ένα άρθρο της Wikipedia σχετικά με ειρηνευτικές συμφωνίες σε κάρτες μελέτης AI. Αυτό μπορεί να γίνει χρησιμοποιώντας μια συνάρτηση με το όνομα `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Δημιουργία της πρώτης σας κλήσης συνάρτησης

Η διαδικασία δημιουργίας μιας κλήσης συνάρτησης περιλαμβάνει 3 βασικά βήματα:

1. **Κλήση** του Responses API με μια λίστα συναρτήσεων (εργαλείων) και ένα μήνυμα χρήστη.
2. **Ανάγνωση** της απόκρισης του μοντέλου για την εκτέλεση μιας ενέργειας, δηλαδή την εκτέλεση μιας συνάρτησης ή μιας κλήσης API.
3. **Πραγματοποίηση** μιας ακόμη κλήσης στο Responses API με την απόκριση της συνάρτησής σας, ώστε να χρησιμοποιήσετε αυτές τις πληροφορίες για να δημιουργήσετε μια απάντηση στον χρήστη.

![Ροή LLM](../../../translated_images/el/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Βήμα 1 - δημιουργία μηνυμάτων

Το πρώτο βήμα είναι να δημιουργήσετε ένα μήνυμα χρήστη. Μπορείτε να του εκχωρήσετε δυναμικά μια τιμή από ένα πεδίο εισαγωγής κειμένου ή να ορίσετε εδώ μια τιμή. Αν αυτή είναι η πρώτη φορά που εργάζεστε με το Responses API, πρέπει να ορίσουμε το `role` και το `content` του μηνύματος.

Το `role` μπορεί να είναι είτε `system` (για τη δημιουργία κανόνων), είτε `assistant` (το μοντέλο) είτε `user` (ο τελικός χρήστης). Για την κλήση συναρτήσεων, θα το ορίσουμε ως `user` και θα χρησιμοποιήσουμε ένα ενδεικτικό ερώτημα.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Με την εκχώρηση διαφορετικών ρόλων, γίνεται σαφές στο LLM αν μιλά το σύστημα ή ο χρήστης, γεγονός που βοηθά στη δημιουργία ενός ιστορικού συνομιλίας στο οποίο μπορεί να βασιστεί το LLM.

### Βήμα 2 - δημιουργία συναρτήσεων

Στη συνέχεια, θα ορίσουμε μια συνάρτηση και τις παραμέτρους της. Εδώ θα χρησιμοποιήσουμε μόνο μία συνάρτηση με το όνομα `search_courses`, αλλά μπορείτε να δημιουργήσετε πολλές συναρτήσεις.

> **Σημαντικό** : Οι συναρτήσεις περιλαμβάνονται στο μήνυμα συστήματος προς το LLM και συνυπολογίζονται στον αριθμό των διαθέσιμων διακριτικών που έχετε.

Παρακάτω, δημιουργούμε τις συναρτήσεις ως έναν πίνακα στοιχείων. Κάθε στοιχείο είναι ένα εργαλείο σε επίπεδη μορφή Responses API, με τις ιδιότητες `type`, `name`, `description` και `parameters`:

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

Ας περιγράψουμε αναλυτικότερα κάθε στιγμιότυπο συνάρτησης παρακάτω:

- `name` - Το όνομα της συνάρτησης που θέλουμε να κληθεί.
- `description` - Αυτή είναι η περιγραφή του τρόπου λειτουργίας της συνάρτησης. Εδώ είναι σημαντικό να είμαστε συγκεκριμένοι και σαφείς.
- `parameters` - Μια λίστα τιμών και μορφών που θέλετε να παράγει το μοντέλο στην απόκρισή του. Ο πίνακας παραμέτρων αποτελείται από στοιχεία με τις εξής ιδιότητες:
  1.  `type` - Ο τύπος δεδομένων στον οποίο θα αποθηκεύονται οι ιδιότητες.
  1.  `properties` - Λίστα των συγκεκριμένων τιμών που θα χρησιμοποιήσει το μοντέλο για την απόκρισή του
      1. `name` - Το κλειδί είναι το όνομα της ιδιότητας που θα χρησιμοποιήσει το μοντέλο στη μορφοποιημένη απόκρισή του, για παράδειγμα, `product`.
      1. `type` - Ο τύπος δεδομένων αυτής της ιδιότητας, για παράδειγμα, `string`.
      1. `description` - Περιγραφή της συγκεκριμένης ιδιότητας.

Υπάρχει επίσης μια προαιρετική ιδιότητα `required` - απαιτούμενη ιδιότητα για την ολοκλήρωση της κλήσης συνάρτησης.

### Βήμα 3 - πραγματοποίηση της κλήσης συνάρτησης

Αφού ορίσουμε μια συνάρτηση, πρέπει τώρα να την συμπεριλάβουμε στην κλήση προς το Responses API. Αυτό το κάνουμε προσθέτοντας το `tools` στο αίτημα. Σε αυτήν την περίπτωση, `tools=functions`.

Υπάρχει επίσης η δυνατότητα να ορίσετε το `tool_choice` σε `auto`. Αυτό σημαίνει ότι θα αφήσουμε το LLM να αποφασίσει ποια συνάρτηση θα κληθεί με βάση το μήνυμα του χρήστη, αντί να την επιλέξουμε εμείς.

Παρακάτω παρατίθεται κώδικας όπου καλούμε το `client.responses.create`. Σημειώστε πώς ορίζουμε τα `tools=functions` και `tool_choice="auto"`, δίνοντας έτσι στο LLM την επιλογή για το πότε θα καλέσει τις συναρτήσεις που του παρέχουμε:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Η απόκριση που λαμβάνουμε τώρα περιλαμβάνει ένα στοιχείο `function_call` στο `response.output`, το οποίο μοιάζει ως εξής:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Εδώ μπορούμε να δούμε ότι κλήθηκε η συνάρτηση `search_courses` και με ποια ορίσματα, όπως αναφέρονται στην ιδιότητα `arguments` της απόκρισης JSON.

Το συμπέρασμα είναι ότι το LLM μπόρεσε να βρει τα δεδομένα που αντιστοιχούν στα ορίσματα της συνάρτησης, εξάγοντάς τα από την τιμή που δόθηκε στην παράμετρο `input` της κλήσης του Responses API. Παρακάτω υπενθυμίζεται η τιμή `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Όπως μπορείτε να δείτε, τα `student`, `Azure` και `beginner` εξήχθησαν από το `messages` και ορίστηκαν ως είσοδος στη συνάρτηση. Η χρήση συναρτήσεων με αυτόν τον τρόπο είναι εξαιρετική για την εξαγωγή πληροφοριών από ένα μήνυμα προτροπής, αλλά και για την παροχή δομής στο LLM και τη δημιουργία επαναχρησιμοποιήσιμης λειτουργικότητας.

Στη συνέχεια, πρέπει να δούμε πώς μπορούμε να το χρησιμοποιήσουμε στην εφαρμογή μας.

## Ενσωμάτωση κλήσεων συναρτήσεων σε μια εφαρμογή

Αφού δοκιμάσουμε τη μορφοποιημένη απόκριση από το LLM, μπορούμε τώρα να την ενσωματώσουμε σε μια εφαρμογή.

### Διαχείριση της ροής

Για να το ενσωματώσουμε στην εφαρμογή μας, ας ακολουθήσουμε τα παρακάτω βήματα:

1. Αρχικά, ας πραγματοποιήσουμε την κλήση στις υπηρεσίες OpenAI και ας εξαγάγουμε τα στοιχεία κλήσης συνάρτησης από την απόκριση `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Τώρα θα ορίσουμε τη συνάρτηση που θα καλεί το Microsoft Learn API, ώστε να λάβει μια λίστα μαθημάτων:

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

   Σημειώστε ότι τώρα δημιουργούμε μια πραγματική συνάρτηση Python που αντιστοιχεί στα ονόματα συναρτήσεων που εισήχθησαν στη μεταβλητή `functions`. Επίσης, πραγματοποιούμε πραγματικές κλήσεις σε εξωτερικά API για να ανακτήσουμε τα δεδομένα που χρειαζόμαστε. Σε αυτήν την περίπτωση, χρησιμοποιούμε το Microsoft Learn API για να αναζητήσουμε εκπαιδευτικές ενότητες.

Ωραία, δημιουργήσαμε μεταβλητές `functions` και μια αντίστοιχη συνάρτηση Python. Πώς λέμε στο LLM πώς να τις αντιστοιχίσει μεταξύ τους, ώστε να κληθεί η συνάρτηση Python;

1. Για να δούμε αν χρειάζεται να καλέσουμε μια συνάρτηση Python, πρέπει να εξετάσουμε την απόκριση του LLM και να δούμε αν περιλαμβάνει ένα στοιχείο `function_call` και να καλέσουμε τη συνάρτηση που υποδεικνύεται. Δείτε παρακάτω πώς μπορείτε να κάνετε αυτόν τον έλεγχο:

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

   Αυτές οι τρεις γραμμές διασφαλίζουν ότι εξάγουμε το όνομα της συνάρτησης και τα ορίσματα και πραγματοποιούμε την κλήση:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Παρακάτω εμφανίζεται το αποτέλεσμα από την εκτέλεση του κώδικά μας:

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

1. Τώρα θα στείλουμε το ενημερωμένο μήνυμα, `messages`, στο LLM, ώστε να λάβουμε μια απάντηση σε φυσική γλώσσα αντί για μια απόκριση μορφοποιημένη ως JSON από API.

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

## Άσκηση

Για να συνεχίσετε να μαθαίνετε για το Azure OpenAI Function Calling, μπορείτε να δημιουργήσετε:

- Περισσότερες παραμέτρους για τη συνάρτηση, οι οποίες μπορεί να βοηθήσουν τους εκπαιδευόμενους να βρουν περισσότερα μαθήματα.
- Δημιουργήστε μια ακόμα κλήση συνάρτησης που συλλέγει περισσότερες πληροφορίες από τον εκπαιδευόμενο, όπως τη μητρική του γλώσσα
- Δημιουργήστε χειρισμό σφαλμάτων για την περίπτωση που η κλήση συνάρτησης ή/και η κλήση API δεν επιστρέφει κατάλληλα μαθήματα

Υπόδειξη: Ακολουθήστε τη σελίδα [τεκμηρίωσης αναφοράς του Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) για να δείτε πώς και πού είναι διαθέσιμα αυτά τα δεδομένα.

## Εξαιρετική δουλειά! Συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, επισκεφθείτε τη [συλλογή εκμάθησης για τη γενετική τεχνητή νοημοσύνη](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να διευρύνετε τις γνώσεις σας στη γενετική τεχνητή νοημοσύνη!

Μεταβείτε στο μάθημα 12, όπου θα δούμε πώς να [σχεδιάζετε UX για εφαρμογές τεχνητής νοημοσύνης](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->