# Introducere în Modelele Mici de Limbaj pentru Inteligență Artificială Generativă pentru Începători
Inteligența Artificială Generativă este un domeniu fascinant al inteligenței artificiale care se concentrează pe crearea de sisteme capabile să genereze conținut nou. Acest conținut poate varia de la text și imagini la muzică și chiar medii virtuale întregi. Una dintre cele mai captivante aplicații ale AI generative este în domeniul modelelor de limbaj.

## Ce Sunt Modelele Mici de Limbaj?

Un Model Mic de Limbaj (SLM) reprezintă o variantă redusă a unui model mare de limbaj (LLM), utilizând multe dintre principiile arhitecturale și tehnicile LLM-urilor, în timp ce prezintă o amprentă computațională semnificativ redusă.

SLM-urile sunt un subset de modele de limbaj concepute pentru a genera text asemănător cu cel uman. Spre deosebire de omologii lor mai mari, cum ar fi GPT-4, SLM-urile sunt mai compacte și eficiente, făcându-le ideale pentru aplicații unde resursele computaționale sunt limitate. În ciuda dimensiunii lor mai mici, ele pot efectua încă o varietate de sarcini. De obicei, SLM-urile sunt construite prin comprimarea sau distilarea LLM-urilor, cu scopul de a păstra o parte substanțială din funcționalitatea și capacitățile lingvistice ale modelului original. Această reducere a dimensiunii modelului scade complexitatea generală, făcând SLM-urile mai eficiente atât în termeni de utilizare a memoriei, cât și a cerințelor computaționale. În ciuda acestor optimizări, SLM-urile pot efectua un spectru larg de sarcini de procesare a limbajului natural (NLP):

- Generare de Text: Crearea de propoziții sau paragrafe coerente și contextuale.
- Completarea Textului: Prezicerea și completarea propozițiilor bazate pe un prompt dat.
- Traducere: Conversia textului dintr-o limbă în alta.
- Rezumat: Condensarea textelor lungi în rezumate mai scurte și mai digerabile.

Deși cu unele compromisuri în performanță sau adâncime a înțelegerii comparativ cu omologii lor mai mari.

## Cum Funcționează Modelele Mici de Limbaj?
SLM-urile sunt antrenate pe cantități mari de date textuale. În timpul antrenamentului, ele învață tiparele și structurile limbajului, permițându-le să genereze texte care sunt atât gramatical corecte, cât și contextuale. Procesul de antrenament implică:

- Colectarea Datelor: Adunarea unor seturi mari de date textuale din diverse surse.
- Preprocesarea: Curățarea și organizarea datelor pentru a le face potrivite pentru antrenament.
- Antrenamentul: Utilizarea algoritmilor de învățare automată pentru a învăța modelul cum să înțeleagă și să genereze text.
- Ajustarea Fină: Reglarea modelului pentru a-i îmbunătăți performanța pe sarcini specifice.

Dezvoltarea SLM-urilor se aliniază cu nevoia tot mai mare de modele care pot fi implementate în medii cu resurse restrânse, cum ar fi dispozitive mobile sau platforme de edge computing, unde LLM-urile complete pot fi nepracticabile din cauza cerințelor lor mari de resurse. Focalizându-se pe eficiență, SLM-urile echilibrează performanța cu accesibilitatea, facilitând aplicarea lor largă în diverse domenii.

