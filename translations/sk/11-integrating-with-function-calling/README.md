# Integrácia s volaním funkcií

[![Integrácia s volaním funkcií](../../../translated_images/sk/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Doteraz ste sa v predchádzajúcich lekciách veľa naučili. Môžeme sa však ešte zlepšiť. Niektoré veci, ktoré môžeme riešiť, sú napríklad ako dosiahnuť konzistentnejší formát odpovede, aby bolo jednoduchšie s ňou ďalej pracovať. Tiež môžeme chcieť pridať dáta z iných zdrojov, aby sme ešte viac obohatili našu aplikáciu.

Vyššie spomenuté problémy sú tie, ktoré sa táto kapitola snaží riešiť.

## Úvod

Táto lekcia pokryje:

- Vysvetlí čo je volanie funkcií a na čo sa používa.
- Vytvorenie volania funkcie pomocou Azure OpenAI.
- Ako integrovať volanie funkcie do aplikácie.

## Ciele učenia

Po skončení tejto lekcie budete schopní:

- Vysvetliť účel použitia volania funkcií.
- Nastaviť volanie funkcie pomocou Azure OpenAI služby.
- Navrhnúť efektívne volania funkcií pre použitie vo vašej aplikácii.

## Scenár: Vylepšenie nášho chatbotu funkciami

Pre túto lekciu chceme vytvoriť funkciu pre naše vzdelávacie startup, ktorá umožní používateľom nájsť technické kurzy pomocou chatbota. Budeme odporúčať kurzy, ktoré zodpovedajú ich úrovni zručností, aktuálnej pozícii a záujmu o technológiu.

Na dokončenie tohto scenára použijeme kombináciu:

- `Azure OpenAI` na vytvorenie chatovacieho zážitku pre používateľa.
- `Microsoft Learn Catalog API` na pomoc používateľom nájsť kurzy na základe požiadaviek používateľa.
- `Function Calling` na spracovanie otázky používateľa a odoslanie jej do funkcie, ktorá vykoná API požiadavku.

Aby sme začali, pozrime sa, prečo by sme vôbec chceli používať volanie funkcií:

## Prečo Volanie Funkcií

Pred zavedením volania funkcií boli odpovede z LLM neštruktúrované a neboli konzistentné. Vývojári museli písať zložitý validačný kód, aby vedeli spracovať každú možnú variantu odpovede. Používatelia nemohli získať odpoveď na otázky ako „Aké je aktuálne počasie v Štokholme?“. Je to preto, že modely boli obmedzené dátumom trénovania údajov.

Volanie funkcií je funkcia služby Azure OpenAI, ktorá prekonáva nasledovné obmedzenia:

- **Konzistentný formát odpovede**. Ak môžeme lepšie kontrolovať formát odpovede, môžeme ju jednoduchšie integrovať ďalej do iných systémov.
- **Externé dáta**. Schopnosť používať dáta z iných zdrojov aplikácie v chatovacom kontexte.

## Ilustrovanie problému na príklade

> Odporúčame použiť [priložený notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), ak chcete spustiť nižšie uvedený scenár. Môžete však len čítať, pretože sa snažíme ilustrovať problém, kde funkcie môžu pomôcť tento problém vyriešiť.

Pozrime sa na príklad, ktorý ilustruje problém s formátom odpovede:

Povedzme, že chceme vytvoriť databázu údajov o študentoch, aby sme im mohli odporučiť správny kurz. Nižšie máme dva popisy študentov, ktoré sú veľmi podobné v údajoch, ktoré obsahujú.

1. Vytvorte pripojenie k nášmu zdroju Azure OpenAI:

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

   Nižšie je Python kód na nastavenie nášho pripojenia k Azure OpenAI. Pretože používame endpoint verzie v1, potrebujeme nastaviť len `api_key` a `base_url` (nie je potrebné `api_version`).

1. Vytvorenie dvoch popisov študentov pomocou premenných `student_1_description` a `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Chceme odoslať vyššie uvedené popisy študentov do LLM na rozparsovanie údajov. Tieto údaje môžu byť neskôr použité v našej aplikácii a odoslané na API alebo uložené v databáze.

1. Vytvorme dva zhodné požiadavky, v ktorých inštruujeme LLM, aké informácie nás zaujímajú:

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

   Vyššie uvedené požiadavky inštruujú LLM, aby vytiahol informácie a vrátil odpoveď vo formáte JSON.

1. Po nastavení požiadaviek a pripojenia k Azure OpenAI teraz odošleme požiadavky LLM pomocou `client.responses.create`. Uložíme požiadavku do premennej `input` a priradíme rolu `user`. Toto má napodobniť správu od používateľa do chatbota.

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

Teraz môžeme odoslať obe požiadavky LLM a prezrieť si odpoveď, ktorú dostaneme, nájdenú takto `openai_response1.output_text`.

1. Nakoniec môžeme odpoveď konvertovať do formátu JSON volaním `json.loads`:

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

   Aj keď sú požiadavky rovnaké a opisy podobné, vidíme hodnoty vlastnosti `Grades` naformátované rôzne, napríklad niekedy v formáte `3.7` alebo `3.7 GPA`.

   Tento výsledok je spôsobený tým, že LLM berie neštruktúrované dáta vo forme napísanej požiadavky a vracia tiež neštruktúrované dáta. Potrebujeme mať štruktúrovaný formát, aby sme vedeli, čo očakávať pri ukladaní alebo používaní týchto dát.

Ako teda vyriešime problém s formátovaním? Použitím volania funkcií môžeme zabezpečiť, že dostaneme späť štruktúrované dáta. Pri použití volania funkcií LLM vlastne nevolá ani nespúšťa žiadne funkcie. Namiesto toho vytvoríme štruktúru, ktorú má LLM dodržiavať vo svojich odpovediach. Potom použijeme tieto štruktúrované odpovede na určenie, ktorú funkciu spustiť v našich aplikáciách.

![tok funkcie](../../../translated_images/sk/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Následne môžeme vziať, čo vrátila funkcia, a poslať to späť do LLM. LLM potom odpovie prirodzeným jazykom na otázku používateľa.

## Prípady použitia volania funkcií

Existuje mnoho rôznych prípadov použitia, kde volania funkcií môžu zlepšiť vašu aplikáciu, ako napríklad:

- **Volanie externých nástrojov**. Chatboty sú skvelé na poskytovanie odpovedí na otázky používateľov. Použitím volania funkcií môžu chatboty použiť správy od používateľov na vykonanie určitých úloh. Napríklad študent môže požiadať chatbota: „Pošli e-mail môjmu lektorovi, že potrebujem väčšiu pomoc s týmto predmetom“. Toto môže vyvolať volanie funkcie do `send_email(to: string, body: string)`.

- **Vytváranie API alebo databázových dotazov**. Používatelia môžu nájsť informácie pomocou prirodzeného jazyka, ktorý sa konvertuje na formátovaný dotaz alebo API požiadavku. Príkladom môže byť učiteľ, ktorý požiada: „Ktorí študenti dokončili poslednú úlohu“, čo môže vyvolať volanie funkcie `get_completed(student_name: string, assignment: int, current_status: string)`.

- **Vytváranie štruktúrovaných dát**. Používatelia môžu vziať blok textu alebo CSV a použiť LLM na extrakciu dôležitých informácií. Napríklad študent môže konvertovať článok z Wikipédie o mierových dohodách na AI flashkarty. Toto je možné urobiť pomocou funkcie nazvanej `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`.

## Vytvorenie prvého volania funkcie

Proces vytvárania volania funkcie zahŕňa 3 hlavné kroky:

1. **Volanie** Responses API so zoznamom vašich funkcií (nástrojov) a správou používateľa.
2. **Čítanie** odpovede modelu na vykonanie akcie, tj. spustenie funkcie alebo API volania.
3. **Vykonanie** ďalšieho volania Responses API s odpoveďou z vašej funkcie na použitie týchto informácií pre vytvorenie odpovede používateľovi.

![priebeh LLM](../../../translated_images/sk/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 - tvorba správ

Prvým krokom je vytvoriť správu používateľa. Tá môže byť dynamicky priradená odobraním hodnoty z textového vstupu alebo môžete priradiť hodnotu tu. Ak je toto váš prvýkrát s Responses API, musíme definovať `role` a `content` správy.

`role` môže byť buď `system` (vytváranie pravidiel), `assistant` (model), alebo `user` (koncový používateľ). Pri volaní funkcií to nastavíme ako `user` s príkladom otázky.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Priradením odlišných rolí je pre LLM jasné, či to hovorí systém alebo používateľ, čo pomáha vytvárať históriu konverzácie, na ktorú sa LLM môže odvolávať.

### Krok 2 - tvorba funkcií

Ďalej definujeme funkciu a parametre tej funkcie. Tu použijeme len jednu funkciu nazvanú `search_courses`, ale môžete vytvoriť viac funkcií.

> **Dôležité**: Funkcie sú zahrnuté v systémovej správe do LLM a sú započítané do dostupného počtu tokenov.

Nižšie vytvárame funkcie ako pole položiek. Každá položka je nástroj v flat formáte Responses API s vlastnosťami `type`, `name`, `description` a `parameters`:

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

Podrobnejšie popíšme každú inštanciu funkcie:

- `name` - Meno funkcie, ktorú chceme volať.
- `description` - Popis toho, ako funkcia funguje. Je dôležité byť konkrétny a jasný.
- `parameters` - Zoznam hodnôt a formát, ktorý chcete, aby model vyprodukoval vo svojej odpovedi. Pole parametrov obsahuje položky s nasledujúcimi vlastnosťami:
  1.  `type` - Typ dát, v ktorom budú vlastnosti uložené.
  1.  `properties` - Zoznam konkrétnych hodnôt, ktoré model použije vo svojej odpovedi
      1. `name` - Kľúč je názov vlastnosti, ktorý model použije vo svojej formátovanej odpovedi, napríklad `product`.
      1. `type` - Typ dát tejto vlastnosti, napríklad `string`.
      1. `description` - Popis konkrétnej vlastnosti.

Existuje tiež voliteľná vlastnosť `required` - požadovaná vlastnosť, ktorá musí byť zahrnutá, aby sa volanie funkcie dokončilo.

### Krok 3 - Volanie funkcie

Po definovaní funkcie ju musíme zahrnúť do volania Responses API. Robíme to pridaním `tools` do požiadavky. V tomto prípade `tools=functions`.

Je tu tiež možnosť nastaviť `tool_choice` na `auto`. Znamená to, že necháme LLM rozhodnúť, ktorá funkcia sa má volať na základe správy používateľa, namiesto toho, aby sme to priradili my.

Nižšie je kód, kde voláme `client.responses.create`, všimnite si, ako nastavujeme `tools=functions` a `tool_choice="auto"` a tak dávame LLM možnosť rozhodnúť, kedy volať funkcie, ktoré mu poskytujeme:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Odpoveď teraz obsahuje položku `function_call` v `response.output` vyzerajúcu takto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tu vidíme, ako bola volaná funkcia `search_courses` a s akými argumentmi, uvedenými v vlastnosti `arguments` v JSON odpovedi.

Záver je, že LLM dokázalo nájsť dáta, ktoré zodpovedajú argumentom funkcie, keď ich extrahovalo z hodnoty poskytnutej parametru `input` v volaní Responses API. Nižšie je pripomienka hodnoty `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ako vidíte, `student`, `Azure` a `beginner` bolo extrahované z `messages` a nastavené ako vstup pre funkciu. Použitie funkcií týmto spôsobom je skvelý spôsob, ako extrahovať informácie z požiadavky, ale aj poskytnúť LLM štruktúru a mať opakovateľnú funkcionalitu.

Ďalej musíme vidieť, ako to môžeme použiť v našej aplikácii.

## Integrácia volaní funkcií do aplikácie

Po otestovaní formátovanej odpovede z LLM ju teraz môžeme integrovať do aplikácie.

### Riadenie toku

Na integráciu do našej aplikácie vykonáme nasledovné kroky:

1. Najskôr vykonáme volanie na OpenAI služby a extrahujeme položky volaní funkcií z odpovede `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Teraz definujeme funkciu, ktorá bude volať Microsoft Learn API, aby získala zoznam kurzov:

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

   Všimnite si, že teraz vytvárame reálnu Python funkciu, ktorá mapuje mená funkcií predstavené v premennej `functions`. Tiež vykonávame reálne externé API volania na získanie dát, ktoré potrebujeme. V tomto prípade voláme Microsoft Learn API na vyhľadávanie trénovacích modulov.

Dobre, vytvorili sme premenné `functions` a zodpovedajúcu Python funkciu, ako teda LLM poviem, ako tieto dve prepojiť tak, aby bola zavolaná naša Python funkcia?

1. Aby sme vedeli, či máme volať Python funkciu, musíme sa pozrieť do odpovede LLM a skontrolovať, či obsahuje položku `function_call`, a zavolať danú funkciu. Tu je, ako vykonať túto kontrolu:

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

   Tieto tri riadky zabezpečia extrakciu mena funkcie, argumentov a vykonanie volania:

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

1. Teraz odošleme aktualizovanú správu, `messages`, do LLM, aby sme dostali odpoveď v prirodzenom jazyku namiesto API JSON formátovanej odpovede.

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

## Úloha

Na pokračovanie v učení o Azure OpenAI Function Calling môžete vytvoriť:

- Viac parametrov funkcie, ktoré môžu pomôcť študentom nájsť viac kurzov.
- Vytvoriť ďalší volanie funkcie, ktoré od študenta vyžaduje viac informácií, napríklad ich materinský jazyk
- Pridať spracovanie chýb, keď volanie funkcie a/alebo volanie API nevrátia žiadne vhodné kurzy

Nápoveda: Sledujte stránku [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), aby ste videli, ako a kde sú tieto dáta dostupné.

## Skvelá práca! Pokračujte v ceste

Po dokončení tejto lekcie si prezrite náš [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste pokračovali vo zvyšovaní svojich znalostí o generatívnej umelej inteligencii!

Prejdite na Lekciu 12, kde sa pozrieme na to, ako [navrhovať UX pre AI aplikácie](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->