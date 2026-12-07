# Tworzenie zaawansowanych promptów

[![Tworzenie zaawansowanych promptów](../../../translated_images/pl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Podsumujmy kilka wniosków z poprzedniego rozdziału:

> Inżynieria _promptów_ to proces, w którym **nakierowujemy model na bardziej trafne odpowiedzi** poprzez dostarczanie bardziej przydatnych instrukcji lub kontekstu.

Tworzenie promptów obejmuje również dwa etapy: konstruowanie promptu przez dostarczenie odpowiedniego kontekstu oraz _optymalizację_, czyli stopniowe ulepszanie promptu.

Mamy już podstawową wiedzę na temat pisania promptów, ale musimy zgłębić ten temat. W tym rozdziale przejdziemy od wypróbowywania różnych promptów do zrozumienia, dlaczego jeden prompt jest lepszy od drugiego. Dowiesz się, jak tworzyć prompty z zastosowaniem podstawowych technik, które można stosować w przypadku dowolnego LLM.

## Wprowadzenie

W tym rozdziale omówimy następujące zagadnienia:

- Rozszerzysz swoją wiedzę na temat inżynierii promptów, stosując różne techniki w swoich promptach.
- Skonfigurujesz prompty tak, aby uzyskiwać różne wyniki.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Stosować techniki inżynierii promptów, które poprawiają wyniki uzyskiwane za pomocą promptów.
- Tworzyć prompty, które dają zróżnicowane lub deterministyczne wyniki.

## Inżynieria promptów

Inżynieria promptów to proces tworzenia promptów, które dają pożądane wyniki. Inżynieria promptów to coś więcej niż samo napisanie tekstu promptu. Nie jest ona dziedziną inżynierii, lecz raczej zbiorem technik, które można zastosować, aby uzyskać pożądany wynik.

### Przykład promptu

Przyjrzyjmy się prostemu promptowi:

> Wygeneruj 10 pytań z geografii.

W tym prompcie stosujesz w rzeczywistości kilka różnych technik tworzenia promptów.

Rozłóżmy to na części.

- **Kontekst** — określasz, że pytania mają dotyczyć „geografii”.
- **Ograniczenie wyniku** — chcesz otrzymać nie więcej niż 10 pytań.

### Ograniczenia prostego promptowania

Możesz uzyskać pożądany wynik, ale nie musisz. Otrzymasz wygenerowane pytania, jednak geografia to rozległy temat i z następujących powodów możesz nie dostać tego, czego oczekujesz:

- **Rozległy temat** — nie wiesz, czy pytania będą dotyczyć państw, stolic, rzek i tak dalej.
- **Format** — co, jeśli chcesz, aby pytania były sformatowane w określony sposób?

Jak widać, podczas tworzenia promptów trzeba wziąć pod uwagę wiele kwestii.

Do tej pory przyjrzeliśmy się przykładowi prostego promptu, ale generatywna sztuczna inteligencja potrafi znacznie więcej i może pomagać osobom pracującym w różnych zawodach i branżach. Przyjrzyjmy się teraz kilku podstawowym technikom.

### Techniki tworzenia promptów

Przede wszystkim musimy zrozumieć, że promptowanie jest _wyłaniającą się_ właściwością LLM. Oznacza to, że nie jest to funkcja wbudowana w model, lecz coś, co odkrywamy, korzystając z niego.

Istnieje kilka podstawowych technik, których możemy używać do tworzenia promptów dla LLM. Przyjrzyjmy się im.

- **Promptowanie typu zero-shot**, czyli promptowanie bez przykładów, to jego najbardziej podstawowa forma. Polega na wysłaniu pojedynczego promptu z prośbą o odpowiedź od LLM, opartą wyłącznie na danych treningowych modelu.
- **Promptowanie typu few-shot**, czyli promptowanie z kilkoma przykładami, polega na naprowadzaniu LLM przez dostarczenie co najmniej jednego przykładu, na którym może się oprzeć podczas generowania odpowiedzi.
- **Łańcuch myśli** — ten rodzaj promptowania instruuje LLM, jak podzielić problem na poszczególne kroki.
- **Generowanie wiedzy** — aby poprawić odpowiedź na prompt, możesz dodatkowo dostarczyć wygenerowane fakty lub wiedzę.
- **Od najprostszego do najtrudniejszego** — podobnie jak w przypadku łańcucha myśli, technika ta polega na podzieleniu problemu na serię kroków, a następnie poproszeniu o wykonanie ich po kolei.
- **Samodoskonalenie** — technika ta polega na krytycznej ocenie wyniku LLM, a następnie poproszeniu go o ulepszenie odpowiedzi.
- **Promptowanie majeutyczne**. Chodzi tu o upewnienie się, że odpowiedź LLM jest poprawna, poprzez poproszenie go o wyjaśnienie różnych jej części. Jest to forma samodoskonalenia.

### Promptowanie typu zero-shot

Ten styl promptowania jest bardzo prosty i polega na użyciu pojedynczego promptu. Prawdopodobnie właśnie z niego korzystasz, rozpoczynając naukę o LLM. Oto przykład:

- Prompt: „Czym jest algebra?”
- Odpowiedź: „Algebra to dział matematyki zajmujący się symbolami matematycznymi oraz zasadami manipulowania tymi symbolami”.

### Promptowanie typu few-shot

Ten styl promptowania pomaga modelowi, dostarczając mu kilka przykładów wraz z poleceniem. Polega na użyciu pojedynczego promptu z dodatkowymi danymi dotyczącymi konkretnego zadania. Oto przykład:

- Prompt: „Napisz wiersz w stylu Szekspira. Oto kilka przykładów sonetów szekspirowskich.:
  Sonet 18: „Czy mam cię porównać do letniego dnia? Jesteś piękniejsza i bardziej łagodna...”
  Sonet 116: „Niechaj nie będzie przeszkód dla związku prawdziwych serc. Miłość nie jest miłością, jeśli zmienia się, gdy napotyka zmianę...”
  Sonet 132: „Kocham twe oczy, a one, jakby litując się nade mną, wiedzą, że twe serce dręczy mnie pogardą,...”
  A teraz napisz sonet o pięknie księżyca”.
- Odpowiedź: „Na niebie księżyc cicho lśni, srebrzystym blaskiem rzuca łagodny czar,...”

Przykłady dostarczają LLM kontekstu, formatu lub stylu pożądanego wyniku. Pomagają modelowi zrozumieć konkretne zadanie oraz generować dokładniejsze i bardziej trafne odpowiedzi.

### Łańcuch myśli

Łańcuch myśli to bardzo interesująca technika, która polega na przeprowadzeniu LLM przez serię kolejnych kroków. Jej założeniem jest instruowanie LLM w taki sposób, aby rozumiał, jak coś zrobić. Rozważmy poniższy przykład z zastosowaniem łańcucha myśli i bez niego:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odpowiada 5, co jest niepoprawne. Prawidłowa odpowiedź to 1 jabłko, zgodnie z obliczeniem (5 -3 -2 + 1 = 1).

Jak więc nauczyć LLM poprawnego wykonania tego zadania?

Spróbujmy użyć łańcucha myśli. Zastosowanie tej techniki polega na tym, że:

1. Podajemy LLM podobny przykład.
1. Pokazujemy obliczenie i wyjaśniamy, jak wykonać je poprawnie.
1. Podajemy oryginalny prompt.

Oto jak to zrobić:

- Prompt: „Lisa ma 7 jabłek, wyrzuca 1 jabłko, daje 4 jabłka Bartowi, a Bart oddaje jej jedno:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ma 5 jabłek, wyrzuca 3 jabłka, daje 2 Bobowi, a Bob oddaje jej jedno. Ile jabłek ma Alice?”
  Odpowiedź: 1

Zwróć uwagę, że piszemy znacznie dłuższy prompt, dodając kolejny przykład, obliczenie, a następnie oryginalny prompt. Dzięki temu otrzymujemy poprawną odpowiedź: 1.

Jak widać, łańcuch myśli to bardzo skuteczna technika.

### Generowanie wiedzy

Często podczas tworzenia promptu chcesz skorzystać z danych własnej firmy. Chcesz, aby część promptu pochodziła z firmy, a druga część zawierała właściwe polecenie, które cię interesuje.

Oto przykład tego, jak może wyglądać prompt w branży ubezpieczeniowej:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Jak widać powyżej, prompt jest konstruowany przy użyciu szablonu. Szablon zawiera kilka zmiennych, oznaczonych przez `{{variable}}`, które zostaną zastąpione rzeczywistymi wartościami z interfejsu API firmy.

Oto przykład tego, jak może wyglądać prompt po zastąpieniu zmiennych treścią pochodzącą z firmy:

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

Uruchomienie tego promptu w LLM da odpowiedź podobną do tej:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Jak widać, LLM sugeruje również ubezpieczenie na życie, czego nie powinien robić. Ten wynik wskazuje, że musimy zoptymalizować prompt, zmieniając go tak, aby wyraźniej określić, co może on uwzględniać. Po kilku próbach i błędach otrzymujemy następujący prompt:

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

Zwróć uwagę, że dodanie słów _type_ i _cost_, a także użycie słowa kluczowego _restrict_ pomaga LLM zrozumieć, czego chcemy.

Otrzymujemy teraz następującą odpowiedź:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Ten przykład pokazuje, że nawet jeśli stosujemy podstawową technikę, taką jak _generowanie wiedzy_, w większości przypadków nadal musimy zoptymalizować prompt, aby uzyskać pożądany wynik.

### Od najprostszego do najtrudniejszego

Pomysł stojący za promptowaniem od najprostszego do najtrudniejszego polega na podzieleniu większego problemu na podproblemy. W ten sposób pomagasz naprowadzić LLM na to, jak „pokonać” większy problem. Dobrym przykładem może być analiza danych, w której możesz poprosić LLM o podzielenie problemu w następujący sposób:

> Prompt: Jak przeprowadzić analizę danych w 5 krokach?

Twój asystent AI odpowie:

1. Zbierz dane
1. Oczyść dane
1. Przeanalizuj dane
1. Przedstaw dane na wykresie
1. Zaprezentuj dane

### Samodoskonalenie: krytyczna ocena wyników

Nie można ufać wynikom generatywnej sztucznej inteligencji i LLM. Trzeba je weryfikować. W końcu LLM przedstawia tylko to, co z największym prawdopodobieństwem powinno powiedzieć jako następne, a nie to, co jest poprawne. Dlatego warto poprosić LLM o krytyczną ocenę własnej odpowiedzi — prowadzi nas to do techniki samodoskonalenia.

Polega ona na wykonaniu następujących kroków:

1. Początkowy prompt z prośbą do LLM o rozwiązanie problemu
1. LLM odpowiada
1. Krytycznie oceniasz odpowiedź i prosisz AI o jej ulepszenie
1. LLM odpowiada ponownie, tym razem uwzględniając krytyczną ocenę i proponując znalezione rozwiązania

Możesz powtarzać ten proces dowolną liczbę razy.

Oto przykład zastosowania tej techniki:

> Prompt: „Utwórz internetowe API w Pythonie z trasami products i customers”

Odpowiedź AI:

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

> Prompt: zaproponuj 3 ulepszenia powyższego kodu

Odpowiedź AI:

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

Jak widać, powyższa odpowiedź AI ulepsza pierwszy zaproponowany kod dzięki krytycznej ocenie pierwszej odpowiedzi.

### Promptowanie majeutyczne

Promptowanie majeutyczne to technika podobna do samodoskonalenia, ale polega raczej na proszeniu LLM o wyjaśnienie własnej odpowiedzi. Jej celem jest ograniczenie niespójności w wynikach LLM, aby upewnić się, że dochodzi on do poprawnej odpowiedzi. Postępuj zgodnie z następującymi krokami:

1. Poproś LLM o odpowiedź na pytanie
1. Poproś LLM o dokładniejsze wyjaśnienie każdej części odpowiedzi.
1. Jeśli pojawią się niespójności, odrzuć niespójne części.

Powtarzaj kroki 2 i 3, aż omówisz wszystkie części i uznasz odpowiedź za zadowalającą.

Oto przykładowy prompt:

> prompt: Jak mogę stworzyć 5-etapowy plan kryzysowy, aby ograniczyć skutki pandemii?
> Odpowiedź LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Zidentyfikowano 5 kroków, ale czy możemy ustalić, czy są poprawne? Poprośmy LLM o wyjaśnienie każdego kroku:

> prompt: Wyjaśnij dokładniej pierwszy krok. Jakie zagrożenia wiążą się z pandemią?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Na tym etapie chcemy się upewnić, że LLM ma rację, dlatego prosimy go o dokładniejsze wyjaśnienie pierwszego zagrożenia i sprawdzamy, czy odpowiedź jest spójna z powyższą:

> prompt: Jakie jest największe zagrożenie związane z pandemią i dlaczego?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Jakie są dwa największe zagrożenia związane z pandemią?

```text
The two biggest risks are loss of life and loss of business.
```

Na tym etapie LLM jest spójny i wymienia „życie” oraz „biznes” jako dwa największe zagrożenia. Możemy teraz przejść do następnego kroku i mieć dość dużą pewność. Nie powinniśmy jednak ślepo ufać LLM — zawsze należy weryfikować wyniki.

## Zmienność wyników

LLM z natury są niedeterministyczne, co oznacza, że za każdym razem, gdy uruchomisz ten sam prompt, otrzymasz inne wyniki. Wypróbuj na przykład następujący prompt:

> „Wygeneruj kod internetowego API w Pythonie”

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

Ponowne uruchomienie tego samego promptu generuje nieco inną odpowiedź:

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

> Czy zróżnicowane wyniki stanowią więc problem?

To zależy od tego, co próbujesz osiągnąć. Jeśli chcesz uzyskać konkretną odpowiedź, to jest to problem. Jeśli akceptujesz zróżnicowane wyniki, na przykład „Wygeneruj dowolne 3 pytania z geografii”, to nie stanowi to problemu.

### Użycie parametru temperature do uzyskiwania zróżnicowanych wyników

Dobrze, ustaliliśmy, że chcemy ograniczyć wyniki, aby były bardziej przewidywalne, czyli bardziej deterministyczne. Jak to zrobić?

Parametr temperature przyjmuje wartość od 0 do 1, gdzie 0 oznacza największy determinizm, a 1 — największe zróżnicowanie. Wartość domyślna wynosi 0,7. Zobaczmy, co się stanie, gdy dwukrotnie uruchomimy ten sam prompt z wartością temperature ustawioną na 0,1:

> „Wygeneruj kod internetowego API w Pythonie”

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

Ponowne uruchomienie promptu daje następujący wynik:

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

Te dwa wyniki różnią się tylko nieznacznie. Tym razem zróbmy odwrotnie i ustawmy wartość temperature na 0,9:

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

a druga próba z wartością temperature ustawioną na 0,9:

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

Jak widać, wyniki są maksymalnie zróżnicowane.

> Uwaga: istnieje więcej parametrów, których możesz użyć do zmiany wyników, takich jak top-k, top-p, kara za powtarzanie, kara za długość i kara za różnorodność, ale wykraczają one poza zakres tego materiału.

## Dobre praktyki

Istnieje wiele praktyk, które możesz zastosować, aby spróbować uzyskać to, czego chcesz. W miarę coraz częstszego korzystania z promptów wypracujesz własny styl.

Oprócz omówionych technik warto pamiętać o kilku dobrych praktykach podczas tworzenia promptów dla LLM.

Oto kilka dobrych praktyk, które warto wziąć pod uwagę:

- **Określ kontekst**. Kontekst ma znaczenie; im więcej szczegółów podasz, takich jak dziedzina, temat itp., tym lepiej.
- Ogranicz wynik. Jeśli chcesz uzyskać określoną liczbę elementów lub konkretną długość, określ to.
- **Określ zarówno co, jak i jak**. Pamiętaj, by wspomnieć zarówno, czego chcesz, jak i w jaki sposób chcesz to uzyskać, na przykład „Utwórz internetowe API w Pythonie z trasami products i customers, podziel je na 3 pliki”.
- **Używaj szablonów**. Często będziesz chcieć wzbogacić prompty o dane z firmy. Użyj do tego szablonów. Szablony mogą zawierać zmienne, które zastąpisz rzeczywistymi danymi.
- **Pisz poprawnie**. LLM może udzielić poprawnej odpowiedzi, ale jeśli będziesz pisać poprawnie, uzyskasz lepszą odpowiedź.

## Zadanie

Zainstaluj zależności do zadania z Flaskiem oraz rozwiązania referencyjnego z poziomu katalogu głównego repozytorium.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Uruchom wersję startową z poziomu katalogu głównego repozytorium.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Oto kod w Pythonie pokazujący, jak zbudować proste API przy użyciu Flaska:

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

Użyj asystenta AI, takiego jak GitHub Copilot lub ChatGPT, i zastosuj technikę „self-refine”, aby ulepszyć kod.

## Rozwiązanie

Spróbuj rozwiązać zadanie, dodając do kodu odpowiednie prompty.

> [!TIP]
> Sformułuj prompt z prośbą o ulepszenie; warto ograniczyć liczbę zmian. Możesz też poprosić o ulepszenie w określony sposób, na przykład pod kątem architektury, wydajności, bezpieczeństwa itp.

[Rozwiązanie](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zatrzymaniu serwera wersji startowej uruchom rozwiązanie w tym samym środowisku Pythona.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Sprawdzenie wiedzy

Dlaczego warto używać promptów łańcucha myśli? Pokaż mi 1 poprawną odpowiedź i 2 niepoprawne odpowiedzi.

1. Aby nauczyć LLM, jak rozwiązywać problem.
1. B, Aby nauczyć LLM znajdowania błędów w kodzie.
1. C, Aby polecić LLM wymyślenie różnych rozwiązań.

A: 1, ponieważ łańcuch myśli polega na pokazaniu LLM, jak rozwiązać problem, poprzez podanie mu serii kroków oraz podobnych problemów i sposobu ich rozwiązania.

## 🚀 Wyzwanie

W zadaniu właśnie użyłeś techniki self-refine. Wybierz dowolny zbudowany przez siebie program i zastanów się, jakie ulepszenia chcesz w nim wprowadzić. Następnie użyj techniki self-refine, aby zastosować proponowane zmiany. Co sądzisz o wyniku — jest lepszy czy gorszy?

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zajrzyj do naszej [kolekcji materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej poszerzać swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 6, w której zastosujemy naszą wiedzę z zakresu inżynierii promptów, [tworząc aplikacje do generowania tekstu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->