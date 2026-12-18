# Introducere în modelele lingvistice mici pentru IA generativă, pentru începători
IA generativă este un domeniu fascinant al inteligenței artificiale, care se concentrează pe crearea unor sisteme capabile să genereze conținut nou. Acest conținut poate varia de la text și imagini la muzică și chiar medii virtuale întregi. Una dintre cele mai interesante aplicații ale IA generative se regăsește în domeniul modelelor lingvistice.

## Ce sunt modelele lingvistice mici?

Un model lingvistic mic (SLM) reprezintă o variantă redusă a unui model lingvistic mare (LLM), care valorifică multe dintre principiile și tehnicile arhitecturale ale LLM-urilor, având în același timp o amprentă computațională semnificativ mai mică. 

SLM-urile sunt o subcategorie a modelelor lingvistice, concepute pentru a genera text asemănător celui uman. Spre deosebire de echivalentele lor mai mari, precum GPT-4, SLM-urile sunt mai compacte și mai eficiente, fiind ideale pentru aplicații cu resurse de calcul limitate. În ciuda dimensiunii reduse, ele pot îndeplini în continuare o varietate de sarcini. De regulă, SLM-urile sunt construite prin comprimarea sau distilarea LLM-urilor, cu scopul de a păstra o mare parte din funcționalitatea și capacitățile lingvistice ale modelului original. Această reducere a dimensiunii modelului scade complexitatea generală, făcând SLM-urile mai eficiente atât în ceea ce privește memoria utilizată, cât și cerințele de calcul. În ciuda acestor optimizări, SLM-urile pot îndeplini în continuare o gamă largă de sarcini de procesare a limbajului natural (PLN) :

- Generarea textului: crearea unor propoziții sau paragrafe coerente și relevante în context.
- Completarea textului: prezicerea și completarea propozițiilor pe baza unui prompt dat.
- Traducere: convertirea textului dintr-o limbă în alta.
- Rezumare: condensarea unor texte lungi în rezumate mai scurte și mai ușor de parcurs.

Deși există anumite compromisuri în ceea ce privește performanța sau profunzimea înțelegerii față de modelele mai mari. 

## Cum funcționează modelele lingvistice mici?
SLM-urile sunt antrenate pe cantități mari de date textuale. În timpul antrenării, ele învață tiparele și structurile limbajului, ceea ce le permite să genereze text corect din punct de vedere gramatical și adecvat contextului. Procesul de antrenare presupune:

- Colectarea datelor: adunarea unor seturi mari de date textuale din diverse surse.
- Preprocesare: curățarea și organizarea datelor pentru a le face potrivite pentru antrenare.
- Antrenare: utilizarea algoritmilor de învățare automată pentru a învăța modelul să înțeleagă și să genereze text.
- Ajustare fină: ajustarea modelului pentru a-i îmbunătăți performanța la sarcini specifice.

Dezvoltarea SLM-urilor răspunde nevoii tot mai mari de modele care pot fi implementate în medii cu resurse limitate, cum ar fi dispozitivele mobile sau platformele de edge computing, unde LLM-urile la scară completă pot fi impracticabile din cauza cerințelor mari de resurse. Concentrându-se pe eficiență, SLM-urile echilibrează performanța și accesibilitatea, permițând utilizarea lor pe scară mai largă în diverse domenii.