![slm](../../../translated_images/ro/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Obiective de Învățare

În această lecție, sperăm să introducem cunoștințele despre SLM și să le combinăm cu Microsoft Phi-3 pentru a învăța diferite scenarii în conținut text, viziune și MoE.

La finalul acestei lecții, ar trebui să puteți răspunde la următoarele întrebări:

- Ce este SLM?
- Care este diferența între SLM și LLM?
- Ce este Familia Microsoft Phi-3/3.5?
- Cum să realizați inferența cu Familia Microsoft Phi-3/3.5?

Gata? Hai să începem.

## Distincțiile dintre Modelele Mari de Limbaj (LLM) și Modelele Mici de Limbaj (SLM)

Atât LLM-urile, cât și SLM-urile sunt construite pe principii fundamentale ale învățării automate probabilistice, urmând abordări similare în designul arhitectural, metodologiile de antrenament, procesele de generare a datelor și tehnicile de evaluare a modelelor. Totuși, câțiva factori cheie diferențiază aceste două tipuri de modele.

## Aplicații ale Modelelor Mici de Limbaj

SLM-urile au o gamă largă de aplicații, inclusiv:

- Chatboți: Oferirea de suport pentru clienți și interacțiunea cu utilizatorii într-un mod conversațional.
- Crearea de Conținut: Asistarea scriitorilor prin generarea de idei sau chiar redactarea unor articole întregi.
- Educație: Ajutor pentru studenți cu temele de scriere sau învățarea unor limbi noi.
- Accesibilitate: Crearea de instrumente pentru persoanele cu dizabilități, cum ar fi sistemele text-vorbire.

**Dimensiune**
  
O distincție principală între LLM-uri și SLM-uri constă în scala modelelor. LLM-urile, cum ar fi ChatGPT (GPT-4), pot cuprinde aproximativ 1,76 trilioane de parametri, în timp ce SLM-urile open-source como Mistral 7B sunt proiectate cu un număr semnificativ mai mic de parametri — aproximativ 7 miliarde. Această discrepanță este determinată în principal de diferențele în arhitectura modelului și procesele de antrenament. De exemplu, ChatGPT utilizează un mecanism de autoatenție într-un cadru encoder-decoder, pe când Mistral 7B folosește atenția cu fereastră glisantă, ceea ce permite un antrenament mai eficient într-un model doar decoder. Această variație arhitecturală are implicații profunde asupra complexității și performanței acestor modele.

**Comprehensiune**

SLM-urile sunt de obicei optimizate pentru performanțe în domenii specifice, ceea ce le face foarte specializate, dar potențial limitate în capacitatea de a oferi înțelegere contextuală largă în mai multe domenii de cunoștințe. În contrast, LLM-urile urmăresc să simuleze inteligența asemănătoare celei umane la un nivel mai cuprinzător. Antrenate pe seturi de date vaste și diverse, LLM-urile sunt concepute să performeze bine în diverse domenii, oferind o versatilitate și adaptabilitate mai mare. Prin urmare, LLM-urile sunt mai potrivite pentru un spectru mai larg de sarcini ulterioare, cum ar fi procesarea limbajului natural și programarea.

**Calcul**

Antrenarea și implementarea LLM-urilor sunt procese consumatoare de resurse, necesitând adesea infrastructură computațională semnificativă, inclusiv clustere GPU de mare scară. De exemplu, antrenarea unui model precum ChatGPT de la zero poate necesita mii de GPU-uri pe perioade extinse. În contrast, SLM-urile, cu numărul mai mic de parametri, sunt mai accesibile în termeni de resurse computaționale. Modele precum Mistral 7B pot fi antrenate și rulază pe mașini locale echipate cu GPU-uri moderate, deși antrenamentul necesită tot câteva ore pe mai multe GPU-uri.

**Bias**

Biasul este o problemă cunoscută în LLM-uri, în special din cauza naturii datelor de antrenament. Aceste modele se bazează adesea pe date brute, disponibile public, de pe internet, care pot subreprezenta sau reprezenta greșit anumite grupuri, pot introduce etichetări eronate sau reflectă biasuri lingvistice influențate de dialecte, variații geografice și reguli gramaticale. În plus, complexitatea arhitecturilor LLM poate agrava involuntar biasul, care poate trece neobservat fără o ajustare atentă. Pe de altă parte, SLM-urile, fiind antrenate pe seturi de date mai restrânse și specifice domeniului, sunt inerent mai puțin susceptibile la astfel de biasuri, deși nu sunt imune.

**Inferență**

Dimensiunea redusă a SLM-urilor le conferă un avantaj semnificativ în ceea ce privește viteza inferenței, permițându-le să genereze rezultate eficient pe hardware local fără necesitatea unui proces paralel extins. În contrast, LLM-urile, din cauza dimensiunii și complexității lor, necesită adesea resurse de calcul paralele considerabile pentru a atinge timpi de inferență acceptabili. Prezența utilizatorilor multipli concurenți încetinește și mai mult timpii de răspuns ai LLM-urilor, mai ales când sunt implementate la scară largă.

În concluzie, deși atât LLM-urile, cât și SLM-urile împărtășesc o bază fundamentală în învățarea automată, ele diferă semnificativ în ceea ce privește dimensiunea modelului, cerințele de resurse, înțelegerea contextuală, susceptibilitatea la bias și viteza inferenței. Aceste diferențe reflectă potrivirea lor respectivă pentru cazuri de utilizare diferite, LLM-urile fiind mai versatile, dar consumatoare de resurse, iar SLM-urile oferind o eficiență mai specifică domeniului, cu cerințe computaționale reduse.

***Notă: În această lecție, vom introduce SLM folosind Microsoft Phi-3 / 3.5 ca exemplu.***

## Introducerea Familiei Phi-3 / Phi-3.5

Familia Phi-3 / 3.5 vizează în principal scenarii de aplicații pentru text, viziune și Agent (MoE):

### Phi-3 / 3.5 Instruct

În principal pentru generare de text, completare conversații și extragerea informațiilor din conținut, etc.

**Phi-3-mini**

Modelul de limbaj de 3.8 miliarde de parametri este disponibil pe Microsoft Foundry, Hugging Face și Ollama. Modelele Phi-3 depășesc semnificativ modelele de limbaj de dimensiuni egale și mai mari pe principalele benchmark-uri (vezi cifrele benchmark de mai jos, numerele mai mari sunt mai bune). Phi-3-mini depășește modelele de două ori mai mari ca dimensiune, în timp ce Phi-3-small și Phi-3-medium depășesc modele mai mari, inclusiv GPT-3.5.

**Phi-3-small & medium**

Cu doar 7 miliarde de parametri, Phi-3-small bate GPT-3.5T într-o varietate de benchmark-uri de limbaj, raționament, codare și matematică.

Phi-3-medium cu 14 miliarde de parametri continuă această tendință și depășește Gemini 1.0 Pro.

**Phi-3.5-mini**

Îl putem considera o actualizare a lui Phi-3-mini. Deși numărul parametrilor rămâne neschimbat, îmbunătățește capacitatea de a susține mai multe limbi (suport pentru peste 20 de limbi: arabă, chineză, cehă, daneză, olandeză, engleză, finlandeză, franceză, germană, ebraică, maghiară, italiană, japoneză, coreeană, norvegiană, poloneză, portugheză, rusă, spaniolă, suedeză, thailandeză, turcă, ucraineană) și adaugă un suport mai puternic pentru context lung.

Phi-3.5-mini cu 3.8 miliarde de parametri depășește modelele de aceeași dimensiune și este la egalitate cu modelele de două ori mai mari.

### Phi-3 / 3.5 Vision

Putem considera modelul Instruct al Phi-3/3.5 ca fiind capacitatea Phi de a înțelege, iar Vision este ceea ce îi dă lui Phi ochi pentru a înțelege lumea.


**Phi-3-Vision**

Phi-3-vision, cu doar 4.2 miliarde de parametri, continuă această tendință și depășește modele mai mari precum Claude-3 Haiku și Gemini 1.0 Pro V în sarcini generale de raționament vizual, OCR și înțelegerea tabelelor și diagramelor.


**Phi-3.5-Vision**

Phi-3.5-Vision este de asemenea un upgrade al lui Phi-3-Vision, adăugând suport pentru mai multe imagini. Îl poți considera o îmbunătățire pentru viziune, nu doar că poți vedea poze, dar și videoclipuri.

Phi-3.5-vision depășește modele mai mari precum Claude-3.5 Sonnet și Gemini 1.5 Flash la sarcini de OCR, înțelegerea tabelelor și diagramelor și este egal pe sarcini generale de raționament vizual. Suportă input multi-frame, adică raționare pe mai multe imagini de intrare


### Phi-3.5-MoE

***Mixtura de Experți (MoE)*** permite modelelor să fie preantrenate cu mult mai puțină putere de calcul, ceea ce înseamnă că poți scala dramatic dimensiunea modelului sau a setului de date cu același buget de calcul ca un model dens. În special, un model MoE ar trebui să atingă aceeași calitate ca omologul său dens mult mai rapid în timpul preantrenamentului.

Phi-3.5-MoE este format din 16 module expert de 3.8 miliarde. Phi-3.5-MoE cu doar 6.6 miliarde de parametri activi atinge un nivel similar de raționament, înțelegere a limbajului și matematică ca modele mult mai mari.

Putem folosi modelul Familiei Phi-3/3.5 bazat pe diferite scenarii. Spre deosebire de LLM, poți implementa Phi-3/3.5-mini sau Phi-3/3.5-Vision pe dispozitive edge.


## Cum să folosești modelele Familiei Phi-3/3.5

Sperăm să folosim Phi-3/3.5 în diferite scenarii. Următorul pas va fi folosirea lui Phi-3/3.5 în funcție de diferite scenarii.

![phi3](../../../translated_images/ro/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferența prin API-uri Cloud

**Modelele Microsoft Foundry**

> **Notă:** Modelele GitHub au fost retrase la sfârșitul lui iulie 2026. [Modelele Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) sunt înlocuirea directă.

> **Notă:** Întreaga familie Phi-3/3.5 (variantele Instruct, Vision și MoE) a fost retrasă din catalogul Microsoft Foundry Models la data de 2025-08-30. Folosește `Phi-4` (Instruct) sau `Phi-4-mini-instruct` acolo în schimb — exemplele Phi-3/3.5 de mai jos funcționează încă prin Hugging Face, Ollama, ONNX Runtime și NVIDIA NIM.

Microsoft Foundry Models oferă acum succesorii Phi-4. Folosește `Phi-4` sau `Phi-4-mini-instruct` în locul modelelor Phi-3/3.5 retrase atunci când urmezi exemplele de API cloud.

- Demo: Compararea efectelor Phi-3-mini și Phi-3.5-mini în scenarii chinezești

![phi3](../../../translated_images/ro/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ro/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Dacă dorești să folosești modele de viziune (multimodale) în cloud, folosește `Phi-4-multimodal-instruct` disponibile în Microsoft Foundry în locul modelelor Phi-3/3.5 Vision retrase; pentru sarcini text folosește `Phi-4` sau `Phi-4-mini-instruct`. Modelul Phi-3.5 MoE a fost retras din Microsoft Foundry, deci folosește alte opțiuni descrise în această lecție (de exemplu Hugging Face) dacă vrei să experimentezi cu el. Dacă ești interesat, poți citi Phi Cookbook pentru a învăța cum să faci apeluri la modelele Phi prin Microsoft Foundry [Click acest link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Pe lângă catalogul cloud-based Microsoft Foundry Models, poți folosi și [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) pentru a realiza apeluri relevante. Poți vizita NVIDIA NIM pentru a completa apelurile API ale Familiei Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) este un set de microservicii de inferență accelerate concepute să ajute dezvoltatorii să implementeze modele AI eficient în diverse medii, inclusiv clouduri, centre de date și stații de lucru.

Iată câteva caracteristici cheie ale NVIDIA NIM:

- **Ușurință în implementare:** NIM permite implementarea modelelor AI cu o singură comandă, făcând integrarea în fluxurile de lucru existente simplă.
- **Performanță optimizată:** Folosește motoarele de inferență pre-optimizate NVIDIA, cum ar fi TensorRT și TensorRT-LLM, pentru a asigura latență scăzută și debit ridicat.
- **Scalabilitate:** NIM suportă autoscalarea pe Kubernetes, permițând gestionarea eficientă a sarcinilor variabile.
- **Securitate și control:** Organizațiile pot păstra controlul asupra datelor și aplicațiilor lor prin găzduirea de sine-stătătoare a microserviciilor NIM pe infrastructura proprie administrată.
- **API-uri standard:** NIM oferă API-uri standard din industrie, facilitând construirea și integrarea aplicațiilor AI, cum ar fi chatbot-uri, asistenți AI și multe altele.

NIM face parte din NVIDIA AI Enterprise, care urmărește să simplifice implementarea și operaționalizarea modelelor AI, asigurând o rulare eficientă pe GPU-urile NVIDIA.

- Demo: Folosind NVIDIA NIM pentru a apela Phi-3.5-Vision-API  [[Click aici](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Rularea Phi-3/3.5 local
Inferența în relație cu Phi-3, sau orice model de limbaj precum GPT-3, se referă la procesul de generare a răspunsurilor sau predicțiilor bazate pe inputul primit. Când îi oferi un prompt sau o întrebare lui Phi-3, acesta folosește rețeaua sa neurală antrenată pentru a deduce cel mai probabil și relevant răspuns analizând tiparele și relațiile din datele pe care a fost antrenat.

**Transformer Hugging Face**
Hugging Face Transformers este o bibliotecă puternică destinată procesării limbajului natural (NLP) și altor sarcini de învățare automată. Iată câteva puncte cheie despre aceasta:

1. **Modele pre-antrenate**: Oferă mii de modele pre-antrenate ce pot fi utilizate pentru diverse sarcini precum clasificarea textului, recunoașterea entităților numite, răspuns la întrebări, sumarizare, traducere și generare de text.

2. **Interoperabilitate între framework-uri**: Biblioteca suportă multiple framework-uri de învățare profundă, inclusiv PyTorch, TensorFlow și JAX. Acest lucru îți permite să antrenezi un model într-un framework și să-l folosești într-altul.

3. **Capabilități multimodale**: Pe lângă NLP, Hugging Face Transformers suportă și sarcini în viziune computerizată (de exemplu, clasificare de imagini, detecție de obiecte) și procesare audio (de exemplu, recunoaștere vocală, clasificare audio).

4. **Ușurință în utilizare**: Biblioteca oferă API-uri și unelte pentru a descărca și regla ușor modelele, fiind accesibilă atât pentru începători cât și pentru experți.

5. **Comunitate și resurse**: Hugging Face are o comunitate vibrantă și documentații extinse, tutoriale și ghiduri pentru a ajuta utilizatorii să înceapă și să profite la maxim de bibliotecă.
[documentația oficială](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) sau depozitul lor [GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Aceasta este metoda cea mai folosită, dar necesită și accelerare GPU. La urma urmei, scenarii precum Vision și MoE necesită multe calcule, care vor fi foarte lente pe CPU dacă nu sunt cuantificate.


- Demo: Folosind Transformer pentru a apela Phi-3.5-Instruct [Click aici](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Folosind Transformer pentru a apela Phi-3.5-Vision [Click aici](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Folosind Transformer pentru a apela Phi-3.5-MoE [Click aici](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) este o platformă concepută pentru a facilita rularea locală a modelelor mari de limbaj (LLM) pe calculatorul tău. Suportă diverse modele precum Llama 3.1, Phi 3, Mistral și Gemma 2, printre altele. Platforma simplifică procesul prin împachetarea greutăților modelelor, configurației și datelor într-un singur pachet, făcând-o mai accesibilă pentru utilizatorii care doresc să-și personalizeze și să-și creeze propriile modele. Ollama este disponibilă pentru macOS, Linux și Windows. Este un instrument excelent dacă dorești să experimentezi sau să implementezi LLM-uri fără a depinde de servicii cloud. Ollama este cea mai directă cale, trebuie doar să execuți următoarea comandă.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) este runtime-ul offline, on-device al Microsoft pentru rularea modelelor precum Phi complet pe hardware-ul propriu - fără să fie necesar abonament Azure, cheie API sau conexiune la rețea. Selectează automat cel mai bun furnizor de execuție disponibil (NPU, GPU sau CPU) și expune un endpoint compatibil OpenAI, astfel încât codul existent `openai`/Azure AI Inference SDK să poată fi direcționat cu modificări minime. Vezi [documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) pentru a începe.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Sau folosește SDK-ul direct în Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime pentru GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) este un accelerator de inferență și antrenament cross-platform pentru învățarea automată. ONNX Runtime pentru Generative AI (GENAI) este un instrument puternic care te ajută să rulezi modelele generative AI eficient pe diverse platforme.

## Ce este ONNX Runtime?
ONNX Runtime este un proiect open-source care permite inferențe de înaltă performanță pentru modelele de învățare automată. Suportă modele în format Open Neural Network Exchange (ONNX), care este un standard pentru reprezentarea modelelor de învățare automată. Inferența ONNX Runtime poate oferi experiențe clienti mai rapide și costuri reduse, susținând modele din framework-uri de învățare profundă precum PyTorch și TensorFlow/Keras, precum și biblioteci clasice de machine learning ca scikit-learn, LightGBM, XGBoost etc. ONNX Runtime este compatibil cu diferite hardware-uri, drivere și sisteme de operare și oferă performanță optimă folosind acceleratoare hardware acolo unde este cazul, alături de optimizări și transformări ale grafului.

## Ce este Generative AI?
Generative AI se referă la sistemele AI care pot genera conținut nou, cum ar fi text, imagini sau muzică, bazat pe datele pe care au fost antrenate. Exemple includ modele de limbaj ca GPT-3 și modele de generare a imaginilor precum Stable Diffusion. Biblioteca ONNX Runtime pentru GenAI oferă ciclul complet de generare AI pentru modelele ONNX, inclusiv inferență cu ONNX Runtime, procesare de logits, căutare și eșantionare și managementul cache-ului KV.

## ONNX Runtime pentru GENAI
ONNX Runtime pentru GENAI extinde capabilitățile ONNX Runtime pentru a susține modelele de AI generativ. Iată câteva caracteristici cheie:

- **Suport larg pentru platforme:** Funcționează pe diverse platforme, inclusiv Windows, Linux, macOS, Android și iOS.
- **Suport pentru modele:** Suportă multe modele populare generative AI, precum LLaMA, GPT-Neo, BLOOM și altele.
- **Optimizare a performanței:** Include optimizări pentru diferite acceleratoare hardware precum GPU-uri NVIDIA, GPU-uri AMD și altele2.
- **Ușurință în utilizare:** Oferă API-uri pentru integrare facilă în aplicații, permițând generarea de text, imagini și alt conținut cu cod minim.
- Utilizatorii pot apela o metodă de nivel înalt generate(), sau pot rula fiecare iterație a modelului într-un loop, generând un token pe rând și, opțional, actualizând parametrii de generare în cadrul buclei.
- ONNX Runtime are, de asemenea, suport pentru căutare greedy/beam și eșantionare TopP, TopK pentru generarea secvențelor de tokeni și procesare încorporată a logits, precum penalizări pentru repetiții. Poți adăuga și scorare personalizată cu ușurință.

## Început
Pentru a începe cu ONNX Runtime pentru GENAI, poți urma acești pași:

### Instalarea ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalarea Extensiilor pentru AI Generativ:
```Python
pip install onnxruntime-genai
```

### Rularea unui model: Iată un exemplu simplu în Python:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Folosind ONNX Runtime GenAI pentru a apela Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Altele**

Pe lângă metodele de referință ONNX Runtime, Ollama și Foundry Local, putem completa și referința modelelor cantitative bazate pe metodele de referință oferite de diferiți producători. Cum ar fi framework-ul Apple MLX cu Apple Metal, Qualcomm QNN cu NPU, Intel OpenVINO cu CPU/GPU etc. Poți găsi mai multe informații în [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mai mult

Am învățat bazele familiei Phi-3/3.5, dar pentru a afla mai mult despre SLM avem nevoie de cunoștințe suplimentare. Poți găsi răspunsurile în Phi-3 Cookbook. Dacă dorești să afli mai multe, te rugăm să vizitezi [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->