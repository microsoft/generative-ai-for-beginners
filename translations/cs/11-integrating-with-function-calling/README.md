# Integrace s voláním funkcí

[![Integrace s voláním funkcí](../../../translated_images/cs/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

V předchozích lekcích jste se toho už hodně naučili. Můžeme se ale ještě zlepšit. Některé věci, kterým se můžeme věnovat, jsou například to, jak zajistit konzistentnější formát odpovědí, aby se s nimi dalo snadněji pracovat v dalších krocích. Také můžeme chtít přidat data z jiných zdrojů, abychom naši aplikaci ještě více obohatili.

Tato kapitola se věnuje výše uvedeným problémům.

## Úvod

Tato lekce se bude věnovat:

- Vysvětlení, co je volání funkcí a k čemu se používá.
- Vytvoření volání funkce pomocí Azure OpenAI.
- Integraci volání funkce do aplikace.

## Cíle lekce

Na konci této lekce budete umět:

- Vysvětlit účel používání volání funkcí.
- Nastavit volání funkce pomocí služby Azure OpenAI.
- Navrhnout efektivní volání funkcí pro konkrétní použití vaší aplikace.

## Scénář: Vylepšení našeho chatbota pomocí funkcí

V této lekci chceme pro náš vzdělávací startup vytvořit funkci, která uživatelům umožní pomocí chatbota vyhledávat technické kurzy. Doporučíme kurzy odpovídající jejich úrovni dovedností, současné pracovní pozici a zájmu o technologie.

K vyřešení tohoto scénáře použijeme kombinaci:

- `Azure OpenAI` k vytvoření chatovacího prostředí pro uživatele.
- `Microsoft Learn Catalog API` k tomu, aby uživatelům pomohla najít kurzy na základě jejich požadavku.
- `Function Calling` k předání dotazu uživatele funkci, která odešle požadavek API.

Začněme tím, že se podíváme, proč bychom vůbec chtěli používat volání funkcí:

## Proč používat volání funkcí

Před zavedením volání funkcí byly odpovědi LLM nestrukturované a nekonzistentní. Vývojáři museli psát složitý ověřovací kód, aby měli jistotu, že dokážou zpracovat každou variantu odpovědi. Uživatelé nemohli získat odpovědi na otázky jako „Jaké je aktuální počasí ve Stockholmu?“. Bylo to proto, že modely byly omezeny na data, na kterých byly natrénovány.

Volání funkcí je funkce služby Azure OpenAI, která pomáhá překonat následující omezení:

- **Konzistentní formát odpovědi**. Pokud dokážeme lépe řídit formát odpovědi, můžeme ji snadněji integrovat do dalších systémů.
- **Externí data**. Možnost používat v kontextu chatu data z jiných zdrojů aplikace.

## Znázornění problému na příkladu

> Pokud si chcete níže uvedený scénář vyzkoušet, doporučujeme použít [přiložený notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst). Můžete také jen číst dál; pokusíme se ukázat problém, který mohou funkce pomoci vyřešit.

Podívejme se na příklad, který ukazuje problém s formátem odpovědi:

Představme si, že chceme vytvořit databázi studentských údajů, abychom jim mohli doporučovat vhodné kurzy. Níže uvádíme dva popisy studentů, které obsahují velmi podobné údaje.

1. Vytvořte připojení k našemu prostředku Azure OpenAI:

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

   Níže je uveden kód Pythonu pro konfiguraci připojení k Azure OpenAI. Protože používáme koncový bod v1, stačí nastavit `api_key` a `base_url` (`api_version` není potřeba).

1. Vytvořte dva popisy studentů pomocí proměnných `student_1_description` a `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Výše uvedené popisy studentů chceme odeslat LLM, aby data zpracoval. Tato data můžeme později použít v naší aplikaci a odeslat je do rozhraní API nebo uložit do databáze.

1. Vytvořme dvě totožné výzvy, ve kterých LLM sdělíme, jaké informace nás zajímají:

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

   Výše uvedené výzvy instruují LLM, aby získal informace a vrátil odpověď ve formátu JSON.

1. Po nastavení výzev a připojení k Azure OpenAI nyní odešleme výzvy LLM pomocí `client.responses.create`. Výzvu uložíme do proměnné `input` a přiřadíme jí roli `user`. Tím napodobíme zprávu, kterou uživatel napíše chatbotu.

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

Nyní můžeme odeslat oba požadavky LLM a prohlédnout si přijaté odpovědi tak, že je vyhledáme například tímto způsobem: `openai_response1.output_text`.

1. Nakonec můžeme odpověď převést do formátu JSON zavoláním `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Odpověď 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Odpověď 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Přestože jsou výzvy stejné a popisy podobné, hodnoty vlastnosti `Grades` jsou formátovány odlišně; někdy například můžeme dostat formát `3.7` nebo `3.7 GPA`.

   Výsledek je způsoben tím, že LLM přijímá nestrukturovaná data v podobě napsané výzvy a vrací také nestrukturovaná data. Potřebujeme strukturovaný formát, abychom věděli, co očekávat při ukládání nebo používání těchto dat.

Jak tedy problém s formátováním vyřešíme? Pomocí volání funkcí můžeme zajistit, že dostaneme zpět strukturovaná data. Při použití volání funkcí LLM žádné funkce ve skutečnosti nevolá ani nespouští. Místo toho vytvoříme strukturu, kterou se LLM bude při vytváření odpovědí řídit. Pomocí těchto strukturovaných odpovědí pak určíme, kterou funkci má naše aplikace spustit.

![Tok funkcí](../../../translated_images/cs/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Poté můžeme výsledek funkce předat zpět LLM. LLM pak přirozeným jazykem odpoví na dotaz uživatele.

## Případy použití volání funkcí

Volání funkcí může vaši aplikaci vylepšit v mnoha různých případech použití, například:

- **Volání externích nástrojů**. Chatboti skvěle odpovídají na dotazy uživatelů. Pomocí volání funkcí mohou chatboti využívat zprávy uživatelů k provádění určitých úkolů. Student může například požádat chatbota: „Pošlete e-mail mému vyučujícímu a napište, že potřebuji s tímto předmětem více pomoci.“ Tím lze zavolat funkci `send_email(to: string, body: string)`

- **Vytváření dotazů API nebo databáze**. Uživatelé mohou pomocí přirozeného jazyka vyhledat informace, které se převedou na formátovaný dotaz nebo požadavek API. Příkladem může být učitel, který se zeptá: „Kteří studenti dokončili poslední úkol?“; tím lze zavolat funkci s názvem `get_completed(student_name: string, assignment: int, current_status: string)`

- **Vytváření strukturovaných dat**. Uživatelé mohou vzít blok textu nebo soubor CSV a pomocí LLM z něj získat důležité informace. Student může například převést článek Wikipedie o mírových dohodách na kartičky vytvořené pomocí AI. To lze provést pomocí funkce s názvem `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Vytvoření prvního volání funkce

Proces vytvoření volání funkce zahrnuje 3 hlavní kroky:

1. **Zavolat** rozhraní Responses API se seznamem vašich funkcí (nástrojů) a zprávou uživatele.
2. **Přečíst** odpověď modelu a provést akci, například spustit funkci nebo zavolat rozhraní API.
3. **Provést** další volání rozhraní Responses API s odpovědí vaší funkce a použít tyto informace k vytvoření odpovědi uživateli.

![Tok LLM](../../../translated_images/cs/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 – vytvoření zpráv

Prvním krokem je vytvoření zprávy uživatele. Její hodnotu lze dynamicky přiřadit z textového vstupu nebo ji můžete zadat přímo zde. Pokud s rozhraním Responses API pracujete poprvé, musíme definovat `role` a `content` zprávy.

`role` může být `system` (vytváří pravidla), `assistant` (model) nebo `user` (koncový uživatel). V případě volání funkcí přiřadíme `user` a ukázkovou otázku.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Přiřazením různých rolí dáme LLM jasně najevo, zda něco říká systém, nebo uživatel; tím pomáháme vytvářet historii konverzace, ze které může LLM vycházet.

### Krok 2 – vytvoření funkcí

Dále definujeme funkci a její parametry. Zde použijeme pouze jednu funkci s názvem `search_courses`, ale můžete vytvořit více funkcí.

> **Důležité** : Funkce jsou součástí systémové zprávy pro LLM a započítávají se do dostupného počtu tokenů.

Níže vytváříme funkce jako pole položek. Každá položka je nástroj ve zjednodušeném formátu rozhraní Responses API a má vlastnosti `type`, `name`, `description` a `parameters`:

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

Níže si podrobněji popíšeme jednotlivé instance funkcí:

- `name` – Název funkce, kterou chceme zavolat.
- `description` – Popis toho, jak funkce funguje. Zde je důležité být konkrétní a jasný.
- `parameters` – Seznam hodnot a formát, které má model vytvořit ve své odpovědi. Pole parametrů se skládá z položek, které mají následující vlastnosti:
  1.  `type` – Datový typ, ve kterém budou vlastnosti uloženy.
  1.  `properties` – Seznam konkrétních hodnot, které model použije ve své odpovědi.
      1. `name` – Klíč je název vlastnosti, kterou model použije ve formátované odpovědi, například `product`.
      1. `type` – Datový typ této vlastnosti, například `string`.
      1. `description` – Popis konkrétní vlastnosti.

K dispozici je také volitelná vlastnost `required` – povinná vlastnost, kterou je nutné zadat, aby se volání funkce dokončilo.

### Krok 3 – volání funkce

Po definování funkce ji musíme zahrnout do volání rozhraní Responses API. Uděláme to tak, že do požadavku přidáme `tools`. V tomto případě `tools=functions`.

Můžeme také nastavit `tool_choice` na `auto`. To znamená, že necháme LLM rozhodnout, kterou funkci zavolat na základě zprávy uživatele, místo abychom ji určili sami.

Níže je ukázka kódu, ve kterém voláme `client.responses.create`. Všimněte si, jak nastavíme `tools=functions` a `tool_choice="auto"`, a dáme tak LLM možnost rozhodnout, kdy zavolá funkce, které mu poskytneme:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Vrácená odpověď nyní obsahuje položku `function_call` v `response.output`, která vypadá takto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Zde vidíme, že byla zavolána funkce `search_courses` a s jakými argumenty, které jsou uvedeny ve vlastnosti `arguments` odpovědi JSON.

LLM dokázal najít data odpovídající argumentům funkce tak, že je získal z hodnoty poskytnuté parametru `input` při volání rozhraní Responses API. Níže si připomeňme hodnotu `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Jak vidíte, hodnoty `student`, `Azure` a `beginner` byly získány z `messages` a předány funkci jako vstup. Používání funkcí tímto způsobem je skvělý způsob, jak získávat informace z výzvy, ale také jak poskytnout LLM strukturu a znovupoužitelnou funkčnost.

Dále se podíváme na to, jak to můžeme použít v naší aplikaci.

## Integrace volání funkcí do aplikace

Jakmile ověříme formátovanou odpověď LLM, můžeme ji integrovat do aplikace.

### Správa toku

Při integraci do naší aplikace postupujme následovně:

1. Nejprve zavoláme služby OpenAI a z odpovědi `output` získáme položky volání funkcí.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nyní definujeme funkci, která zavolá rozhraní Microsoft Learn API a získá seznam kurzů:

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

   Všimněte si, že nyní vytváříme skutečnou funkci Pythonu, která odpovídá názvům funkcí uvedeným v proměnné `functions`. Provádíme také skutečná externí volání API, abychom získali potřebná data. V tomto případě používáme rozhraní Microsoft Learn API k vyhledávání výukových modulů.

Dobře, vytvořili jsme proměnné `functions` a odpovídající funkci Pythonu. Jak ale LLM sdělíme, jak tyto dvě věci propojit, aby se zavolala naše funkce Pythonu?

1. Abychom zjistili, zda je třeba zavolat funkci Pythonu, musíme prozkoumat odpověď LLM a ověřit, zda obsahuje položku `function_call`, a zavolat určenou funkci. Níže je ukázka, jak tuto kontrolu provést:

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

   V těchto třech řádcích získáme název funkce a argumenty a funkci zavoláme:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Níže je výstup po spuštění našeho kódu:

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

1. Nyní odešleme aktualizovanou zprávu `messages` LLM, abychom místo odpovědi ve formátu JSON rozhraní API dostali odpověď v přirozeném jazyce.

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

## Zadání

Chcete-li pokračovat ve studiu volání funkcí Azure OpenAI, můžete vytvořit:

- Další parametry funkce, které by mohly studentům pomoci najít více kurzů.
- Vytvořte další volání funkce, které získá více informací od studenta, například jeho rodný jazyk
- Ošetření chyb pro případy, kdy volání funkce a/nebo API nevrátí žádné vhodné kurzy

Tip: Na stránce [referenční dokumentace k rozhraní Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) zjistíte, jak a kde jsou tato data dostupná.

## Skvělá práce! Pokračujte v cestě

Po dokončení této lekce si prohlédněte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 12, kde se podíváme na to, jak [navrhovat UX pro aplikace AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->