![slm](../../../translated_images/ro/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Obiective de învățare

În această lecție, ne propunem să vă prezentăm conceptele despre SLM și să le combinăm cu Microsoft Phi-3 pentru a explora diferite scenarii legate de conținut textual, viziune și MoE.

La sfârșitul acestei lecții, ar trebui să puteți răspunde la următoarele întrebări:

- Ce este SLM?
- Care este diferența dintre SLM și LLM?
- Ce este familia Microsoft Phi-3/3.5?
- Cum se execută inferența cu familia Microsoft Phi-3/3.5?

Sunteți gata? Să începem. Comparațiile Phi-3/3.5 de mai jos rămân obiectivele de învățare ale lecției
Obiectivele de învățare. Diagnosticul textual din [Foundry Local](#foundry-local-text-diagnostic)
verifică un model Phi separat, stocat în cache; nu parcurge exercițiile de viziune sau de
amestec de experți.

## Deosebirile dintre modelele lingvistice mari (LLM-uri) și modelele lingvistice mici (SLM-uri)

Atât LLM-urile, cât și SLM-urile se bazează pe principiile fundamentale ale învățării automate probabilistice și urmează abordări similare în ceea ce privește proiectarea arhitecturală, metodologiile de antrenare, procesele de generare a datelor și tehnicile de evaluare a modelelor. Totuși, câțiva factori-cheie diferențiază aceste două tipuri de modele.

## Aplicațiile modelelor lingvistice mici

SLM-urile au o gamă largă de aplicații, printre care:

- Chatboți: oferă asistență pentru clienți și interacționează conversațional cu utilizatorii.
- Crearea de conținut: îi ajută pe autori să genereze idei sau chiar să redacteze articole întregi.
- Educație: îi ajută pe elevi și studenți cu temele de scriere sau cu învățarea unor limbi noi.
- Accesibilitate: creează instrumente pentru persoanele cu dizabilități, cum ar fi sistemele de conversie a textului în vorbire.

**Dimensiune**
  
O diferență esențială dintre LLM-uri și SLM-uri ține de dimensiunea modelelor. LLM-urile, precum ChatGPT (GPT-4), pot avea, conform estimărilor, 1,76 trilioane de parametri, în timp ce SLM-urile open-source precum Mistral 7B sunt proiectate cu un număr semnificativ mai mic de parametri — aproximativ 7 miliarde. Această discrepanță se datorează în principal diferențelor dintre arhitecturile modelelor și procesele de antrenare. De exemplu, ChatGPT folosește un mecanism de self-attention într-un cadru encoder-decoder, în timp ce Mistral 7B folosește atenția cu fereastră glisantă, care permite o antrenare mai eficientă într-un model exclusiv decoder. Această variație arhitecturală are implicații profunde asupra complexității și performanței acestor modele.

**Înțelegere**

SLM-urile sunt, de regulă, optimizate pentru performanță în domenii specifice, ceea ce le face foarte specializate, dar le poate limita capacitatea de a oferi o înțelegere contextuală amplă în mai multe domenii ale cunoașterii. În schimb, LLM-urile urmăresc să simuleze inteligența umană la un nivel mai cuprinzător. Antrenate pe seturi de date vaste și diverse, LLM-urile sunt concepute să funcționeze bine într-o varietate de domenii, oferind mai multă versatilitate și adaptabilitate. Prin urmare, LLM-urile sunt mai potrivite pentru o gamă mai largă de sarcini ulterioare, precum procesarea limbajului natural și programarea.

**Calcul**

Antrenarea și implementarea LLM-urilor necesită resurse intensive și adesea o infrastructură de calcul importantă, inclusiv clustere GPU de mari dimensiuni. De exemplu, antrenarea de la zero a unui model precum ChatGPT poate necesita mii de GPU-uri pe perioade îndelungate. În schimb, SLM-urile, având mai puțini parametri, sunt mai accesibile din perspectiva resurselor de calcul. Modele precum Mistral 7B pot fi antrenate și rulate pe mașini locale echipate cu GPU-uri de putere moderată, deși antrenarea necesită totuși mai multe ore și mai multe GPU-uri.

**Părtinire**

Părtinirea este o problemă cunoscută a LLM-urilor, cauzată în principal de natura datelor de antrenare. Aceste modele se bazează adesea pe date brute, disponibile public pe internet, care pot subreprezenta sau reprezenta incorect anumite grupuri, pot introduce etichetări eronate ori pot reflecta părtiniri lingvistice influențate de dialect, variații geografice și reguli gramaticale. În plus, complexitatea arhitecturilor LLM poate accentua involuntar părtinirea, care poate trece neobservată fără o ajustare fină atentă. Pe de altă parte, SLM-urile, fiind antrenate pe seturi de date mai restrânse și specifice domeniului, sunt în mod inerent mai puțin susceptibile la astfel de părtiniri, deși nu sunt imune la ele.

**Inferență**

Dimensiunea redusă a SLM-urilor le oferă un avantaj semnificativ în ceea ce privește viteza inferenței, permițându-le să genereze rezultate eficient pe hardware local, fără a necesita procesare paralelă extinsă. În schimb, LLM-urile, din cauza dimensiunii și complexității lor, necesită adesea resurse de calcul paralele considerabile pentru a obține timpi de inferență acceptabili. Prezența mai multor utilizatori simultani încetinește și mai mult timpul de răspuns al LLM-urilor, mai ales când sunt implementate la scară largă.

În concluzie, deși atât LLM-urile, cât și SLM-urile au la bază învățarea automată, ele diferă semnificativ în privința dimensiunii modelului, cerințelor de resurse, înțelegerii contextuale, susceptibilității la părtinire și vitezei de inferență. Aceste diferențe reflectă adecvarea lor pentru diverse cazuri de utilizare: LLM-urile sunt mai versatile, dar necesită multe resurse, în timp ce SLM-urile oferă eficiență specifică domeniului, cu cerințe de calcul mai mici.

***Notă: în această lecție, vom prezenta SLM folosind Microsoft Phi-3 / 3.5 ca exemplu.***

## Prezentare Phi-3 / Familia Phi-3.5

Familia Phi-3 / 3.5 vizează în principal scenarii de utilizare pentru text, viziune și agenți (MoE) :

### Phi-3 / 3.5 Instruct

Este destinat în principal generării de text, completării conversațiilor și extragerii de informații din conținut etc.

**Phi-3-mini**

Modelul lingvistic de 3,8B a fost oferit pe Microsoft Foundry și distribuit prin Hugging Face și Ollama. Oferta găzduită de Microsoft a fost retrasă; disponibilitatea ponderilor pentru descărcare și a mediilor locale de execuție trebuie verificată separat. Modelele Phi-3 depășesc semnificativ modelele lingvistice de dimensiuni egale sau mai mari în evaluări de referință importante (consultați mai jos valorile de referință; valorile mai mari sunt mai bune). Phi-3-mini depășește modele de două ori mai mari, iar Phi-3-small și Phi-3-medium depășesc modele mai mari, inclusiv GPT-3.5.

**Phi-3-small și medium**

Cu doar 7B de parametri, Phi-3-small depășește GPT-3.5T într-o varietate de evaluări de referință pentru limbaj, raționament, programare și matematică.

Phi-3-medium, cu 14B de parametri, continuă această tendință și depășește Gemini 1.0 Pro.

**Phi-3.5-mini**

Îl putem considera o versiune îmbunătățită a Phi-3-mini. Numărul de parametri rămâne neschimbat, dar modelul oferă suport îmbunătățit pentru mai multe limbi (acceptă peste 20 de limbi: arabă, chineză, cehă, daneză, neerlandeză, engleză, finlandeză, franceză, germană, ebraică, maghiară, italiană, japoneză, coreeană, norvegiană, poloneză, portugheză, rusă, spaniolă, suedeză, thailandeză, turcă și ucraineană) și adaugă un suport mai bun pentru contexte lungi.

Phi-3.5-mini, cu 3,8B de parametri, depășește modelele lingvistice de aceeași dimensiune și este la nivelul modelelor de două ori mai mari.

### Phi-3 / 3.5 Vision

Putem considera modelul Instruct din Phi-3/3.5 drept capacitatea lui Phi de a înțelege, iar Vision este ceea ce îi oferă lui Phi ochi pentru a înțelege lumea.


**Phi-3-Vision**

Phi-3-vision, cu doar 4,2B de parametri, continuă această tendință și depășește modele mai mari, precum Claude-3 Haiku și Gemini 1.0 Pro V, la sarcini generale de raționament vizual, OCR și înțelegere a tabelelor și diagramelor.


**Phi-3.5-Vision**

Phi-3.5-Vision este, de asemenea, o versiune îmbunătățită a Phi-3-Vision, cu suport adăugat pentru mai multe imagini. O puteți considera o îmbunătățire a capacităților vizuale: modelul nu doar poate vedea imagini, ci și videoclipuri.

Phi-3.5-vision depășește modele mai mari, precum Claude-3.5 Sonnet și Gemini 1.5 Flash, la sarcini de OCR și de înțelegere a tabelelor și diagramelor, fiind la același nivel la sarcinile generale de raționament privind cunoștințele vizuale. Acceptă intrări cu mai multe cadre, adică poate efectua raționamente pe baza mai multor imagini de intrare


### Phi-3.5-MoE

***Amestec de experți(MoE)*** permite preantrenarea modelelor cu mult mai puține resurse de calcul, ceea ce înseamnă că puteți mări semnificativ dimensiunea modelului sau a setului de date cu același buget de calcul ca pentru un model dens. Mai exact, un model MoE ar trebui să atingă aceeași calitate ca echivalentul său dens, dar mult mai rapid în timpul preantrenării.

Phi-3.5-MoE cuprinde 16 module expert de 3,8B. Cu doar 6,6B de parametri activi, Phi-3.5-MoE atinge un nivel similar de raționament, înțelegere a limbajului și matematică precum modele mult mai mari

Putem folosi modelul familiei Phi-3/3.5 în funcție de diferite scenarii. Spre deosebire de LLM, puteți implementa Phi-3/3.5-mini sau Phi-3/3.5-Vision pe dispozitive edge.


## Cum se utilizează modelele familiei Phi-3/3.5

Ne propunem să folosim Phi-3/3.5 în diferite scenarii. În continuare, vom folosi Phi-3/3.5 în funcție de diverse scenarii.

![phi3](../../../translated_images/ro/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferență prin API-uri cloud

**Modele Microsoft Foundry**

> **Notă:** GitHub Models a fost retras la sfârșitul lunii iulie 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) este alternativa directă.

> **Blocaj privind ciclul de viață (verificat la 11 decembrie 2026):** Ofertele găzduite Phi-3/3.5 au fost retrase din Microsoft Foundry. Următoarele modele Phi-4 găzduite vor fi retrase la **17 ianuarie 2027**, așadar, nu respectă termenul-limită al cursului pentru **11 iunie 2027** . Nu le configurați ca înlocuitori pentru șase luni. Consultați [analiza ciclului de viață al furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Comparațiile de mai jos prezintă scenariile didactice originale, nu o
recomandare actuală de implementare. Ponderile descărcabile, mediile locale de execuție și găzduirea oferită de terți au licențe și politici de asistență separate; niciuna nu este certificată de
data retragerii
unei oferte găzduite de Microsoft.

- Demonstrație: comparație între efectele Phi-3-mini și Phi-3.5-mini în scenarii în limba chineză

![phi3](../../../translated_images/ro/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ro/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Exercițiile cloud pentru text, viziune și MoE rămân blocate până la verificarea unei opțiuni de găzduire Phi
acceptate pe întreaga perioadă de învățare necesară. Un model exclusiv textual
nu poate înlocui un model de viziune, iar inferența cu un model dens nu demonstrează funcționarea MoE. Consultați
de asemenea, [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
pentru informații de fond despre implementare; și exemplele sale necesită verificările de ciclu de viață
și de capabilități de mai sus.


**NVIDIA NIM**

Pe lângă catalogul cloud Microsoft Foundry Models, puteți folosi și [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) pentru a efectua apeluri asociate. Puteți accesa NVIDIA NIM pentru a efectua apelurile API ale familiei Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) este un set de microservicii de inferență accelerate, concepute pentru a-i ajuta pe dezvoltatori să implementeze eficient modele de IA în diverse medii, inclusiv în cloud, în centre de date și pe stații de lucru.

Iată câteva caracteristici cheie ale NVIDIA NIM:

- **Ușurința implementării:** NIM permite implementarea modelelor AI cu o singură comandă, facilitând integrarea lor în fluxurile de lucru existente.
- **Performanță optimizată:** Folosește motoarele de inferență preoptimizate de NVIDIA, precum TensorRT și TensorRT-LLM, pentru a asigura latență redusă și debit mare.
- **Scalabilitate:** NIM acceptă scalarea automată pe Kubernetes, permițându-i să gestioneze eficient sarcini de lucru variabile.
- **Securitate și control:** Organizațiile pot păstra controlul asupra datelor și aplicațiilor găzduind pe propria infrastructură gestionată microserviciile NIM.
- **API-uri standard:** NIM oferă API-uri standard în industrie, facilitând crearea și integrarea aplicațiilor AI, precum chatboturi, asistenți AI și altele.

NIM face parte din NVIDIA AI Enterprise, care urmărește să simplifice implementarea și operaționalizarea modelelor AI, asigurându-se că acestea rulează eficient pe GPU-urile NVIDIA.

- Demonstrație: Folosirea NVIDIA NIM pentru a apela Phi-3.5-Vision-API  [[Faceți clic pe acest link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Rularea locală a modelului/Phi-3 3.5
Inferența în contextul Phi-3 sau al oricărui model lingvistic, precum GPT-3, se referă la procesul de generare a răspunsurilor sau predicțiilor pe baza datelor de intrare primite. Când îi furnizați lui Phi-3 un prompt sau o întrebare, acesta folosește rețeaua neuronală antrenată pentru a deduce răspunsul cel mai probabil și relevant, analizând tiparele și relațiile din datele pe care a fost antrenat.

**Transformers de la Hugging Face**
Hugging Face Transformers este o bibliotecă puternică, concepută pentru procesarea limbajului natural (PLN) și alte sarcini de învățare automată. Iată câteva aspecte esențiale despre aceasta:

1. **Modele preantrenate**: Oferă mii de modele preantrenate care pot fi folosite pentru diverse sarcini, precum clasificarea textului, recunoașterea entităților numite, răspunsul la întrebări, rezumarea, traducerea și generarea de text.

2. **Interoperabilitatea cadrelor de lucru**: Biblioteca acceptă mai multe cadre de lucru pentru învățarea profundă, inclusiv PyTorch, TensorFlow și JAX. Astfel, puteți antrena un model într-un cadru de lucru și îl puteți folosi în altul.

3. **Capacități multimodale**: Pe lângă PLN, Hugging Face Transformers acceptă și sarcini de viziune computerizată (de exemplu, clasificarea imaginilor și detectarea obiectelor) și de procesare audio (de exemplu, recunoașterea vorbirii și clasificarea audio).

4. **Ușurință în utilizare**: Biblioteca oferă API-uri și instrumente pentru a descărca și ajusta cu ușurință modelele, fiind accesibilă atât începătorilor, cât și experților.

5. **Comunitate și resurse**: Hugging Face are o comunitate activă și o documentație amplă, tutoriale și ghiduri care îi ajută pe utilizatori să înceapă și să profite la maximum de bibliotecă.
[documentația oficială](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) sau [depozitul lor GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Aceasta este metoda folosită cel mai frecvent, dar necesită și accelerare GPU. La urma urmei, scenarii precum Vision și MoE presupun multe calcule, care vor fi foarte lente pe CPU dacă nu sunt cuantizate.


- Demonstrație: Folosirea Transformer pentru a apela Phi-3.5-Instruct [Faceți clic pe acest link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstrație: Folosirea Transformer pentru a apela Phi-3.5-Vision [Faceți clic pe acest link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstrație: Folosirea Transformer pentru a apela Phi-3.5-MoE [Faceți clic pe acest link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) este o platformă concepută pentru a facilita rularea locală pe computerul dvs. a modelelor lingvistice mari (MLM) precum Llama 3.1, Phi 3, Mistral și Gemma 2, printre altele. Platforma simplifică procesul prin gruparea ponderilor modelului, a configurației și a datelor într-un singur pachet, facilitând personalizarea și crearea propriilor modele de către utilizatori. Ollama este disponibilă pentru macOS, Linux și Windows. Este un instrument excelent dacă doriți să experimentați cu MLM-uri sau să le implementați fără a depinde de servicii cloud. Ollama este cea mai directă metodă; trebuie doar să executați următoarea comandă.


```bash

ollama run phi3.5

```

### Diagnosticarea textului cu Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) rulează
inferența pe propriul hardware, fără abonament cloud sau cheie API pentru model.
Instalarea inițială, descărcarea modelelor și descărcarea furnizorilor de execuție necesită
o conexiune la rețea și suficient spațiu pe disc. Un **furnizor de execuție** este componenta de
execuție care rulează modelul pe CPU, GPU sau NPU.

Acest diagnostic opțional a fost verificat cu CLI **0.14.0** și cu varianta CPU
din memoria cache **`Phi-4-mini-instruct-generic-cpu:5`**. Atât solicitările CLI, cât și cele din OpenAI SDK
au returnat text. Atât [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
cât și [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sunt în previzualizare: documentația lor permite modificări incompatibile fără notificare.
**Un interval de asistență de șase luni nu este confirmat.** Considerați acest lucru un diagnostic actual al textului
nu finalizarea acestei lecții și nici înlocuirea laboratoarelor cloud.

Instalați mediul de execuție folosind [ghidul de configurare Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Rulați comenzile următoare pe computerul dvs. local, nu în Codespaces sau într-un container de dezvoltare. În CLI 0.14.0, inspectați serverul existent și modelul selectat:
Rulați comenzile următoare pe computerul dvs. local, nu în Codespaces sau într-un container de dezvoltare. În CLI 0.14.0, inspectați serverul existent și modelul selectat:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Dacă nu rulează niciun server, porniți-l cu `foundry server start`. Dacă modelul selectat
nu se află în memoria cache, verificați mai întâi licența, dimensiunea descărcării și hardware-ul acceptat.
Descărcarea este o operațiune separată, explicită:

```shell
foundry model download phi-4-mini
```

După ce modelul se află în memoria cache, încercați o solicitare scurtă. Aceasta verifică generarea, nu
acuratețea modelului sau durata perioadei de asistență:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Apoi, folosiți mediul Python al cursului cu pachetul `openai` instalat.
Din rădăcina depozitului, rulați [diagnosticarea Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Scriptul citește adresa curentă de loopback a serverului și ID-ul modelului selectat efectiv de CLI.
Nu descarcă un model, nu pornește un server și nu folosește acreditări cloud.
Portul se poate schimba între rulări, așa că nu copiați o adresă veche.
Dacă modelul selectat nu este în memoria cache sau serverul nu este pregătit, scriptul se oprește cu o
explicație.

Foundry Local folosește `/v1/chat/completions` aici, nu ruta cloud
`/openai/v1/responses` Cheia substituentă este necesară doar pentru interfața clientului OpenAI; nu este un secret Azure.
Înlocuirea doar a endpointului
nu poate adapta exercițiile cursului despre istoricul Responses, încorporări, imagini, agenți găzduiți sau ajustare fină.
În cadrul acestui diagnostic nu a fost validat niciun exercițiu local de viziune, MoE sau executare de instrumente.
În cadrul acestui diagnostic nu a fost validat niciun exercițiu local de viziune, MoE sau executare de instrumente.

**ONNX Runtime pentru GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) este un accelerator de învățare automată, multiplatformă, pentru inferență și antrenare. ONNX Runtime pentru inteligență artificială generativă (GENAI) este un instrument puternic care vă ajută să rulați eficient modele de inteligență artificială generativă pe diverse platforme. 

## Ce este ONNX Runtime?
ONNX Runtime este un proiect cu sursă deschisă care permite inferența de înaltă performanță a modelelor de învățare automată. Acceptă modele în formatul Open Neural Network Exchange (ONNX) , un standard pentru reprezentarea modelelor de învățare automată. Inferența cu ONNX Runtime poate oferi experiențe mai rapide clienților și costuri mai mici, acceptând modele din cadre de lucru pentru învățare profundă precum PyTorch și TensorFlow/Keras, precum și din biblioteci clasice de învățare automată precum scikit-learn, LightGBM, XGBoost etc. ONNX Runtime este compatibil cu diverse tipuri de hardware, drivere și sisteme de operare și oferă performanță optimă folosind acceleratoare hardware, acolo unde sunt disponibile, împreună cu optimizări și transformări ale grafului.

## Ce este inteligența artificială generativă?
Inteligența artificială generativă se referă la sisteme AI care pot genera conținut nou, precum text, imagini sau muzică, pe baza datelor cu care au fost antrenate. Printre exemple se numără modelele lingvistice precum GPT-3 și modelele de generare a imaginilor precum Stable Diffusion. Biblioteca ONNX Runtime pentru GenAI furnizează bucla de inteligență artificială generativă pentru modelele ONNX, incluzând inferența cu ONNX Runtime, procesarea logits, căutarea și eșantionarea, precum și gestionarea memoriei cache KV.

## ONNX Runtime pentru GENAI
ONNX Runtime pentru GENAI extinde capacitățile ONNX Runtime pentru a accepta modele de inteligență artificială generativă. Iată câteva caracteristici cheie:

- **Asistență pentru o gamă largă de platforme:** Funcționează pe diverse platforme, inclusiv Windows, Linux, macOS, Android și iOS.
- **Asistență pentru modele:** Acceptă multe modele populare de inteligență artificială generativă, precum LLaMA, GPT-Neo, BLOOM și altele.
- **Optimizarea performanței:** Include optimizări pentru diferite acceleratoare hardware, precum GPU-uri NVIDIA, GPU-uri AMD și altele2.
- **Ușurință în utilizare:** Oferă API-uri pentru integrarea facilă în aplicații, permițând generarea de text, imagini și alt conținut cu un minim de cod
- Utilizatorii pot apela o metodă de generare de nivel înalt() sau pot rula fiecare iterație a modelului într-o buclă, generând câte un token și actualizând opțional parametrii de generare în interiorul buclei.
- ONNX Runtime acceptă și căutarea greedy/căutarea beam și eșantionarea TopP și TopK pentru generarea secvențelor de tokenuri, precum și procesarea logits încorporată, de exemplu penalizări pentru repetiții. De asemenea, puteți adăuga cu ușurință funcții personalizate de evaluare.

## Noțiuni introductive
Pentru a începe să folosiți ONNX Runtime pentru GENAI, urmați acești pași:

### Instalați ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalați extensiile Generative AI:
```Python
pip install onnxruntime-genai
```

### Rulați un model: Iată un exemplu simplu în Python:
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
### Demonstrație: Folosirea ONNX Runtime GenAI pentru a apela Phi-3.5-Vision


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

Pe lângă metodele de referință ONNX Runtime, Ollama și Foundry Local, putem realiza și referința modelelor cuantizate folosind metodele de referință pentru modele oferite de diverși producători. De exemplu, cadrul Apple MLX cu Apple Metal, Qualcomm QNN cu NPU, Intel OpenVINO cu CPU/GPU etc. Puteți găsi mai mult conținut și în [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mai multe

Am învățat noțiunile de bază despre Phi-3/3.5 Family, dar pentru a afla mai multe despre SLM avem nevoie de mai multe cunoștințe. Puteți găsi răspunsurile în Phi-3 Cookbook. Dacă doriți să aflați mai multe, vizitați [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->