# Explorarea și compararea diferitelor LLM-uri

[![Explorarea și compararea diferitelor LLM-uri](../../../translated_images/ro/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

În lecția precedentă, am văzut cum IA generativă schimbă peisajul tehnologic, cum funcționează modelele lingvistice mari (LLM-uri) și cum o companie — precum startupul nostru — le poate aplica în cazurile sale de utilizare și poate crește! În acest capitol, ne propunem să comparăm și să evidențiem diferențele dintre diverse tipuri de modele lingvistice mari (LLM-uri) pentru a le înțelege avantajele și dezavantajele.

Următorul pas în călătoria startupului nostru este explorarea peisajului actual al LLM-urilor și înțelegerea modelelor potrivite pentru cazul nostru de utilizare.

## Introducere

În această lecție vom aborda:

- Diferitele tipuri de LLM-uri din peisajul actual.
- Testarea, iterarea și compararea diferitelor modele pentru cazul dvs. de utilizare în Azure.
- Modul de implementare a unui LLM.

## Obiective de învățare

După parcurgerea acestei lecții, veți putea:

- Să selectați modelul potrivit pentru cazul dvs. de utilizare.
- Să înțelegeți cum să testați, să iterați și să îmbunătățiți performanța modelului.
- Să știți cum implementează companiile modelele.

## Înțelegerea diferitelor tipuri de LLM-uri

LLM-urile pot fi clasificate în mai multe categorii, în funcție de arhitectură, datele de antrenare și cazul de utilizare. Înțelegerea acestor diferențe va ajuta startupul nostru să selecteze modelul potrivit pentru scenariul său și să înțeleagă cum să testeze, să itereze și să îmbunătățească performanța.

Există multe tipuri diferite de modele LLM; alegerea modelului depinde de scopul utilizării, de datele dvs., de cât sunteți dispuși să plătiți și de alți factori.

În funcție de utilizarea vizată a modelelor — pentru text, audio, video, generare de imagini și altele — este posibil să optați pentru un alt tip de model.

- **Recunoaștere audio și vocală**. Modelele de tip Whisper sunt în continuare utile pentru recunoașterea vocală de uz general, însă opțiunile pentru producție includ acum și modele mai noi de transcriere vocală, precum `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, precum și variante pentru diarizare. Evaluați acoperirea lingvistică, diarizarea, asistența în timp real, latența și costul pentru scenariul dvs. Aflați mai multe în [documentația OpenAI privind transcrierea vocală](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generarea de imagini**. DALL-E și Midjourney sunt opțiuni cunoscute pentru generarea de imagini, însă API-urile actuale de imagini OpenAI se bazează în principal pe modelele GPT Image, precum `gpt-image-2`, iar Stable Diffusion, Imagen, Flux și alte familii de modele sunt, de asemenea, alegeri frecvente. Comparați respectarea prompturilor, suportul pentru editare, controlul stilului, cerințele de siguranță și licențierea. Aflați mai multe în [ghidul OpenAI pentru generarea de imagini](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) și în capitolul 9 al acestui curriculum.

- **Generarea de text**. Modelele lingvistice includ în prezent modele de ultimă generație, modele de raționament, modele mai mici cu latență redusă și modele cu ponderi deschise. Printre exemplele actuale se numără modelele OpenAI GPT-5.x, modelele Anthropic Claude 4.x, modelele Google Gemini 3.x, modelele Meta Llama 4 și modelele Mistral. Nu alegeți doar în funcție de data lansării sau de preț; comparați calitatea pentru sarcina vizată, latența, fereastra de context, utilizarea instrumentelor, comportamentul de siguranță, disponibilitatea regională și costul total. Un punct de pornire bun este [catalogul de modele Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) pentru a compara modelele disponibile în Azure.

- **Multimodalitate**. Multe modele actuale pot procesa mai mult decât text. Unele acceptă imagini, audio sau video ca intrări; altele pot apela instrumente; iar modelele specializate pot genera imagini, audio sau video. De exemplu, modelele OpenAI actuale acceptă intrări text și imagini, modelele Gemini pot accepta intrări text, cod, imagini, audio și video, în funcție de variantă, iar Llama 4 Scout și Maverick sunt modele multimodale native cu ponderi deschise. Verificați întotdeauna fișa fiecărui model pentru modalitățile de intrare și de ieșire acceptate înainte de a construi un flux de lucru bazat pe acesta.

Selectarea unui model vă oferă anumite capacități de bază, care însă s-ar putea să nu fie suficiente. Adesea, aveți date specifice companiei pe care trebuie să le puneți cumva la dispoziția LLM-ului. Există câteva opțiuni de abordare, pe care le vom detalia în secțiunile următoare.

### Modele de bază și LLM-uri

Termenul „model de bază” a fost [introdus de cercetătorii de la Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) și definit ca un model de IA care îndeplinește anumite criterii, precum:

- **Sunt antrenate prin învățare nesupravegheată sau auto-supervizată**, adică sunt antrenate pe date multimodale neetichetate și nu necesită adnotarea sau etichetarea manuală a datelor în procesul de antrenare.
- **Sunt modele foarte mari**, bazate pe rețele neuronale foarte profunde, antrenate cu miliarde de parametri.
- **De regulă, sunt concepute pentru a servi drept „bază” pentru alte modele**, adică pot fi folosite ca punct de plecare pentru construirea altor modele, prin ajustare fină.

![Modele de bază și LLM-uri](../../../translated_images/ro/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [Ghid esențial despre modelele de bază și modelele lingvistice mari | de Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Pentru a clarifica și mai mult această distincție, să luăm ChatGPT ca exemplu istoric. Primele versiuni ale ChatGPT au folosit GPT-3.5 ca model de bază. Apoi, OpenAI a folosit date specifice conversațiilor și tehnici de aliniere pentru a crea o versiune ajustată, cu performanțe mai bune în scenarii conversaționale, precum chatboturile. Serviciile moderne de IA comută adesea între mai multe variante de modele, așadar numele serviciului și numele modelului de bază nu sunt întotdeauna identice.

![Model de bază](../../../translated_images/ro/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Cu ponderi deschise/față de modelele cu sursă deschisă și cele proprietare

O altă modalitate de a clasifica LLM-urile este să vedem dacă au ponderi deschise, cod sursă deschis sau sunt proprietare.

Modelele cu sursă deschisă și cele cu ponderi deschise pun la dispoziție artefactele modelului pentru examinare, descărcare sau personalizare, însă licențele lor diferă. Unele sunt complet open source, în timp ce altele au ponderi deschise, dar impun restricții de utilizare. Acestea pot fi utile atunci când o companie are nevoie de mai mult control asupra implementării, localizării datelor, costurilor sau personalizării. Totuși, înainte de utilizarea în producție, echipele trebuie să verifice condițiile licenței, costurile de servire, mentenanța, actualizările de securitate și calitatea evaluării. Printre exemple se numără [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), unele [modele Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)și multe modele găzduite pe [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Modelele proprietare sunt deținute și găzduite de un furnizor. Aceste modele sunt adesea optimizate pentru utilizarea gestionată în producție și pot oferi asistență solidă, sisteme de siguranță, integrarea instrumentelor și scalabilitate. Totuși, de regulă, clienții nu pot examina sau modifica ponderile modelului și trebuie să analizeze condițiile furnizorului privind confidențialitatea, păstrarea datelor, conformitatea și utilizarea acceptabilă. Printre exemple se numără [modelele OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)și [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Generare de reprezentări vectoriale, imagini, text și cod

LLM-urile pot fi clasificate și în funcție de rezultatul pe care îl generează.

Modelele de reprezentări vectoriale transformă textul într-o formă numerică, numită reprezentare vectorială, care reprezintă numeric textul de intrare. Reprezentările vectoriale ajută mașinile să înțeleagă mai ușor relațiile dintre cuvinte sau propoziții și pot fi folosite ca intrări de alte modele, precum modelele de clasificare sau de grupare, care au performanțe mai bune cu date numerice. Modelele de reprezentări vectoriale sunt adesea folosite pentru învățarea prin transfer, în care un model este construit pentru o sarcină surogat pentru care există o cantitate mare de date, iar apoi ponderile modelului (reprezentărilor vectoriale) sunt reutilizate pentru alte sarcini ulterioare. Un exemplu din această categorie este [modelul OpenAI de reprezentări vectoriale](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Reprezentare vectorială](../../../translated_images/ro/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modelele de generare de imagini sunt modele care generează imagini. Acestea sunt folosite adesea pentru editarea, sinteza și transformarea imaginilor. Modelele de generare de imagini sunt antrenate, de regulă, pe seturi mari de date cu imagini, precum [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), și pot fi folosite pentru a genera imagini noi sau pentru a edita imagini existente prin tehnici de completare a zonelor, super-rezoluție și colorizare. Printre exemple se numără [modelele GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modelele Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)și modelele Imagen.

![Generare de imagini](../../../translated_images/ro/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modelele de generare de text și cod sunt modele care generează text sau cod. Acestea sunt folosite adesea pentru rezumarea textului, traducere și răspunsuri la întrebări. Modelele de generare de text sunt antrenate, de regulă, pe seturi mari de date text, precum [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), și pot fi folosite pentru a genera text nou sau pentru a răspunde la întrebări. Modelele de generare de cod, precum [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sunt adesea antrenate pe seturi mari de cod, cum ar fi GitHub, și pot fi folosite pentru a genera cod nou sau pentru a remedia erori în codul existent.

![Generare de text și cod](../../../translated_images/ro/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Arhitecturi encoder-decoder și decoder-only

Pentru a discuta despre diferitele tipuri de arhitecturi LLM, să folosim o analogie.

Imaginați-vă că managerul v-a dat sarcina de a scrie un test pentru elevi. Aveți doi colegi; unul se ocupă de crearea conținutului, iar celălalt de revizuirea acestuia.

Creatorul de conținut este precum un model decoder-only: poate analiza subiectul, poate vedea ce ați scris deja și apoi poate continua să genereze conținut pe baza contextului respectiv. Aceste modele sunt foarte bune la scrierea de conținut captivant și informativ, însă nu sunt întotdeauna cea mai bună alegere atunci când sarcina constă doar în clasificarea, regăsirea sau codificarea informațiilor. Exemple de familii de modele decoder-only sunt modelele GPT și Llama.

Evaluatorul este precum un model encoder-only: analizează cursul redactat și răspunsurile, observând relațiile dintre ele și înțelegând contextul, însă nu este bun la generarea de conținut. BERT este un exemplu de model encoder-only.

Imaginați-vă că am avea și pe cineva care ar putea atât să creeze, cât și să revizuiască testul; acesta ar fi un model encoder-decoder. BART și T5 sunt câteva exemple.

### Serviciu și model

Acum, să discutăm despre diferența dintre un serviciu și un model. Un serviciu este un produs oferit de un furnizor de servicii cloud și constă adesea dintr-o combinație de modele, date și alte componente. Un model este componenta de bază a unui serviciu și este adesea un model de bază, precum un LLM.

Serviciile sunt adesea optimizate pentru utilizarea în producție și sunt, de regulă, mai ușor de folosit decât modelele, datorită interfeței grafice. Totuși, serviciile nu sunt întotdeauna gratuite și pot necesita un abonament sau o plată pentru utilizare, în schimbul accesului la echipamentele și resursele proprietarului serviciului, al optimizării cheltuielilor și al scalării facile. Un exemplu de serviciu este [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), care oferă un plan tarifar cu plată în funcție de utilizare, ceea ce înseamnă că utilizatorii sunt taxați proporțional cu volumul de utilizare a serviciului. Azure OpenAI Service oferă, de asemenea, securitate de nivel enterprise și un cadru de IA responsabilă, pe lângă capacitățile modelelor.

Modelele sunt artefacte ale rețelelor neuronale: parametri, ponderi, arhitectură, tokenizer și configurația aferentă. Pentru a rula un model local sau într-un mediu privat sunt necesare hardware adecvat, infrastructură de servire, monitorizare și fie o licență compatibilă cu sursa deschisă, cu ponderi deschise/sau o licență comercială. Modelele cu ponderi deschise, precum Llama 4 sau modelele Mistral, pot fi găzduite autonom, însă necesită în continuare putere de calcul și expertiză operațională.

## Cum să testați și să iterați cu diferite modele pentru a le înțelege performanța în Azure

După ce echipa noastră a explorat peisajul actual al LLM-urilor și a identificat câteva opțiuni potrivite pentru scenariile sale, următorul pas este să le testeze cu propriile date și în propriile fluxuri de lucru. Acesta este un proces iterativ, bazat pe experimente și măsurători.
Majoritatea modelelor menționate în paragrafele anterioare (modelele OpenAI, modelele cu ponderi deschise precum Llama 4 și Mistral, precum și modelele Hugging Face) sunt disponibile în [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), denumit anterior Azure AI Studio/Azure AI Foundry este o platformă Azure unificată pentru dezvoltarea aplicațiilor și agenților IA. Ajută dezvoltatorii să gestioneze întregul ciclu de viață, de la experimentare și evaluare până la implementare, monitorizare și guvernanță. Catalogul de modele din Microsoft Foundry permite utilizatorului să:

- Găsească în catalog modelul de bază dorit, inclusiv modele comercializate de Azure și modele de la parteneri și furnizori din comunitate. Utilizatorii pot filtra după sarcină, furnizor, licență, opțiune de implementare sau nume.

![Catalogul de modele](../../../translated_images/ro/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Consulte fișa modelului, care include o descriere detaliată a utilizării preconizate și a datelor de antrenare, exemple de cod și rezultatele evaluărilor din biblioteca internă de evaluări.

![Fișa modelului](../../../translated_images/ro/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Compare rezultatele de referință pentru modele și seturi de date disponibile în industrie, pentru a stabili care corespunde scenariului de afaceri, prin intermediul panoului [Evaluări comparative ale modelelor](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Evaluări comparative ale modelelor](../../../translated_images/ro/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Ajusteze fin modelele acceptate pe date de antrenare personalizate, pentru a îmbunătăți performanța modelului într-un anumit flux de lucru, folosind funcțiile de experimentare și urmărire din Microsoft Foundry.

![Ajustarea fină a modelului](../../../translated_images/ro/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Implementeze modelul original preantrenat sau versiunea ajustată fin la un punct final de inferență la distanță, în timp real, utilizând opțiuni de calcul gestionat sau implementare fără server, pentru a permite aplicațiilor să îl folosească.

![Implementarea modelului](../../../translated_images/ro/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nu toate modelele din catalog sunt disponibile în prezent pentru ajustare fină și/sau pentru implementare cu plată în funcție de utilizare. Consultați fișa modelului pentru detalii despre capacitățile și limitările acestuia.

## Îmbunătățirea rezultatelor LLM-urilor

Am explorat împreună cu echipa startup-ului nostru diferite tipuri de LLM-uri și o platformă cloud (Microsoft Foundry) care ne permite să comparăm diferite modele, să le evaluăm pe baza datelor de testare, să le îmbunătățim performanța și să le implementăm pe puncte finale de inferență.

Dar când ar trebui să ia în considerare ajustarea fină a unui model, în loc să folosească unul preantrenat? Există și alte abordări pentru a îmbunătăți performanța modelului în anumite sarcini?

O companie poate folosi mai multe abordări pentru a obține rezultatele dorite de la un LLM. La implementarea unui LLM în producție, puteți alege modele de diferite tipuri și cu diferite grade de instruire, fiecare având niveluri diferite de complexitate, cost și calitate. Iată câteva abordări:

- **Ingineria prompturilor cu context**. Ideea este să oferiți suficient context în prompt pentru a vă asigura că obțineți răspunsurile de care aveți nevoie.

- **Generarea augmentată prin recuperare (RAG)**. De exemplu, datele dvs. pot exista într-o bază de date sau la un punct final web. Pentru a vă asigura că aceste date, sau un subset al acestora, sunt incluse atunci când formulați promptul, puteți prelua datele relevante și le puteți adăuga la promptul utilizatorului.

- **Model ajustat fin**. În acest caz, ați instruit modelul suplimentar cu propriile date, ceea ce l-a făcut mai precis și mai receptiv la nevoile dvs., dar poate fi costisitor.

![Implementarea LLM-urilor](../../../translated_images/ro/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [Patru moduri în care companiile implementează LLM-uri | Blogul Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Ingineria prompturilor cu context

LLM-urile preantrenate funcționează foarte bine pentru sarcini generale de limbaj natural, chiar și atunci când li se oferă un prompt scurt, cum ar fi o propoziție de completat sau o întrebare — așa-numita învățare „zero-shot”.

Totuși, cu cât utilizatorul își poate formula mai bine solicitarea, oferind o cerere detaliată și exemple — contextul —, cu atât răspunsul va fi mai precis și mai apropiat de așteptările utilizatorului. În acest caz, vorbim despre învățare „one-shot” dacă promptul include un singur exemplu și despre învățare „few-shot” dacă include mai multe exemple.
Ingineria prompturilor cu context este cea mai rentabilă abordare pentru a începe.

### Generarea augmentată prin recuperare (RAG)

LLM-urile au limitarea că pot folosi doar datele utilizate în timpul instruirii pentru a genera un răspuns. Asta înseamnă că nu cunosc faptele petrecute după procesul de instruire și nu pot accesa informații nepublice (precum datele companiei).
Acest lucru poate fi depășit prin RAG, o tehnică ce completează promptul cu date externe, sub formă de fragmente de documente, ținând cont de limitele lungimii promptului. Această abordare este susținută de instrumente pentru baze de date vectoriale (precum [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) care preiau fragmentele utile din diverse surse de date predefinite și le adaugă la contextul promptului.

Această tehnică este foarte utilă atunci când o companie nu are suficiente date, timp sau resurse pentru a ajusta fin un LLM, dar dorește totuși să îmbunătățească performanța pentru o anumită sarcină și să reducă riscul unor răspunsuri halucinate, învechite sau nesusținute de informații.

### Model ajustat fin

Ajustarea fină este un proces care folosește învățarea prin transfer pentru a „adapta” modelul la o sarcină ulterioară sau pentru a rezolva o problemă specifică. Spre deosebire de învățarea few-shot și de RAG, aceasta generează un model nou, cu ponderi și biasuri actualizate. Este nevoie de un set de exemple de antrenare, fiecare format dintr-o singură intrare (promptul) și ieșirea asociată acestuia (completarea).
Această abordare ar fi de preferat dacă:

- **Folosiți modele mai mici, specifice sarcinii**. O companie dorește să ajusteze fin un model mai mic pentru o sarcină restrânsă, în loc să formuleze prompturi repetate pentru un model de frontieră mai mare, obținând astfel o soluție mai rentabilă și mai rapidă.

- **Țineți cont de latență**. Latența este importantă pentru un anumit caz de utilizare, așadar nu este posibil să folosiți prompturi foarte lungi sau numărul de exemple din care modelul ar trebui să învețe depășește limita de lungime a promptului.

- **Adaptați comportamente stabile**. O companie are multe exemple de înaltă calitate și dorește ca modelul să respecte consecvent un tipar de sarcină, un format de ieșire, un ton sau un stil specific domeniului. Dacă problema principală este reprezentată de informații actuale sau de cunoștințe private care se schimbă des, folosiți RAG în loc să vă bazați doar pe ajustarea fină.

### Model antrenat

Antrenarea unui LLM de la zero este, fără îndoială, cea mai dificilă și complexă abordare, necesitând cantități enorme de date, personal calificat și putere de calcul adecvată. Această opțiune ar trebui luată în considerare doar dacă o companie are un caz de utilizare specific domeniului și o cantitate mare de date axate pe acel domeniu.

## Verificarea cunoștințelor

Care ar putea fi o abordare bună pentru a îmbunătăți rezultatele generate de un LLM?

1. Ingineria prompturilor cu context
1. RAG
1. Model ajustat fin

R: Toate trei pot fi utile. Începeți cu ingineria prompturilor și contextul pentru îmbunătățiri rapide și folosiți RAG atunci când modelul are nevoie de informații actuale sau de date private ale companiei. Alegeți ajustarea fină atunci când aveți suficiente exemple de înaltă calitate și aveți nevoie ca modelul să respecte consecvent o sarcină, un format, un ton sau un tipar specific domeniului.

## 🚀 Provocare

Aflați mai multe despre cum puteți [folosi RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) în compania dvs.

## Felicitări! Continuați să învățați

După ce terminați această lecție, consultați colecția noastră [de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

Treceți la Lecția 3, unde vom vedea cum să [dezvoltați în mod responsabil cu IA generativă](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->