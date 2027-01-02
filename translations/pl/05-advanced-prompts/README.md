# Tworzenie zaawansowanych promptów

[![Tworzenie zaawansowanych promptów](../../../translated_images/pl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Podsumujmy kilka wniosków z poprzedniego rozdziału:

> Inżynieria _promptów_ to proces, za pomocą którego **kierujemy model ku bardziej trafnym odpowiedziom** dostarczając bardziej użyteczne instrukcje lub kontekst.

Istnieją również dwa etapy tworzenia promptów: konstruowanie promptu przez dostarczenie odpowiedniego kontekstu oraz _optymalizacja_, czyli stopniowe ulepszanie promptu.

Na tym etapie znamy już podstawy pisania promptów, ale musimy zgłębić ten temat. W tym rozdziale przejdziemy od wypróbowywania różnych promptów do zrozumienia, dlaczego jeden prompt jest lepszy od drugiego. Nauczysz się tworzyć prompty z wykorzystaniem podstawowych technik, które można stosować w przypadku dowolnego LLM.

## Wprowadzenie

W tym rozdziale omówimy następujące zagadnienia:

- Poszerz swoją wiedzę z zakresu inżynierii promptów, stosując różne techniki w swoich promptach.
- Konfigurowanie promptów w celu uzyskania zróżnicowanych wyników.

## Cele nauki

Po ukończeniu tej lekcji będziesz potrafić:

- Stosować techniki inżynierii promptów, które poprawiają wyniki uzyskiwane za pomocą promptów.
- Tworzyć prompty generujące zróżnicowane lub deterministyczne wyniki.

## Inżynieria promptów

Inżynieria promptów to proces tworzenia promptów, które zapewniają pożądany rezultat. To coś więcej niż samo napisanie tekstowego promptu. Inżynieria promptów nie jest dziedziną inżynierii, lecz raczej zestawem technik, które można stosować, aby uzyskać pożądany rezultat.

### Przykład promptu

Weźmy prosty prompt, taki jak ten:

> Wygeneruj 10 pytań z geografii.

W tym prompcie stosujesz w rzeczywistości kilka różnych technik tworzenia promptów.

Przyjrzyjmy się temu bliżej.

- **Kontekst**, określasz, że pytania mają dotyczyć „geografii”.
- **Ograniczenie wyniku**, chcesz otrzymać najwyżej 10 pytań.

### Ograniczenia prostego tworzenia promptów

Możesz uzyskać pożądany rezultat, ale nie musisz. Otrzymasz wygenerowane pytania, ale geografia to szeroki temat, więc z następujących powodów możesz nie dostać tego, czego oczekujesz:

- **Szeroki temat**, nie wiadomo, czy pytania będą dotyczyć państw, stolic, rzek i tym podobnych zagadnień.
- **Format**, a co, jeśli chcesz, aby pytania miały określony format?

Jak widać, podczas tworzenia promptów trzeba wziąć pod uwagę wiele kwestii.

Do tej pory widzieliśmy przykład prostego promptu, ale generatywna sztuczna inteligencja może znacznie bardziej wspierać osoby pracujące w różnych rolach i branżach. Przyjrzyjmy się teraz kilku podstawowym technikom.

### Techniki tworzenia promptów

Najpierw musimy zrozumieć, że tworzenie promptów jest _właściwością emergentną_ LLM, co oznacza, że nie jest to funkcja wbudowana w model, lecz coś, co odkrywamy podczas korzystania z niego.

Istnieje kilka podstawowych technik, których możemy użyć do tworzenia promptów dla LLM. Przyjrzyjmy się im.

- **Tworzenie promptów zero-shot**, to najbardziej podstawowa forma tworzenia promptów. Polega na użyciu pojedynczego promptu z prośbą o odpowiedź od LLM, opartą wyłącznie na danych treningowych modelu.
- **Tworzenie promptów few-shot**, ten rodzaj tworzenia promptów ukierunkowuje LLM, dostarczając mu co najmniej jeden przykład, na którym może się oprzeć podczas generowania odpowiedzi.
- **Łańcuch myśli**, ten rodzaj promptowania pokazuje LLM, jak rozłożyć problem na poszczególne kroki.
- **Wiedza wygenerowana**, aby poprawić odpowiedź na prompt, możesz dodatkowo dostarczyć wygenerowane fakty lub wiedzę.
- **Od najprostszego do najtrudniejszego**, podobnie jak w przypadku łańcucha myśli, technika ta polega na rozłożeniu problemu na serię kroków, a następnie poleceniu wykonania ich po kolei.
- **Samodoskonalenie**, ta technika polega na krytycznej ocenie wyniku LLM, a następnie poproszeniu go o jego ulepszenie.
- **Promptowanie majeutyczne**. Chodzi tu o upewnienie się, że odpowiedź LLM jest poprawna, dlatego prosisz go o wyjaśnienie różnych jej części. To forma samodoskonalenia.

### Tworzenie promptów zero-shot

Ten styl tworzenia promptów jest bardzo prosty i polega na użyciu pojedynczego promptu. Prawdopodobnie właśnie z niego korzystasz, rozpoczynając naukę o LLM. Oto przykład:

- Prompt: „Czym jest algebra?”
- Odpowiedź: „Algebra to gałąź matematyki zajmująca się symbolami matematycznymi i zasadami przekształcania tych symboli”.

### Tworzenie promptów few-shot

Ten styl tworzenia promptów pomaga modelowi, dostarczając mu kilka przykładów wraz z poleceniem. Składa się z pojedynczego promptu uzupełnionego o dane dotyczące konkretnego zadania. Oto przykład:

- Prompt: „Napisz wiersz w stylu Szekspira. Oto kilka przykładów sonetów Szekspira:
  Sonet 18: „Czy mam cię porównać do letniego dnia? Jesteś piękniejsza i łagodniejsza...”
  Sonet 116: „Niech nie będzie przeszkód dla związku prawdziwych dusz. Miłość nie jest miłością, jeśli zmienia się, gdy napotyka zmianę...”
  Sonet 132: „Kocham twe oczy, a one, jakby litując się nade mną, wiedząc, że twe serce dręczy mnie pogardą...”
  A teraz napisz sonet o pięknie księżyca”.
- Odpowiedź: „Na niebie księżyc łagodnie lśni, srebrzystym światłem roztaczając swój subtelny czar...”

Przykłady dostarczają LLM kontekstu, formatu lub stylu oczekiwanego wyniku. Pomagają modelowi zrozumieć konkretne zadanie oraz generować trafniejsze i dokładniejsze odpowiedzi.

### Łańcuch myśli

Łańcuch myśli to bardzo interesująca technika, która polega na przeprowadzeniu LLM przez serię kroków. Jej istotą jest przekazanie instrukcji w taki sposób, aby model zrozumiał, jak coś zrobić. Rozważmy poniższy przykład z użyciem łańcucha myśli i bez niego:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM podaje odpowiedź 5, która jest niepoprawna. Prawidłowa odpowiedź to 1 jabłko, co wynika z obliczenia (5 -3 -2 + 1 = 1).

Jak zatem nauczyć LLM poprawnego rozwiązania tego zadania?

Wypróbujmy łańcuch myśli. Zastosowanie tej techniki oznacza, że:

1. Podajemy LLM podobny przykład.
1. Pokazujemy obliczenia i wyjaśniamy, jak wykonać je poprawnie.
1. Podajemy pierwotny prompt.

Oto jak to zrobić:

- Prompt: „Lisa ma 7 jabłek, wyrzuca 1 jabłko, daje 4 jabłka Bartowi, a Bart oddaje jej jedno:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicja ma 5 jabłek, wyrzuca 3 jabłka, daje 2 Bobowi, a Bob oddaje jej jedno. Ile jabłek ma Alicja?”
  Odpowiedź: 1

Zwróć uwagę, że tworzymy znacznie dłuższe prompty: podajemy kolejny przykład, wykonujemy obliczenia, a następnie przedstawiamy pierwotny prompt. Dzięki temu uzyskujemy poprawną odpowiedź: 1.

Jak widać, łańcuch myśli to bardzo skuteczna technika.

### Wiedza wygenerowana

Często podczas tworzenia promptu chcesz wykorzystać dane własnej firmy. Część promptu powinna pochodzić z firmowych danych, a druga część stanowić właściwe pytanie, które chcesz zadać.

Oto przykład promptu, który możesz utworzyć, jeśli działasz w branży ubezpieczeniowej:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Powyżej widać, jak prompt jest konstruowany z użyciem szablonu. Szablon zawiera wiele zmiennych oznaczonych jako `{{variable}}`, które zostaną zastąpione rzeczywistymi wartościami z interfejsu API firmy.

Oto przykład tego, jak może wyglądać prompt po zastąpieniu zmiennych treścią pochodzącą z firmowych danych:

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

Jak widać, model sugeruje również ubezpieczenie na życie, którego nie powinien proponować. Ten wynik wskazuje, że musimy zoptymalizować prompt i wyraźniej określić, na co może zezwalać. Po kilku próbach i błędach _prób i błędów_, otrzymujemy następujący prompt:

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

Zwróć uwagę, że dodanie słowa _typ_ oraz _koszt_ a także użycie słowa kluczowego _ogranicz_ pomaga LLM zrozumieć, czego oczekujemy.

Teraz otrzymujemy następującą odpowiedź:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Celem tego przykładu było pokazanie, że nawet jeśli korzystamy z podstawowej techniki, takiej jak _wiedza wygenerowana_, w większości przypadków nadal musimy zoptymalizować prompt, aby uzyskać pożądany rezultat.

### Od najprostszego do najtrudniejszego

Idea promptowania od najprostszego do najtrudniejszego polega na rozłożeniu większego problemu na mniejsze podproblemy. Dzięki temu pomagasz LLM zrozumieć, jak „uporać się” z większym problemem. Dobrym przykładem może być nauka o danych, gdzie możesz poprosić LLM o podzielenie problemu w następujący sposób:

> Prompt: Jak przeprowadzić analizę danych w 5 krokach?

Asystent AI odpowie:

1. Zbieranie danych
1. Czyszczenie danych
1. Analiza danych
1. Tworzenie wykresów
1. Prezentacja danych

### Samodoskonalenie: krytyczna ocena wyników

Nie można ufać wynikom generowanym przez AI i LLM — trzeba je weryfikować. W końcu LLM przedstawia to, co najprawdopodobniej powie jako następne, a nie to, co jest poprawne. Dlatego warto poprosić LLM o krytyczną ocenę własnej odpowiedzi. Prowadzi nas to do techniki samodoskonalenia.

Polega ona na wykonaniu następujących kroków:

1. Początkowy prompt z prośbą do LLM o rozwiązanie problemu
1. LLM udziela odpowiedzi
1. Krytykujesz odpowiedź i prosisz AI o jej ulepszenie
1. LLM odpowiada ponownie, tym razem uwzględniając krytykę i proponując opracowane przez siebie rozwiązania

Możesz powtarzać ten proces dowolną liczbę razy.

Oto przykład zastosowania tej techniki:

> Prompt: „Utwórz Web API w Pythonie z trasami products i customers”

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

Promptowanie majeutyczne to technika podobna do samodoskonalenia, ale polega raczej na proszeniu LLM o wyjaśnienie własnego rozumowania. Jej celem jest ograniczenie niespójności w wynikach LLM i upewnienie się, że model dochodzi do poprawnej odpowiedzi. Należy postępować według następujących kroków:

1. Poproś LLM o odpowiedź na pytanie.
1. Poproś LLM o dokładniejsze wyjaśnienie każdej części odpowiedzi.
1. Jeśli występują niespójności, odrzuć niespójne części.

Powtarzaj kroki 2 i 3, aż przejdziesz przez wszystkie części i uznasz odpowiedź za zadowalającą.

Oto przykładowy prompt:

> prompt: Jak w 5 krokach opracować plan kryzysowy ograniczający skutki pandemii?
> Odpowiedź LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Model wskazał 5 kroków, ale czy możemy ustalić, czy są poprawne? Poprośmy LLM o wyjaśnienie każdego kroku:

> prompt: Wyjaśnij dokładniej pierwszy krok. Jakie zagrożenia wiążą się z pandemią?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Na tym etapie chcemy upewnić się, że LLM ma rację, więc prosimy go o dokładniejsze wyjaśnienie pierwszego zagrożenia i sprawdzamy, czy jest ono zgodne z wcześniejszą odpowiedzią:

> prompt: Jakie jest największe zagrożenie podczas pandemii i dlaczego?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Jakie są dwa największe zagrożenia podczas pandemii?

```text
The two biggest risks are loss of life and loss of business.
```

Na tym etapie odpowiedź LLM jest spójna i wskazuje „życie” oraz „biznes” jako dwa najważniejsze zagrożenia. Możemy teraz przejść do następnego kroku z dość dużą pewnością. Nie powinniśmy jednak ślepo ufać LLM — zawsze należy weryfikować wyniki.

## Zróżnicuj wyniki

LLM-y są z natury niedeterministyczne, co oznacza, że za każdym razem, gdy uruchomisz ten sam prompt, otrzymasz inny wynik. Spróbuj na przykład użyć następującego promptu:

> „Wygeneruj kod Web API w Pythonie”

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

> Czy zróżnicowane wyniki stanowią problem?

To zależy od tego, co chcesz osiągnąć. Jeśli oczekujesz konkretnej odpowiedzi, to jest to problem. Jeśli akceptujesz zróżnicowane wyniki, na przykład „Wygeneruj dowolne 3 pytania z geografii”, problem nie występuje.

### Zmienianie wyników za pomocą parametru temperature

Dobrze, ustaliliśmy, że chcemy ograniczyć wyniki, aby były bardziej przewidywalne, czyli deterministyczne. Jak to zrobić?

Temperature to wartość z zakresu od 0 do 1, gdzie 0 oznacza najwyższy stopień determinizmu, a 1 — największe zróżnicowanie. Wartość domyślna wynosi 0,7. Zobaczmy, co się stanie, gdy dwukrotnie uruchomimy ten sam prompt z parametrem temperature ustawionym na 0,1:

> „Wygeneruj kod Web API w Pythonie”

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

Te dwa wyniki różnią się tylko nieznacznie. Tym razem zróbmy coś przeciwnego i ustawmy parametr temperature na 0,9:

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

a następnie podejmijmy drugą próbę z wartością parametru temperature równą 0,9:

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

Jak widać, wyniki są skrajnie różne.

> Pamiętaj, że istnieją też inne parametry, które możesz zmienić, aby zróżnicować wyniki, takie jak top-k, top-p, repetition penalty, length penalty i diversity penalty, ale wykraczają one poza zakres tego programu nauczania.

## Dobre praktyki

Istnieje wiele praktyk, które możesz zastosować, aby spróbować uzyskać to, czego chcesz. W miarę częstszego korzystania z promptów wypracujesz własny styl.

Oprócz omówionych technik warto wziąć pod uwagę kilka dobrych praktyk dotyczących tworzenia promptów dla LLM.

Oto kilka dobrych praktyk, które warto wziąć pod uwagę:

- **Określ kontekst**. Kontekst ma znaczenie — im więcej szczegółów podasz, na przykład dotyczących dziedziny czy tematu, tym lepiej.
- Ogranicz wynik. Jeśli chcesz uzyskać określoną liczbę elementów lub tekst o konkretnej długości, określ to.
- **Określ zarówno, czego chcesz, jak i w jaki sposób**. Pamiętaj, aby wspomnieć zarówno o tym, czego chcesz, jak i o tym, w jaki sposób ma to zostać wykonane, na przykład: „Utwórz internetowe API w Pythonie z trasami products i customers, podziel je na 3 pliki”.
- **Korzystaj z szablonów**. Często warto wzbogacić prompty o dane z Twojej firmy. Możesz w tym celu użyć szablonów. Szablony mogą zawierać zmienne, które zastąpisz rzeczywistymi danymi.
- **Pisz poprawnie**. LLM może udzielić poprawnej odpowiedzi, ale jeśli piszesz poprawnie, uzyskasz lepszy wynik.

## Zadanie

W katalogu głównym repozytorium zainstaluj zależności wymagane do wykonania zadania z Flaska oraz uruchomienia rozwiązania referencyjnego.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Uruchom aplikację startową z katalogu głównego repozytorium.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Oto kod w Pythonie pokazujący, jak utworzyć proste API przy użyciu Flaska:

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
> Sformułuj prompt z prośbą o wprowadzenie ulepszeń. Warto ograniczyć ich liczbę. Możesz też poprosić o ulepszenie w konkretny sposób, na przykład pod kątem architektury, wydajności czy bezpieczeństwa.

[Rozwiązanie](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zatrzymaniu serwera aplikacji startowej uruchom rozwiązanie w tym samym środowisku Pythona.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Sprawdź swoją wiedzę

Dlaczego warto stosować promptowanie łańcuchem myśli? Pokaż mi 1 poprawną odpowiedź i 2 niepoprawne odpowiedzi.

1. Aby nauczyć LLM, jak rozwiązać problem.
1. B, aby nauczyć LLM wykrywania błędów w kodzie.
1. C, aby polecić LLM wymyślenie różnych rozwiązań.

A: 1, ponieważ łańcuch myśli polega na pokazaniu LLM, jak rozwiązać problem, przez przedstawienie serii kroków oraz podobnych problemów i sposobów ich rozwiązania.

## 🚀 Wyzwanie

W zadaniu użyto techniki self-refine. Wybierz dowolny utworzony przez siebie program i zastanów się, jakie ulepszenia warto w nim wprowadzić. Następnie zastosuj technikę self-refine, aby wprowadzić zaproponowane zmiany. Co sądzisz o wyniku — jest lepszy czy gorszy?

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów edukacyjnych dotyczących generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i dalej rozwijaj swoją wiedzę na temat generatywnej AI!

Przejdź do Lekcji 6, gdzie wykorzystamy naszą wiedzę z zakresu inżynierii promptów, tworząc [aplikacje do generowania tekstu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->