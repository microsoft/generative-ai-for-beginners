# Integrace s voláním funkcí

[![Integrace s voláním funkcí](../../../translated_images/cs/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

V předchozích lekcích jste se toho už hodně naučili. Můžeme se ale ještě zlepšit. Můžeme například zajistit konzistentnější formát odpovědí, se kterým se bude snáze pracovat v dalších částech aplikace. Také můžeme chtít obohatit naši aplikaci o data z dalších zdrojů.

Tato kapitola se zaměřuje na řešení výše uvedených problémů.

## Úvod

V této lekci se dozvíte:

- Vysvětlit, co je volání funkcí a k čemu se používá.
- Vytvořit volání funkce pomocí Azure OpenAI.
- Integrovat volání funkce do aplikace.

## Cíle učení

Na konci této lekce budete schopni:

- Vysvětlit účel použití volání funkcí.
- Nastavit volání funkce pomocí služby Azure OpenAI.
- Navrhovat efektivní volání funkcí pro konkrétní případy použití vaší aplikace.

## Scénář: Vylepšení našeho chatbota pomocí funkcí

V této lekci chceme pro náš vzdělávací startup vytvořit funkci, která uživatelům umožní vyhledávat technické kurzy pomocí chatbota. Budeme doporučovat kurzy odpovídající jejich úrovni dovedností, současné pracovní pozici a zájmu o technologie.

K dokončení tohoto scénáře použijeme kombinaci těchto nástrojů:

- `Azure OpenAI` k vytvoření uživatelského chatu.
- `Microsoft Learn Catalog API` k hledání kurzů na základě požadavku uživatele.
- `Function Calling` k předání dotazu uživatele funkci, která odešle požadavek API.

Nejprve se podívejme, proč bychom vůbec chtěli používat volání funkcí:

## Proč používat volání funkcí

Před zavedením volání funkcí byly odpovědi LLM nestrukturované a nekonzistentní. Vývojáři museli psát složitý ověřovací kód, aby dokázali zpracovat každou variantu odpovědi. Uživatelé nemohli získat odpovědi na otázky typu „Jaké je právě počasí ve Stockholmu?“. Důvodem bylo, že modely byly omezené na období, z něhož pocházela trénovací data.

Volání funkcí je funkce služby Azure OpenAI, která řeší následující omezení:

- **Konzistentní formát odpovědí**. Pokud dokážeme lépe řídit formát odpovědi, můžeme ji snáze integrovat do dalších systémů.
- **Externí data**. Možnost využívat v rámci chatu data z dalších zdrojů aplikace.

## Ukázka problému na scénáři

> Doporučujeme použít [přiložený notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) pokud chcete spustit níže uvedený scénář. Můžete také jen pokračovat ve čtení; pokusíme se ukázat problém, který mohou funkce pomoci vyřešit.

Podívejme se na příklad, který ukazuje problém s formátem odpovědí:

Řekněme, že chceme vytvořit databázi údajů o studentech, abychom jim mohli doporučit vhodný kurz. Níže jsou dva popisy studentů s velmi podobnými údaji.

1. Vytvořte připojení k prostředku Azure OpenAI:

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

   Níže je kód v Pythonu pro konfiguraci připojení k Azure OpenAI. Protože používáme koncový bod v1, stačí nastavit `api_key` a `base_url` (není `api_version` vyžadováno).

1. Vytvoření dvou popisů studentů pomocí proměnných `student_1_description` a `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Výše uvedené popisy studentů chceme odeslat LLM, aby z nich získal údaje. Tyto údaje lze později použít v naší aplikaci a odeslat do API nebo uložit do databáze.

1. Vytvořme dva stejné pokyny, ve kterých LLM sdělíme, jaké informace nás zajímají:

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

   Výše uvedené pokyny říkají LLM, aby extrahoval informace a vrátil odpověď ve formátu JSON.

1. Po nastavení pokynů a připojení k Azure OpenAI nyní odešleme pokyny LLM pomocí `client.responses.create`. Pokyn uložíme do proměnné `input` a přiřadíme roli `user`. Tím napodobíme zprávu, kterou uživatel píše chatbotu.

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

Nyní můžeme oba požadavky odeslat LLM a prohlédnout si přijatou odpověď, kterou získáme například takto `openai_response1.output_text`.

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

   Přestože jsou pokyny stejné a popisy podobné, vidíme, že hodnoty vlastnosti `Grades` mají různý formát, protože někdy můžeme získat formát `3.7` nebo `3.7 GPA` například.

   Výsledek je takový proto, že LLM přijímá nestrukturovaná data v podobě napsaného pokynu a vrací také nestrukturovaná data. Potřebujeme strukturovaný formát, abychom věděli, co očekávat při ukládání nebo používání těchto dat

Jak tedy problém s formátováním vyřešit? Pomocí volání funkcí můžeme zajistit, že dostaneme strukturovaná data. Při volání funkcí LLM žádné funkce ve skutečnosti nevolá ani nespouští. Místo toho vytvoříme strukturu, kterou má LLM při tvorbě odpovědí dodržovat. Tyto strukturované odpovědi pak použijeme k určení, kterou funkci má naše aplikace spustit.

![tok funkcí](../../../translated_images/cs/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Výsledek funkce pak můžeme předat zpět LLM. LLM na dotaz uživatele odpoví přirozeným jazykem.

## Případy použití volání funkcí

Existuje mnoho různých případů, kdy volání funkcí může aplikaci vylepšit, například:

- **Volání externích nástrojů**. Chatboti skvěle odpovídají na otázky uživatelů. Díky volání funkcí mohou chatboti využívat zprávy uživatelů k provádění určitých úkolů. Student může například požádat chatbota: „Pošli mému vyučujícímu e-mail, že potřebuji s tímto předmětem více pomoci.“ To může vyvolat volání funkce `send_email(to: string, body: string)`

- **Vytváření dotazů API nebo databáze**. Uživatelé mohou přirozeným jazykem vyhledávat informace, které se převedou na formátovaný dotaz nebo požadavek API. Příkladem může být učitel, který se zeptá: „Kteří studenti dokončili poslední úkol?“; to může vyvolat volání funkce s názvem `get_completed(student_name: string, assignment: int, current_status: string)`

- **Vytváření strukturovaných dat**. Uživatelé mohou předat blok textu nebo soubor CSV a pomocí LLM z něj extrahovat důležité informace. Student může například převést článek Wikipedie o mírových dohodách na kartičky vytvořené pomocí AI. To lze provést pomocí funkce s názvem `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Vytvoření prvního volání funkce

Proces vytvoření volání funkce zahrnuje tři hlavní kroky:

1. **Zavolat** rozhraní Responses API se seznamem vašich funkcí (nástrojů) a zprávou uživatele.
2. **Přečíst** odpověď modelu a provést akci, například spustit funkci nebo volání API.
3. **Provést** další volání rozhraní Responses API s odpovědí funkce a použít tyto informace k vytvoření odpovědi uživateli.

![Tok LLM](../../../translated_images/cs/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 – vytvoření zpráv

Prvním krokem je vytvoření zprávy uživatele. Můžete ji dynamicky sestavit z hodnoty textového vstupu nebo zde zadat konkrétní hodnotu. Pokud s rozhraním Responses API pracujete poprvé, musíme definovat `role` a `content` zprávy.

Hodnota `role` může být buď `system` (nastavující pravidla), `assistant` (modelu) nebo `user` (koncovému uživateli). Při volání funkce ji nastavíme jako `user` a přidáme ukázkovou otázku.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Přiřazením různých rolí dáme LLM jasně najevo, zda něco říká systém, nebo uživatel. To pomáhá vytvářet historii konverzace, na kterou může LLM navazovat.

### Krok 2 – vytvoření funkcí

Dále definujeme funkci a její parametry. Zde použijeme jedinou funkci s názvem `search_courses` , ale můžete vytvořit více funkcí.

> **Důležité** : Funkce se přidávají do systémové zprávy pro LLM a započítávají se do dostupného počtu tokenů.

Níže vytváříme funkce jako pole položek. Každá položka je nástroj ve zjednodušeném formátu Responses API s vlastnostmi `type`, `name`, `description` a `parameters`:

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

Níže si podrobněji popíšeme každou instanci funkce:

- `name` - Název funkce, kterou chceme zavolat.
- `description` - Popis fungování funkce. Zde je důležité být konkrétní a jasný.
- `parameters` - Seznam hodnot a jejich formátů, které má model vytvořit v odpovědi. Pole parametrů obsahuje položky s následujícími vlastnostmi:
  1.  `type` - Datový typ, který se použije pro vlastnosti.
  1.  `properties` - Seznam konkrétních hodnot, které model použije ve své odpovědi
      1. `name` - Klíč je název vlastnosti, kterou model použije ve formátované odpovědi, například `product`.
      1. `type` - Datový typ této vlastnosti, například `string`.
      1. `description` - Popis konkrétní vlastnosti.

K dispozici je také nepovinná vlastnost `required` – povinná vlastnost, aby bylo možné dokončit volání funkce.

### Krok 3 – volání funkce

Po definování funkce ji nyní musíme zahrnout do volání rozhraní Responses API. Uděláme to přidáním `tools` do požadavku. V tomto případě `tools=functions`.

K dispozici je také možnost nastavit `tool_choice` na hodnotu `auto`. To znamená, že necháme LLM rozhodnout, která funkce se má na základě zprávy uživatele zavolat, místo abychom ji vybrali sami.

Níže je ukázka kódu, ve kterém voláme `client.responses.create`. Všimněte si, že nastavujeme `tools=functions` a `tool_choice="auto"` a tím necháváme LLM vybrat, kdy zavolat funkce, které mu poskytneme:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Vrácená odpověď nyní obsahuje položku `function_call` v části `response.output` která vypadá takto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Zde vidíme, jak byla zavolána funkce `search_courses` a s jakými argumenty, jak je uvedeno ve vlastnosti `arguments` v odpovědi JSON.

LLM dokázalo najít údaje odpovídající argumentům funkce tím, že je extrahovalo z hodnoty předané do parametru `input` v požadavku rozhraní Responses API. Níže je připomenutí hodnoty `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Jak vidíte, `student`, `Azure` a `beginner` bylo extrahováno z `messages` a nastaveno jako vstup funkce. Používání funkcí tímto způsobem je skvělý způsob, jak z pokynu extrahovat informace, poskytnout LLM strukturu a zároveň využívat opakovaně použitelnou funkcionalitu.

Dále se podíváme, jak to můžeme využít v naší aplikaci.

## Integrace volání funkcí do aplikace

Jakmile jsme otestovali formátovanou odpověď LLM, můžeme ji nyní integrovat do aplikace.

### Správa toku

Při integraci do aplikace postupujme takto:

1. Nejprve zavoláme služby OpenAI a z odpovědi extrahujeme položky volání funkcí `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nyní definujeme funkci, která zavolá Microsoft Learn API a získá seznam kurzů:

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

   Všimněte si, že nyní vytváříme skutečnou funkci Pythonu, která odpovídá názvům funkcí uvedeným v proměnné `functions` . Provádíme také skutečná volání externího API, abychom získali potřebná data. V tomto případě vyhledáváme školicí moduly prostřednictvím Microsoft Learn API.

Dobře, vytvořili jsme proměnné `functions` a odpovídající funkci Pythonu. Jak LLM sdělíme, jak je vzájemně propojit, aby se zavolala naše funkce Pythonu?

1. Abychom zjistili, zda máme zavolat funkci Pythonu, musíme se podívat do odpovědi LLM a ověřit, zda obsahuje položku `function_call` ; pokud ano, zavoláme určenou funkci. Níže je ukázka této kontroly:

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

   Tyto tři řádky zajistí, že extrahujeme název funkce i argumenty a provedeme volání:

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

1. Nyní odešleme aktualizovanou zprávu, `messages` LLM, abychom místo odpovědi ve formátu JSON z API dostali odpověď v přirozeném jazyce.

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

Abyste pokračovali v osvojování Azure OpenAI Function Calling, můžete vytvořit:

- Další parametry funkce, které by studentům mohly pomoci najít další kurzy.
- Vytvořte další volání funkce, které od studenta získá více informací, například jeho rodný jazyk
- Vytvořte ošetření chyb pro případ, že volání funkce a/nebo volání API nevrátí žádné vhodné kurzy

Tip: Projděte si [dokumentaci k referenci Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) a zjistěte, jak a kde jsou tato data dostupná.

## Skvělá práce! Pokračujte v cestě

Po dokončení této lekce se podívejte na naši [kolekci vzdělávacích materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 12, kde se podíváme na to, jak [navrhovat UX aplikací s AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->