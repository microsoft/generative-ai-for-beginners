# Δημιουργία προχωρημένων prompts

[![Δημιουργία προχωρημένων prompts](../../../translated_images/el/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ας ανακεφαλαιώσουμε όσα μάθαμε στο προηγούμενο κεφάλαιο:

> Η _μηχανική_ των prompts είναι η διαδικασία με την οποία **καθοδηγούμε το μοντέλο προς πιο σχετικές απαντήσεις**, παρέχοντας πιο χρήσιμες οδηγίες ή πληροφορίες.

Υπάρχουν επίσης δύο βήματα για τη σύνταξη prompts: η κατασκευή του prompt με την παροχή σχετικών πληροφοριών και η _βελτιστοποίηση_, δηλαδή η σταδιακή βελτίωση του prompt.

Σε αυτό το σημείο, έχουμε μια βασική κατανόηση του τρόπου σύνταξης prompts, αλλά χρειάζεται να εμβαθύνουμε περισσότερο. Σε αυτό το κεφάλαιο, θα περάσετε από τη δοκιμή διαφόρων prompts στην κατανόηση του γιατί ένα prompt είναι καλύτερο από ένα άλλο. Θα μάθετε πώς να κατασκευάζετε prompts ακολουθώντας ορισμένες βασικές τεχνικές που μπορούν να εφαρμοστούν σε οποιοδήποτε LLM.

## Εισαγωγή

Σε αυτό το κεφάλαιο θα καλύψουμε τα εξής θέματα:

- Επεκτείνετε τις γνώσεις σας στη μηχανική των prompts, εφαρμόζοντας διαφορετικές τεχνικές στα prompts σας.
- Ρυθμίστε τα prompts σας ώστε να διαφοροποιείται η έξοδος.

## Στόχοι μάθησης

Μετά την ολοκλήρωση αυτού του μαθήματος, θα μπορείτε να:

- Εφαρμόζετε τεχνικές μηχανικής prompts που βελτιώνουν το αποτέλεσμα των prompts σας.
- Χρησιμοποιείτε prompting που δίνει είτε διαφοροποιημένα είτε ντετερμινιστικά αποτελέσματα.

## Μηχανική prompts

Η μηχανική prompts είναι η διαδικασία δημιουργίας prompts που παράγουν το επιθυμητό αποτέλεσμα. Η μηχανική prompts δεν περιορίζεται στη σύνταξη ενός κειμενικού prompt. Δεν είναι κλάδος της μηχανικής· είναι περισσότερο ένα σύνολο τεχνικών που μπορείτε να εφαρμόσετε για να πετύχετε το επιθυμητό αποτέλεσμα.

### Ένα παράδειγμα prompt

Ας πάρουμε ένα βασικό prompt όπως το παρακάτω:

> Δημιούργησε 10 ερωτήσεις γεωγραφίας.

Σε αυτό το prompt, εφαρμόζετε στην πραγματικότητα ένα σύνολο διαφορετικών τεχνικών prompting.

Ας το αναλύσουμε.

- **Πλαίσιο**, προσδιορίζετε ότι πρέπει να αφορά τη «γεωγραφία».
- **Περιορισμός της εξόδου**, θέλετε να δημιουργηθούν το πολύ 10 ερωτήσεις.

### Περιορισμοί του απλού prompting

Μπορεί να πετύχετε ή να μην πετύχετε το επιθυμητό αποτέλεσμα. Θα δημιουργηθούν οι ερωτήσεις σας, αλλά η γεωγραφία είναι ένα ευρύ θέμα και ενδέχεται να μην πάρετε αυτό που θέλετε για τους εξής λόγους:

- **Ευρύ θέμα**, δεν γνωρίζετε αν θα αφορά χώρες, πρωτεύουσες, ποτάμια και ούτω καθεξής.
- **Μορφή**, τι γίνεται αν θέλατε οι ερωτήσεις να έχουν συγκεκριμένη μορφοποίηση;

Όπως βλέπετε, υπάρχουν πολλά που πρέπει να λάβετε υπόψη κατά τη δημιουργία prompts.

Μέχρι στιγμής, είδαμε ένα απλό παράδειγμα prompt, αλλά η παραγωγική τεχνητή νοημοσύνη μπορεί να κάνει πολύ περισσότερα για να βοηθήσει ανθρώπους σε διάφορους ρόλους και κλάδους. Ας εξερευνήσουμε στη συνέχεια ορισμένες βασικές τεχνικές.

### Τεχνικές prompting

Πρώτα, πρέπει να κατανοήσουμε ότι το prompting είναι μια _αναδυόμενη_ ιδιότητα ενός LLM, που σημαίνει ότι δεν είναι μια δυνατότητα ενσωματωμένη στο μοντέλο, αλλά κάτι που ανακαλύπτουμε καθώς χρησιμοποιούμε το μοντέλο.

Υπάρχουν ορισμένες βασικές τεχνικές που μπορούμε να χρησιμοποιήσουμε για να δίνουμε prompts σε ένα LLM. Ας τις εξερευνήσουμε.

- **Prompting μηδενικών παραδειγμάτων**, αυτή είναι η πιο βασική μορφή prompting. Πρόκειται για ένα μεμονωμένο prompt που ζητά απάντηση από το LLM με βάση αποκλειστικά τα δεδομένα εκπαίδευσής του.
- **Prompting λίγων παραδειγμάτων**, αυτός ο τύπος prompting καθοδηγεί το LLM παρέχοντας ένα ή περισσότερα παραδείγματα στα οποία μπορεί να βασιστεί για να δημιουργήσει την απάντησή του.
- **Αλυσίδα σκέψης**, αυτός ο τύπος prompting υποδεικνύει στο LLM πώς να αναλύσει ένα πρόβλημα σε βήματα.
- **Παραγόμενη γνώση**, για να βελτιώσετε την απάντηση ενός prompt, μπορείτε να προσθέσετε στο prompt παραγόμενα στοιχεία ή γνώσεις.
- **Από το λιγότερο στο περισσότερο**, όπως και η αλυσίδα σκέψης, αυτή η τεχνική αφορά τη διάσπαση ενός προβλήματος σε μια σειρά βημάτων και, στη συνέχεια, την εκτέλεση αυτών των βημάτων με τη σειρά.
- **Αυτοβελτίωση**, αυτή η τεχνική αφορά την κριτική της εξόδου του LLM και, στη συνέχεια, το αίτημα να τη βελτιώσει.
- **Μαιευτικό prompting**. Εδώ θέλετε να βεβαιωθείτε ότι η απάντηση του LLM είναι σωστή και του ζητάτε να εξηγήσει διάφορα σημεία της απάντησης. Πρόκειται για μια μορφή αυτοβελτίωσης.

### Prompting μηδενικών παραδειγμάτων

Αυτός ο τρόπος prompting είναι πολύ απλός και αποτελείται από ένα μόνο prompt. Αυτή είναι πιθανότατα η τεχνική που χρησιμοποιείτε καθώς αρχίζετε να μαθαίνετε για τα LLM. Ακολουθεί ένα παράδειγμα:

- Prompt: «Τι είναι η Άλγεβρα;»
- Απάντηση: «Η Άλγεβρα είναι ένας κλάδος των μαθηματικών που μελετά τα μαθηματικά σύμβολα και τους κανόνες χειρισμού αυτών των συμβόλων.»

### Prompting λίγων παραδειγμάτων

Αυτός ο τρόπος prompting βοηθά το μοντέλο παρέχοντας μερικά παραδείγματα μαζί με το αίτημα. Αποτελείται από ένα μεμονωμένο prompt με πρόσθετα δεδομένα ειδικά για την εργασία. Ακολουθεί ένα παράδειγμα:

- Prompt: «Γράψε ένα ποίημα στο ύφος του Σαίξπηρ. Ακολουθούν μερικά παραδείγματα σονέτων του Σαίξπηρ.:
  Σονέτο 18: 'Να σε παρομοιάσω με μια καλοκαιρινή ημέρα; Είσαι πιο όμορφη και πιο γαλήνια...'
  Σονέτο 116: 'Ας μη σταθώ εμπόδιο στην ένωση αληθινών ψυχών. Αγάπη δεν είναι αγάπη όταν αλλάζει με την αλλαγή...'
  Σονέτο 132: 'Τα μάτια σου αγαπώ, κι εκείνα, καθώς με συμπονούν, γνωρίζοντας πως η καρδιά σου με βασανίζει με περιφρόνηση,...'
  Τώρα, γράψε ένα σονέτο για την ομορφιά του φεγγαριού.»
- Απάντηση: «Στον ουρανό, το φεγγάρι λάμπει απαλά, με ασημένιο φως που απλώνει τη γλυκιά του χάρη,...»

Τα παραδείγματα παρέχουν στο LLM το πλαίσιο, τη μορφή ή το ύφος της επιθυμητής εξόδου. Βοηθούν το μοντέλο να κατανοήσει τη συγκεκριμένη εργασία και να δημιουργήσει πιο ακριβείς και σχετικές απαντήσεις.

### Αλυσίδα σκέψης

Η αλυσίδα σκέψης είναι μια πολύ ενδιαφέρουσα τεχνική, καθώς καθοδηγεί το LLM μέσα από μια σειρά βημάτων. Η ιδέα είναι να δώσουμε οδηγίες στο LLM με τέτοιον τρόπο ώστε να κατανοήσει πώς να κάνει κάτι. Εξετάστε το ακόλουθο παράδειγμα, με και χωρίς αλυσίδα σκέψης:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Το LLM απαντά 5, που είναι λάθος. Η σωστή απάντηση είναι 1 μήλο, σύμφωνα με τον υπολογισμό (5 -3 -2 + 1 = 1).

Πώς μπορούμε λοιπόν να μάθουμε στο LLM να το κάνει σωστά;

Ας δοκιμάσουμε την αλυσίδα σκέψης. Η εφαρμογή της αλυσίδας σκέψης σημαίνει:

1. Δίνουμε στο LLM ένα παρόμοιο παράδειγμα.
1. Δείχνουμε τον υπολογισμό και πώς να τον εκτελέσει σωστά.
1. Παρέχουμε το αρχικό prompt.

Να πώς:

- Prompt: «Η Λίζα έχει 7 μήλα, πετάει 1 μήλο, δίνει 4 μήλα στον Μπαρτ και ο Μπαρτ της δίνει πίσω ένα:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Η Αλίκη έχει 5 μήλα, πετάει 3 μήλα, δίνει 2 στον Μπομπ και ο Μπομπ της δίνει πίσω ένα. Πόσα μήλα έχει η Αλίκη;»
  Απάντηση: 1

Παρατηρήστε πώς γράφουμε πολύ μεγαλύτερα prompts, με ένα επιπλέον παράδειγμα και έναν υπολογισμό, και στη συνέχεια δίνουμε το αρχικό prompt, καταλήγοντας στη σωστή απάντηση 1.

Όπως βλέπετε, η αλυσίδα σκέψης είναι μια πολύ ισχυρή τεχνική.

### Παραγόμενη γνώση

Συχνά, όταν θέλετε να κατασκευάσετε ένα prompt, θέλετε να χρησιμοποιήσετε δεδομένα της δικής σας εταιρείας. Θέλετε ένα μέρος του prompt να προέρχεται από την εταιρεία και το άλλο μέρος να είναι το πραγματικό prompt που σας ενδιαφέρει.

Για παράδειγμα, το prompt σας θα μπορούσε να έχει την ακόλουθη μορφή αν δραστηριοποιείστε στον ασφαλιστικό κλάδο:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Παραπάνω, βλέπετε πώς κατασκευάζεται το prompt χρησιμοποιώντας ένα πρότυπο. Στο πρότυπο υπάρχουν διάφορες μεταβλητές, οι οποίες συμβολίζονται με `{{variable}}` και αντικαθίστανται με πραγματικές τιμές από ένα API της εταιρείας.

Ακολουθεί ένα παράδειγμα για το πώς θα μπορούσε να είναι το prompt αφού οι μεταβλητές αντικατασταθούν με περιεχόμενο από την εταιρεία σας:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Η εκτέλεση αυτού του prompt μέσω ενός LLM θα δώσει μια απάντηση όπως η εξής:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Όπως βλέπετε, προτείνει επίσης την ασφάλεια ζωής, πράγμα που δεν θα έπρεπε. Αυτό το αποτέλεσμα δείχνει ότι χρειάζεται να βελτιστοποιήσουμε το prompt κάνοντάς το σαφέστερο ως προς το τι επιτρέπεται. Μετά από λίγο _πειραματισμό_, καταλήγουμε στο εξής prompt:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Παρατηρήστε πώς η προσθήκη των λέξεων _type_ και _cost_, καθώς και η χρήση της λέξης-κλειδιού _restrict_, βοηθούν το LLM να κατανοήσει τι θέλουμε.

Τώρα παίρνουμε την ακόλουθη απάντηση:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Σκοπός αυτού του παραδείγματος ήταν να δείξει ότι, παρόλο που χρησιμοποιούμε μια βασική τεχνική όπως η _παραγόμενη γνώση_, στις περισσότερες περιπτώσεις χρειάζεται και πάλι να βελτιστοποιήσουμε το prompt για να πετύχουμε το επιθυμητό αποτέλεσμα.

### Από το λιγότερο στο περισσότερο

Η ιδέα του prompting από το λιγότερο στο περισσότερο είναι να διασπάσουμε ένα μεγαλύτερο πρόβλημα σε επιμέρους προβλήματα. Έτσι, βοηθάτε να καθοδηγηθεί το LLM για το πώς να «κατακτήσει» το μεγαλύτερο πρόβλημα. Ένα καλό παράδειγμα θα μπορούσε να αφορά την επιστήμη δεδομένων, όπου μπορείτε να ζητήσετε από το LLM να χωρίσει ένα πρόβλημα ως εξής:

> Prompt: Πώς να κάνω επιστήμη δεδομένων σε 5 βήματα;

Με τον AI βοηθό σας να απαντά:

1. Συλλογή δεδομένων
1. Καθαρισμός δεδομένων
1. Ανάλυση δεδομένων
1. Απεικόνιση δεδομένων
1. Παρουσίαση δεδομένων

### Αυτοβελτίωση, κριτική των αποτελεσμάτων

Με την παραγωγική τεχνητή νοημοσύνη και τα LLM, δεν μπορείτε να εμπιστεύεστε την έξοδο. Πρέπει να την επαληθεύετε. Άλλωστε, το LLM απλώς παρουσιάζει αυτό που είναι πιθανότερο να πει στη συνέχεια, όχι αυτό που είναι σωστό. Επομένως, μια καλή ιδέα είναι να ζητήσετε από το LLM να ασκήσει κριτική στον εαυτό του, κάτι που μας οδηγεί στην τεχνική της αυτοβελτίωσης.

Η διαδικασία περιλαμβάνει τα ακόλουθα βήματα:

1. Αρχικό prompt που ζητά από το LLM να λύσει ένα πρόβλημα
1. Το LLM απαντά
1. Κάνετε κριτική στην απάντηση και ζητάτε από την τεχνητή νοημοσύνη να τη βελτιώσει
1. Το LLM απαντά ξανά, αυτή τη φορά λαμβάνοντας υπόψη την κριτική και προτείνοντας λύσεις που επινόησε

Μπορείτε να επαναλάβετε αυτή τη διαδικασία όσες φορές θέλετε.

Ακολουθεί ένα παράδειγμα χρήσης αυτής της τεχνικής:

> Prompt: «Δημιούργησε ένα Web API σε Python με διαδρομές για προϊόντα και πελάτες»

Απάντηση AI:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt: πρότεινε 3 βελτιώσεις για τον παραπάνω κώδικα

Απάντηση AI:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Όπως βλέπετε, η παραπάνω απάντηση της τεχνητής νοημοσύνης βελτιώνει τον κώδικα που προτάθηκε αρχικά, χάρη στην κριτική της πρώτης απάντησης.

### Μαιευτικό prompting

Το μαιευτικό prompting είναι μια τεχνική παρόμοια με την αυτοβελτίωση, αλλά αφορά περισσότερο το να ζητάτε από το LLM να εξηγήσει τον εαυτό του. Στόχος είναι να μειωθούν οι ασυνέπειες στην έξοδο του LLM, ώστε να διασφαλιστεί ότι καταλήγει στη σωστή απάντηση. Η διαδικασία που πρέπει να ακολουθήσετε είναι:

1. Ζητήστε από το LLM να απαντήσει σε μια ερώτηση
1. Για κάθε μέρος της απάντησης, ζητήστε από το LLM να το εξηγήσει με περισσότερες λεπτομέρειες.
1. Αν υπάρχουν ασυνέπειες, απορρίψτε τα μέρη που είναι ασυνεπή.

Επαναλάβετε τα βήματα 2 και 3 μέχρι να εξετάσετε όλα τα μέρη και να μείνετε ικανοποιημένοι με την απάντηση.

Ακολουθεί ένα παράδειγμα prompt:

> prompt: Πώς μπορώ να δημιουργήσω ένα σχέδιο αντιμετώπισης κρίσεων για τον περιορισμό μιας πανδημίας σε 5 βήματα;
> Απάντηση LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Έχουν προσδιοριστεί 5 βήματα, αλλά μπορούμε να διαπιστώσουμε αν είναι σωστά; Ας ζητήσουμε από το LLM να εξηγήσει κάθε βήμα:

> prompt: Εξήγησε αναλυτικότερα το πρώτο βήμα. Ποιοι είναι αναλυτικά οι κίνδυνοι μιας πανδημίας;

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Σε αυτό το σημείο, θέλουμε να βεβαιωθούμε ότι το LLM έχει δίκιο, γι' αυτό του ζητάμε να εξηγήσει αναλυτικότερα τον πρώτο κίνδυνο και ελπίζουμε ότι η εξήγησή του θα είναι συνεπής με την παραπάνω απάντηση:

> prompt: Σε μια πανδημία, ποιος είναι ο μεγαλύτερος κίνδυνος και γιατί;

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Ποιοι είναι οι δύο μεγαλύτεροι κίνδυνοι σε μια πανδημία;

```text
The two biggest risks are loss of life and loss of business.
```

Σε αυτό το σημείο, το LLM είναι συνεπές και αναφέρει τη «ζωή» και την «επιχείρηση» ως τους δύο σημαντικότερους κινδύνους. Μπορούμε τώρα να συνεχίσουμε στο επόμενο βήμα με αρκετή βεβαιότητα. Ωστόσο, δεν πρέπει να εμπιστευόμαστε τυφλά το LLM· πρέπει πάντα να επαληθεύουμε την έξοδο.

## Διαφοροποιήστε την έξοδό σας

Τα LLM είναι από τη φύση τους μη ντετερμινιστικά, πράγμα που σημαίνει ότι θα λαμβάνετε διαφορετικά αποτελέσματα κάθε φορά που εκτελείτε το ίδιο prompt. Δοκιμάστε, για παράδειγμα, το ακόλουθο prompt:

> «Δημιούργησε κώδικα για ένα Web API σε Python»

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Αν εκτελέσετε ξανά το ίδιο prompt, θα δημιουργηθεί μια ελαφρώς διαφορετική απάντηση:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> Είναι λοιπόν πρόβλημα η διαφοροποιημένη έξοδος;

Εξαρτάται από το τι προσπαθείτε να κάνετε. Αν θέλετε μια συγκεκριμένη απάντηση, τότε είναι πρόβλημα. Αν δεν σας πειράζει μια διαφοροποιημένη έξοδος, όπως «Δημιούργησε οποιεσδήποτε 3 ερωτήσεις γεωγραφίας», τότε δεν είναι πρόβλημα.

### Χρήση της θερμοκρασίας για τη διαφοροποίηση της εξόδου σας

Εντάξει, αποφασίσαμε ότι θέλουμε να περιορίσουμε την έξοδο ώστε να είναι πιο προβλέψιμη, δηλαδή πιο ντετερμινιστική. Πώς το κάνουμε;

Η θερμοκρασία είναι μια τιμή μεταξύ 0 και 1, όπου το 0 είναι το πιο ντετερμινιστικό και το 1 το πιο διαφοροποιημένο. Η προεπιλεγμένη τιμή είναι 0.7. Ας δούμε τι συμβαίνει σε δύο εκτελέσεις του ίδιου prompt με τη θερμοκρασία ορισμένη στο 0.1:

> «Δημιούργησε κώδικα για ένα Web API σε Python»

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Η εκτέλεση του prompt ξανά μάς δίνει το εξής αποτέλεσμα:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Υπάρχει μόνο μια μικρή διαφορά ανάμεσα σε αυτές τις δύο εξόδους. Ας κάνουμε το αντίθετο αυτή τη φορά και ας ορίσουμε τη θερμοκρασία στο 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

και η δεύτερη προσπάθεια με την τιμή θερμοκρασίας στο 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Όπως βλέπετε, τα αποτελέσματα δεν θα μπορούσαν να είναι πιο διαφορετικά.

> Σημείωση: υπάρχουν κι άλλες παράμετροι που μπορείτε να αλλάξετε για να διαφοροποιήσετε την έξοδο, όπως οι top-k, top-p, repetition penalty, length penalty και diversity penalty, αλλά αυτές δεν εμπίπτουν στο αντικείμενο αυτού του προγράμματος σπουδών.

## Καλές πρακτικές

Υπάρχουν πολλές πρακτικές που μπορείτε να εφαρμόσετε για να προσπαθήσετε να πετύχετε αυτό που θέλετε. Καθώς χρησιμοποιείτε όλο και περισσότερο τα prompts, θα βρείτε το δικό σας στιλ.

Εκτός από τις τεχνικές που καλύψαμε, υπάρχουν ορισμένες καλές πρακτικές που αξίζει να έχετε υπόψη όταν χρησιμοποιείτε prompts σε ένα LLM.

Ακολουθούν ορισμένες καλές πρακτικές που αξίζει να έχετε υπόψη:

- **Ορίστε το πλαίσιο**. Το πλαίσιο έχει σημασία· όσο περισσότερα στοιχεία μπορείτε να ορίσετε, όπως τον τομέα, το θέμα κ.λπ., τόσο το καλύτερο.
- Περιορίστε την έξοδο. Αν θέλετε συγκεκριμένο αριθμό στοιχείων ή συγκεκριμένο μήκος, ορίστε το.
- **Ορίστε τόσο το τι όσο και το πώς**. Θυμηθείτε να αναφέρετε τόσο τι θέλετε όσο και πώς το θέλετε, για παράδειγμα «Δημιούργησε ένα Web API σε Python με διαδρομές για προϊόντα και πελάτες και χώρισέ το σε 3 αρχεία».
- **Χρησιμοποιήστε πρότυπα**. Συχνά, θα θέλετε να εμπλουτίσετε τα prompts σας με δεδομένα από την εταιρεία σας. Χρησιμοποιήστε πρότυπα για να το κάνετε. Τα πρότυπα μπορούν να περιέχουν μεταβλητές τις οποίες αντικαθιστάτε με πραγματικά δεδομένα.
- **Γράφετε σωστά**. Τα LLM μπορεί να σας δώσουν μια σωστή απάντηση, αλλά αν γράφετε σωστά, θα λάβετε καλύτερη απάντηση.

## Άσκηση

Από τη ρίζα του αποθετηρίου, εγκαταστήστε τις εξαρτήσεις για την άσκηση Flask και τη λύση αναφοράς.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Εκτελέστε τον αρχικό κώδικα από τη ρίζα του αποθετηρίου.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ακολουθεί κώδικας σε Python που δείχνει πώς να δημιουργήσετε ένα απλό API χρησιμοποιώντας Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Χρησιμοποιήστε έναν βοηθό τεχνητής νοημοσύνης όπως το GitHub Copilot ή το ChatGPT και εφαρμόστε την τεχνική «self-refine» για να βελτιώσετε τον κώδικα.

## Λύση

Προσπαθήστε να λύσετε την άσκηση προσθέτοντας κατάλληλα prompts στον κώδικα.

> [!TIP]
> Διατυπώστε ένα prompt που να του ζητά να κάνει βελτιώσεις· είναι καλή ιδέα να περιορίσετε τον αριθμό των βελτιώσεων. Μπορείτε επίσης να ζητήσετε να το βελτιώσει με συγκεκριμένο τρόπο, για παράδειγμα ως προς την αρχιτεκτονική, την απόδοση, την ασφάλεια κ.λπ.

[Λύση](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Αφού σταματήσετε τον διακομιστή του αρχικού κώδικα, εκτελέστε τη λύση χρησιμοποιώντας το ίδιο περιβάλλον Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Έλεγχος γνώσεων

Γιατί να χρησιμοποιήσω prompting αλυσίδας σκέψης; Δείξτε μου 1 σωστή απάντηση και 2 λανθασμένες απαντήσεις.

1. Για να διδάξω στο LLM πώς να λύνει ένα πρόβλημα.
1. Β, Για να διδάξω στο LLM να εντοπίζει σφάλματα στον κώδικα.
1. Γ, Για να δώσω εντολή στο LLM να προτείνει διαφορετικές λύσεις.

Α: 1, επειδή η αλυσίδα σκέψης αφορά την παρουσίαση στο LLM του τρόπου επίλυσης ενός προβλήματος, παρέχοντάς του μια σειρά βημάτων, καθώς και παρόμοια προβλήματα και τον τρόπο με τον οποίο επιλύθηκαν.

## 🚀 Πρόκληση

Μόλις χρησιμοποιήσατε την τεχνική self-refine στην άσκηση. Επιλέξτε οποιοδήποτε πρόγραμμα δημιουργήσατε και σκεφτείτε ποιες βελτιώσεις θα θέλατε να εφαρμόσετε σε αυτό. Τώρα χρησιμοποιήστε την τεχνική self-refine για να εφαρμόσετε τις προτεινόμενες αλλαγές. Πώς σας φάνηκε το αποτέλεσμα, καλύτερο ή χειρότερο;

## Εξαιρετική δουλειά! Συνεχίστε να μαθαίνετε

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη [συλλογή μαθημάτων μας για τη Γενετική ΤΝ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να διευρύνετε τις γνώσεις σας στη Γενετική ΤΝ!

Μεταβείτε στο Μάθημα 6, όπου θα εφαρμόσουμε τις γνώσεις μας στη Μηχανική Prompt, [δημιουργώντας εφαρμογές παραγωγής κειμένου](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->