# Integrácia s volaním funkcií

[![Integrácia s volaním funkcií](../../../translated_images/sk/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

V predchádzajúcich lekciách ste sa už naučili pomerne veľa. Stále sa však môžeme zlepšiť. Môžeme napríklad zabezpečiť konzistentnejší formát odpovedí, aby sa s nimi dalo jednoduchšie pracovať v ďalších krokoch. Možno tiež budeme chcieť pridať údaje z iných zdrojov a ešte viac tak obohatiť našu aplikáciu.

Cieľom tejto kapitoly je vyriešiť vyššie uvedené problémy.

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

- Vysvetlenie, čo je volanie funkcií a na čo sa používa.
- Vytvorenie volania funkcie pomocou Azure OpenAI.
- Integrácia volania funkcie do aplikácie.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Vysvetliť účel používania volania funkcií.
- Nastaviť volanie funkcie pomocou služby Azure OpenAI.
- Navrhnúť efektívne volania funkcií pre konkrétny prípad použitia vašej aplikácie.

## Scenár: Vylepšenie nášho chatbota pomocou funkcií

V tejto lekcii chceme pre náš vzdelávací startup vytvoriť funkciu, ktorá používateľom umožní nájsť technické kurzy pomocou chatbota. Odporučíme im kurzy zodpovedajúce ich úrovni zručností, súčasnej pracovnej pozícii a záujmu o technológie.

Na uskutočnenie tohto scenára použijeme kombináciu:

- `Azure OpenAI` na vytvorenie konverzačného prostredia pre používateľa.
- `Microsoft Learn Catalog API` na pomoc používateľom pri hľadaní kurzov na základe ich požiadaviek.
- `Function Calling` na spracovanie používateľského dotazu a jeho odoslanie funkcii, ktorá vykoná požiadavku API.

Na úvod sa pozrime, prečo by sme vlastne chceli používať volanie funkcií:

## Prečo používať volanie funkcií

Pred zavedením volania funkcií boli odpovede LLM neštruktúrované a nekonzistentné. Vývojári museli písať zložitý overovací kód, aby dokázali spracovať každý variant odpovede. Používatelia nemohli dostať odpovede na otázky ako „Aké je aktuálne počasie v Štokholme?“. Modely totiž mali k dispozícii iba údaje, na ktorých boli natrénované.

Volanie funkcií je funkcia služby Azure OpenAI, ktorá pomáha prekonať nasledujúce obmedzenia:

- **Konzistentný formát odpovedí**. Ak dokážeme lepšie kontrolovať formát odpovede, môžeme ju jednoduchšie integrovať do ďalších systémov.
- **Externé údaje**. Možnosť používať v kontexte konverzácie údaje z iných zdrojov aplikácie.

## Znázornenie problému na príklade scenára

> Odporúčame vám použiť [priložený poznámkový blok](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ak chcete spustiť nasledujúci scenár. Môžete tiež iba čítať ďalej; pokúsime sa znázorniť problém, ktorý môžu pomôcť vyriešiť funkcie.

Pozrime sa na príklad, ktorý znázorňuje problém s formátom odpovedí:

Predstavme si, že chceme vytvoriť databázu údajov o študentoch, aby sme im mohli odporučiť vhodný kurz. Nižšie sú dva opisy študentov, ktoré obsahujú veľmi podobné údaje.

1. Vytvorte pripojenie k svojmu prostriedku Azure OpenAI:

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

   Nižšie je kód v jazyku Python na konfiguráciu pripojenia k Azure OpenAI. Keďže používame koncový bod v1, stačí nastaviť `api_key` a `base_url` (nie je `api_version` potrebné).

1. Vytvorte opisy dvoch študentov pomocou premenných `student_1_description` a `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vyššie uvedené opisy študentov chceme odoslať LLM, aby údaje analyzoval. Neskôr ich môžeme použiť v aplikácii a odoslať do rozhrania API alebo uložiť do databázy.

1. Vytvorme dve totožné výzvy, v ktorých LLM zadáme pokyn, aké informácie nás zaujímajú:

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

   Vyššie uvedené výzvy pokynú LLM, aby extrahoval informácie a vrátil odpoveď vo formáte JSON.

1. Po nastavení výziev a pripojenia k Azure OpenAI teraz odošleme výzvy LLM pomocou `client.responses.create`. Výzvu uložíme do premennej `input` a priradíme jej rolu `user`. Tým napodobníme správu, ktorú používateľ napíše chatbotovi.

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

Teraz môžeme odoslať obe požiadavky LLM a preskúmať prijaté odpovede tak, že ich získame napríklad takto `openai_response1.output_text`.

1. Nakoniec môžeme odpoveď previesť do formátu JSON zavolaním `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Odpoveď 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Odpoveď 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Hoci sú výzvy rovnaké a opisy podobné, vidíme, že hodnoty vlastnosti `Grades` sú naformátované rôzne, pretože niekedy môžeme dostať formát `3.7` alebo `3.7 GPA` napríklad.

   Je to preto, že LLM prijíma neštruktúrované údaje v podobe textovej výzvy a vracia tiež neštruktúrované údaje. Potrebujeme štruktúrovaný formát, aby sme vedeli, čo očakávať pri ukladaní alebo používaní týchto údajov

Ako teda vyriešime problém s formátovaním? Pomocou volania funkcií môžeme zabezpečiť, že dostaneme štruktúrované údaje. Pri používaní volania funkcií LLM v skutočnosti žiadne funkcie nevolá ani nespúšťa. Namiesto toho vytvoríme štruktúru, ktorú má LLM dodržať pri tvorbe odpovedí. Tieto štruktúrované odpovede potom použijeme na určenie, ktorú funkciu má naša aplikácia spustiť.

![tok funkcie](../../../translated_images/sk/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Potom môžeme vziať výstup funkcie a odoslať ho späť LLM. LLM následne odpovie prirodzeným jazykom na používateľov dotaz.

## Prípady použitia volania funkcií

Volania funkcií môžu vylepšiť aplikáciu v mnohých rôznych prípadoch, napríklad:

- **Volanie externých nástrojov**. Chatboty výborne odpovedajú na otázky používateľov. Vďaka volaniu funkcií môžu chatboty pomocou správ používateľov vykonávať určité úlohy. Študent môže napríklad požiadať chatbota: „Pošlite môjmu vyučujúcemu e-mail, že potrebujem s týmto predmetom viac pomoci.“ Tým sa môže zavolať funkcia, ktorá `send_email(to: string, body: string)`

- **Vytváranie dotazov do rozhraní API alebo databáz**. Používatelia môžu vyhľadávať informácie v prirodzenom jazyku, ktorý sa prevedie na formátovaný dotaz alebo požiadavku API. Učiteľ môže napríklad požiadať: „Ktorí študenti dokončili posledné zadanie?“, čím sa môže zavolať funkcia s názvom `get_completed(student_name: string, assignment: int, current_status: string)`

- **Vytváranie štruktúrovaných údajov**. Používatelia môžu poskytnúť blok textu alebo súbor CSV a pomocou LLM z neho extrahovať dôležité informácie. Študent môže napríklad previesť článok z Wikipédie o mierových dohodách na kartičky vytvorené pomocou AI. Dá sa to vykonať pomocou funkcie s názvom `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Vytvorenie prvého volania funkcie

Proces vytvorenia volania funkcie pozostáva z 3 hlavných krokov:

1. **Zavolanie** rozhrania Responses API so zoznamom vašich funkcií (nástrojov) a používateľskou správou.
2. **Prečítanie** odpovede modelu a vykonanie akcie, napríklad spustenie funkcie alebo volanie API.
3. **Uskutočnenie** ďalšieho volania rozhrania Responses API s odpoveďou vašej funkcie a použitie týchto informácií na vytvorenie odpovede pre používateľa.

![Tok LLM](../../../translated_images/sk/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 – vytvorenie správ

Prvým krokom je vytvorenie používateľskej správy. Môžete ju dynamicky priradiť prevzatím hodnoty z textového vstupu alebo tu priradiť hodnotu priamo. Ak s rozhraním Responses API pracujete prvýkrát, musíme definovať `role` a `content` správy.

Rola `role` môže byť buď `system` (nastavovanie pravidiel), `assistant` (pre model) alebo `user` (pre koncového používateľa). Pri volaní funkcií ju nastavíme na `user` a pridáme ukážkovú otázku.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Priradením rôznych rolí jasne určíme, či niečo hovorí systému alebo používateľ, čo pomáha vytvárať históriu konverzácie, na ktorú môže LLM nadväzovať.

### Krok 2 – vytvorenie funkcií

Ďalej definujeme funkciu a jej parametre. Použijeme tu iba jednu funkciu s názvom `search_courses` , ale môžete vytvoriť viacero funkcií.

> **Dôležité** : Funkcie sú súčasťou systémovej správy pre LLM a započítavajú sa do dostupného počtu tokenov.

Nižšie vytvoríme funkcie ako pole položiek. Každá položka je nástroj vo formáte plochého rozhrania Responses API s vlastnosťami `type`, `name`, `description` a `parameters`:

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

Nižšie si podrobnejšie opíšeme jednotlivé inštancie funkcií:

- `name` - Názov funkcie, ktorú chceme zavolať.
- `description` - Opis fungovania funkcie. Tu je dôležité byť konkrétny a jasný.
- `parameters` - Zoznam hodnôt a formát, ktoré má model vytvoriť vo svojej odpovedi. Pole parametrov obsahuje položky s nasledujúcimi vlastnosťami:
  1.  `type` - Typ údajov, v ktorom sa budú ukladať vlastnosti.
  1.  `properties` - Zoznam konkrétnych hodnôt, ktoré model použije vo svojej odpovedi
      1. `name` - Kľúč je názov vlastnosti, ktorú model použije vo formátovanej odpovedi, napríklad `product`.
      1. `type` - Typ údajov tejto vlastnosti, napríklad `string`.
      1. `description` - Opis konkrétnej vlastnosti.

K dispozícii je aj voliteľná vlastnosť `required` - vlastnosť required potrebná na dokončenie volania funkcie.

### Krok 3 – uskutočnenie volania funkcie

Po definovaní funkcie ju teraz musíme zahrnúť do volania rozhrania Responses API. Urobíme to pridaním `tools` do požiadavky. V tomto prípade `tools=functions`.

K dispozícii je aj možnosť nastaviť `tool_choice` na hodnotu `auto`. Znamená to, že necháme LLM rozhodnúť, ktorú funkciu má zavolať na základe používateľskej správy, namiesto toho, aby sme ju určili sami.

Nižšie je kód, ktorým voláme `client.responses.create`. Všimnite si, ako nastavujeme `tools=functions` a `tool_choice="auto"` a tým dávame LLM možnosť rozhodnúť, kedy zavolať funkcie, ktoré mu poskytneme:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Vrátená odpoveď teraz obsahuje položku `function_call` v časti `response.output` , ktorá vyzerá takto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tu vidíme, ako bola zavolaná funkcia `search_courses` a s akými argumentmi, uvedenými vo vlastnosti `arguments` v odpovedi JSON.

LLM dokázal nájsť záver, že údaje zodpovedajú argumentom funkcie, pretože ich extrahoval z hodnoty zadanej do parametra `input` vo volaní rozhrania Responses API. Pripomíname, že hodnota `messages` je takáto:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ako vidíte, `student`, `Azure` a `beginner` sa extrahovalo z `messages` a nastavilo ako vstup funkcie. Používanie funkcií týmto spôsobom je skvelý spôsob, ako extrahovať informácie z výzvy, ale aj poskytnúť LLM štruktúru a opakovane použiteľné funkcie.

Ďalej sa pozrieme na to, ako to použiť v našej aplikácii.

## Integrácia volaní funkcií do aplikácie

Keď sme otestovali formátovanú odpoveď LLM, môžeme ju teraz integrovať do aplikácie.

### Správa toku

Pri integrácii do aplikácie postupujme takto:

1. Najprv zavoláme službu OpenAI a z odpovede extrahujeme položky volaní funkcií. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Teraz definujeme funkciu, ktorá zavolá rozhranie Microsoft Learn API a získa zoznam kurzov:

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

   Všimnite si, že teraz vytvárame skutočnú funkciu Pythonu, ktorá zodpovedá názvom funkcií uvedeným v premennej `functions` . Vykonávame aj skutočné volania externého rozhrania API, aby sme získali potrebné údaje. V tomto prípade používame rozhranie Microsoft Learn API na vyhľadávanie školiacich modulov.

Dobre, vytvorili sme premenné `functions` a zodpovedajúcu funkciu Pythonu. Ako LLM oznámime, ako ich navzájom prepojiť, aby sa zavolala naša funkcia Pythonu?

1. Ak chceme zistiť, či treba zavolať funkciu Pythonu, musíme skontrolovať odpoveď LLM a overiť, či obsahuje položku `function_call` , a zavolať určenú funkciu. Nižšie je uvedený spôsob, ako vykonať túto kontrolu:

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

   Tieto tri riadky zabezpečia extrahovanie názvu funkcie a argumentov a jej zavolanie:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Nižšie je výstup po spustení nášho kódu:

   **Výstup**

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

1. Teraz odošleme aktualizovanú správu, `messages` LLM, aby sme dostali odpoveď v prirodzenom jazyku namiesto odpovede vo formáte JSON z rozhrania API.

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

   **Výstup**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Zadanie

Ak chcete pokračovať v učení o volaní funkcií v Azure OpenAI, môžete vytvoriť:

- Ďalšie parametre funkcie, ktoré môžu študentom pomôcť nájsť viac kurzov.
- Vytvorte ďalšie volanie funkcie, ktoré od študenta získa viac informácií, napríklad jeho rodný jazyk
- Vytvorte ošetrenie chýb pre prípad, keď volanie funkcie a/alebo volanie rozhrania API nevráti žiadne vhodné kurzy

Tip: Pozrite si [referenčnú dokumentáciu rozhrania Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) a zistite, aké údaje sú k dispozícii a kde ich nájdete.

## Skvelá práca! Pokračujte v ceste

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozvíjajte svoje znalosti generatívnej AI!

Prejdite na lekciu 12, kde sa pozrieme na to, ako [navrhovať UX pre aplikácie s AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->