# Explorarea și compararea diferitelor LLM-uri

[![Explorarea și compararea diferitelor LLM-uri](../../../translated_images/ro/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

În lecția anterioară, am văzut cum AI Generativ schimbă peisajul tehnologic, cum funcționează Modelele Mari de Limbaj (LLM-uri) și cum o afacere - precum startup-ul nostru - le poate aplica în cazurile lor de utilizare și poate crește! În acest capitol, ne propunem să comparăm și să contrastăm diferite tipuri de modele mari de limbaj (LLM-uri) pentru a înțelege avantajele și dezavantajele acestora.

Pasul următor în călătoria startup-ului nostru este explorarea peisajului actual al LLM-urilor și înțelegerea celor potrivite pentru cazul nostru de utilizare.

## Introducere

Această lecție va acoperi:

- Diferite tipuri de LLM-uri în peisajul actual.
- Testarea, iterarea și compararea diferitelor modele pentru cazul dumneavoastră de utilizare în Azure.
- Cum să implementați un LLM.

## Obiective de învățare

După finalizarea acestei lecții, veți putea să:

- Selectați modelul potrivit pentru cazul dumneavoastră de utilizare.
- Înțelegeți cum să testați, să iterați și să îmbunătățiți performanța modelului.
- Cunoașteți modul în care afacerile implementează modele.

## Înțelegerea diferitelor tipuri de LLM-uri

LLM-urile pot avea multiple clasificări bazate pe arhitectura lor, datele de antrenament și cazul de utilizare. Înțelegerea acestor diferențe va ajuta startup-ul nostru să selecteze modelul potrivit pentru scenariu și să înțeleagă cum să testeze, să itereze și să îmbunătățească performanța.

Există multe tipuri diferite de modele LLM, alegerea modelului depinde de scopul pentru care le folosiți, datele dumneavoastră, cât sunteți dispus să plătiți și altele.

În funcție de dacă intenționați să folosiți modelele pentru text, audio, video, generare de imagini și așa mai departe, s-ar putea să optați pentru un tip diferit de model.

- **Recunoaștere audio și vocală**. Modelele de tip Whisper sunt încă utile ca modele generale pentru recunoașterea vocală, dar opțiunile pentru producție includ acum și modele mai noi de speech-to-text precum `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` și variante de diarizare. Evaluați acoperirea limbilor, diarizarea, suportul în timp real, latența și costul pentru scenariul dumneavoastră. Aflați mai multe în [documentația OpenAI speech-to-text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generare de imagini**. DALL-E și Midjourney sunt opțiuni bine cunoscute pentru generarea de imagini, dar actualele API-uri OpenAI pentru imagini se concentrează pe modelele GPT Image precum `gpt-image-2`, în timp ce Stable Diffusion, Imagen, Flux și alte familii de modele sunt de asemenea alegeri comune. Comparați respectarea promptului, suportul pentru editare, controlul stilului, cerințele de siguranță și licențiere. Aflați mai multe în [ghidul de generare de imagini OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) și în Capitolul 9 al acestui curriculum.

- **Generare de text**. Modelele de text acoperă acum modele de frontieră, modele de raționament, modele mai mici cu latență joasă și modele cu greutate deschisă. Exemple actuale includ modelele OpenAI GPT-5.x, modelele Anthropic Claude 4.x, modelele Google Gemini 3.x, modelele Meta Llama 4 și modelele Mistral. Nu alegeți doar după data lansării sau preț; comparați calitatea sarcinii, latența, fereastra de context, utilizarea instrumentelor, comportamentul de siguranță, disponibilitatea regională și costul total. Catalogul de modele [Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) este un loc bun pentru a compara modelele disponibile pe Azure.

- **Multi-modalitate**. Multe modele actuale pot procesa mai mult decât text. Unele acceptă intrări de tip imagine, audio sau video; unele pot apela instrumente; și modele specializate pot genera imagini, audio sau video. De exemplu, modelele curente OpenAI suportă intrări text și imagine, modelele Gemini pot suporta text, cod, imagine, audio și video în funcție de variantă, iar Llama 4 Scout și Maverick sunt modele native multimodale cu greutate deschisă. Verificați întotdeauna fiecare carte de model pentru modalitățile de intrare și ieșire suportate înainte de a construi un flux de lucru în jurul lor.

Selectarea unui model înseamnă că obțineți unele capabilități de bază, care s-ar putea să nu fie însă suficiente. De multe ori aveți date specifice companiei pe care trebuie într-un fel să le comunicați LLM-ului. Există câteva opțiuni diferite pentru abordarea asta, despre care vom vorbi în secțiunile următoare.

### Modele fundamentale versus LLM-uri

Termenul Model Fundamental a fost [introdus de cercetătorii Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) și definit ca un model AI care respectă anumite criterii, precum:

- **Sunt antrenate folosind învățare nesupravegheată sau învățare auto-supervizată**, ceea ce înseamnă că sunt antrenate pe date multimodale neetichetate și nu necesită adnotare sau etichetare umană pentru procesul de instruire.
- **Sunt modele foarte mari**, bazate pe rețele neuronale foarte adânci antrenate pe miliarde de parametri.
- **Sunt în mod normal destinate să servească drept „fundament” pentru alte modele**, ceea ce înseamnă că pot fi folosite ca punct de plecare pentru construirea altor modele prin ajustare fină.

![Modele fundamentale versus LLM-uri](../../../translated_images/ro/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [Essential Guide to Foundation Models and Large Language Models | de Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Pentru a clarifica și mai mult această distincție, să luăm ChatGPT ca exemplu istoric. Versiunile timpurii ale ChatGPT au folosit GPT-3.5 ca model fundamental. OpenAI a folosit apoi date specifice pentru chat și tehnici de aliniere pentru a crea o versiune ajustată care performa mai bine în scenarii conversaționale, cum ar fi chatbot-urile. Serviciile moderne AI adesea folosesc mai multe variante de modele, așa că numele serviciului și cel al modelului subiacente nu sunt întotdeauna aceleași.

![Model fundamental](../../../translated_images/ro/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modele cu greutate deschisă / open-source versus modele proprietare

Un alt mod de a categorisi LLM-urile este dacă sunt cu greutate deschisă, open-source sau proprietare.

Modelele open-source și cele cu greutate deschisă oferă acces la artefactele modelului pentru inspecție, descărcare sau personalizare, dar licențele lor diferă. Unele sunt complet open-source, în timp ce altele sunt modele cu greutate deschisă cu restricții de utilizare. Acestea pot fi utile atunci când o afacere are nevoie de mai mult control asupra implementării, localității datelor, costurilor sau personalizării. Totuși, echipele trebuie să revizuiască termenii licenței, costurile de servire, întreținerea, actualizările de securitate și calitatea evaluărilor înainte de a le folosi în producție. Exemple includ [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), unele [modele Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) și multe modele găzduite pe [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Modelele proprietare sunt deținute și găzduite de un furnizor. Aceste modele sunt adesea optimizate pentru utilizare gestionată în producție și pot oferi suport puternic, sisteme de siguranță, integrare de instrumente și scalare. Totuși, clienții de obicei nu pot inspecta sau modifica greutățile modelului și trebuie să revizuiască termenii furnizorului privind confidențialitatea, reținerea, conformitatea și utilizarea acceptabilă. Exemple includ [modelele OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) și [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Generare de embedding-uri versus generare de imagini versus generare de text și cod

LLM-urile pot fi de asemenea clasificate după tipul de ieșire pe care îl generează.

Embedding-urile sunt un set de modele care pot converti textul într-o formă numerică, numită embedding, care este o reprezentare numerică a textului de intrare. Embedding-urile facilitează înțelegerea relațiilor dintre cuvinte sau propoziții de către mașini și pot fi utilizate ca intrări de către alte modele, cum ar fi modelele de clasificare sau modelele de clusterizare care performează mai bine pe date numerice. Modelele de embedding sunt adesea folosite pentru transfer learning, unde un model este construit pentru o sarcină surrogat pentru care există o abundență de date, iar apoi greutățile modelului (embedding-urile) sunt reutilizate pentru alte sarcini ulterioare. Un exemplu din această categorie este [embedding-urile OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/ro/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modelele de generare de imagini sunt modele care generează imagini. Aceste modele sunt adesea folosite pentru editarea imaginilor, sinteza imaginilor și traducerea imaginilor. Modelele de generare de imagini sunt adesea antrenate pe seturi mari de imagini, cum ar fi [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), și pot fi folosite pentru a genera imagini noi sau pentru a edita imagini existente cu tehnici de inpainting, super-rezoluție și colorizare. Exemple includ [modelele GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modelele Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) și modelele Imagen.

![Generare de imagini](../../../translated_images/ro/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modelele de generare de text și cod sunt modele care generează text sau cod. Aceste modele sunt adesea folosite pentru sumarizarea textelor, traducere și răspunsuri la întrebări. Modelele de generare text sunt de obicei antrenate pe seturi mari de texte, cum ar fi [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), și pot fi folosite pentru a genera text nou sau pentru a răspunde la întrebări. Modelele de generare de cod, precum [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sunt adesea antrenate pe seturi mari de cod, cum ar fi GitHub, și pot fi folosite pentru a genera cod nou sau pentru a repara erori în codul existent.

![Generare de text și cod](../../../translated_images/ro/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder versus doar Decoder

Pentru a discuta diferitele tipuri de arhitecturi ale LLM-urilor, să folosim o analogie.

Imaginează-ți că managerul tău ți-a dat sarcina de a scrie un quiz pentru studenți. Ai doi colegi; unul se ocupă de crearea conținutului, iar celălalt de revizuirea lui.

Creatorul de conținut este ca un model doar decoder: poate vedea subiectul, vede ce ai scris deja și apoi continuă să genereze conținut pe baza acelui context. Sunt foarte buni la a scrie conținut captivant și informativ, dar nu sunt întotdeauna cea mai bună alegere când sarcina este doar clasificare, recuperare sau codificare a informațiilor. Exemple de familii de modele doar decoder includ modelele GPT și Llama.

Revizorul este ca un model doar encoder, se uită la cursul scris și răspunsuri, observând relația dintre ele și înțelegând contextul, dar nu este bun la generarea de conținut. Un exemplu de model doar encoder ar fi BERT.

Imaginează-ți că am putea avea pe cineva care să creeze și să revizuiască quiz-ul; acesta este un model Encoder-Decoder. Exemple ar fi BART și T5.

### Serviciu versus Model

Acum, să vorbim despre diferența dintre un serviciu și un model. Un serviciu este un produs oferit de un Furnizor de Servicii Cloud, și este adesea o combinație de modele, date și alte componente. Un model este componenta de bază a unui serviciu și este adesea un model fundamental, cum ar fi un LLM.

Serviciile sunt adesea optimizate pentru utilizare în producție și sunt adesea mai ușor de utilizat decât modelele, printr-o interfață grafică. Totuși, serviciile nu sunt întotdeauna disponibile gratuit și pot necesita abonament sau plată pentru utilizare, în schimbul folosirii echipamentelor și resurselor proprietarului serviciului, optimizând cheltuielile și scalarea ușoară. Un exemplu de serviciu este [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), care oferă un plan de tarifare pay-as-you-go, adică utilizatorii sunt taxați proporțional cu cât folosesc serviciul. Azure OpenAI Service oferă, de asemenea, securitate de nivel enterprise și un cadru responsabil de AI peste capabilitățile modelelor.

Modelele sunt artefacte ale rețelei neuronale: parametri, greutăți, arhitectură, tokenizer și configurația suport. Rularea unui model local sau într-un mediu privat necesită hardware adecvat, infrastructură de servire, monitorizare și fie o licență open-source/open-weight compatibilă, fie o licență comercială. Modelele cu greutate deschisă precum Llama 4 sau modelele Mistral pot fi găzduite autonom, dar necesită totuși putere de calcul și expertiză operațională.

## Cum să testați și să iterați cu diferite modele pentru a înțelege performanța în Azure

Odată ce echipa noastră a explorat peisajul curent al LLM-urilor și a identificat câțiva candidați buni pentru scenariile lor, pasul următor este să îi testeze pe datele proprii și pe volumul lor de lucru. Acesta este un proces iterativ, realizat prin experimente și măsurători.
Majoritatea modelelor menționate în paragrafele anterioare (modele OpenAI, modele cu greutate deschisă ca Llama 4 și Mistral, și modele Hugging Face) sunt disponibile în [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), anterior Azure AI Studio/Azure AI Foundry, este o platformă unificată Azure pentru construirea aplicațiilor și agenților AI. Ajută dezvoltatorii să gestioneze ciclul de viață de la experimentare și evaluare până la implementare, monitorizare și guvernanță. Catalogul de modele din Microsoft Foundry permite utilizatorului să:

- Găsească modelul fundamental de interes în catalog, inclusiv modelele vândute de Azure și modele de la parteneri și furnizori comunitari. Utilizatorii pot filtra după sarcină, furnizor, licență, opțiune de implementare sau nume.

![Catalog de modele](../../../translated_images/ro/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Revizuiască cartea modelului, inclusiv o descriere detaliată a utilizării intenționate și datele de antrenament, exemple de cod și rezultate de evaluare din biblioteca internă de evaluări.

![Cartea modelului](../../../translated_images/ro/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Compare benchmark-uri între modele și seturi de date disponibile în industrie pentru a evalua care se potrivește scenariului de afaceri, prin panoul [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Benchmark-uri de modele](../../../translated_images/ro/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Ajusteze fin modelele suportate pe date proprii de antrenament pentru a îmbunătăți performanța într-un anumit volum de lucru, folosind capabilitățile de experimentare și urmărire ale Microsoft Foundry.

![Ajustare fină a modelului](../../../translated_images/ro/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Implementați modelul pre-antrenat original sau versiunea ajustată fin către un punct final de inferență în timp real la distanță, folosind opțiuni gestionate de calcul sau serverless, pentru a permite aplicațiilor să îl utilizeze.

![Implementare model](../../../translated_images/ro/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nu toate modelele din catalog sunt în prezent disponibile pentru ajustare fină și/sau implementare pay-as-you-go. Verificați fișa modelului pentru detalii privind capabilitățile și limitările modelului.

## Îmbunătățirea rezultatelor LLM

Echipa noastră de startup a explorat diferite tipuri de LLM-uri și o platformă cloud (Microsoft Foundry) care ne permite să comparăm diferite modele, să le evaluăm pe date de test, să îmbunătățim performanța și să le implementăm pe endpointuri de inferență.

Dar când ar trebui să ia în considerare ajustarea fină a unui model în loc să utilizeze unul pre-antrenat? Există și alte abordări pentru a îmbunătăți performanța modelului pe sarcini specifice?

Există mai multe abordări pe care o afacere le poate folosi pentru a obține rezultatele dorite de la un LLM. Puteți selecta diferite tipuri de modele cu diferite grade de antrenament când implementați un LLM în producție, cu niveluri diferite de complexitate, cost și calitate. Iată câteva abordări diferite:

- **Ingineria prompturilor cu context**. Ideea este să oferiți suficient context când formulați promptul pentru a vă asigura că primiți răspunsurile dorite.

- **Retrieval Augmented Generation, RAG**. Datele dvs. pot exista într-o bază de date sau un endpoint web, de exemplu, iar pentru a vă asigura că aceste date, sau un subset al acestora, sunt incluse în momentul promptului, puteți prelua datele relevante și le puteți face parte din promptul utilizatorului.

- **Model ajustat fin**. Aici, modelul a fost antrenat suplimentar pe datele dvs., ceea ce a făcut ca modelul să fie mai exact și mai receptiv la nevoile dvs., dar poate fi costisitor.

![LLMs deployment](../../../translated_images/ro/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sursa imaginii: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Ingineria prompturilor cu context

LLM-urile pre-antrenate funcționează foarte bine pentru sarcini generalizate de limbaj natural, chiar și apelându-le cu un prompt scurt, cum ar fi o propoziție de completat sau o întrebare – așa-numita învățare „zero-shot”.

Cu toate acestea, cu cât utilizatorul poate încadră mai bine interogarea, cu o cerere detaliată și exemple – Contextul – cu atât răspunsul va fi mai precis și mai apropiat de așteptările utilizatorului. În acest caz, vorbim despre „one-shot” learning dacă promptul include un singur exemplu și „few-shot learning” dacă include mai multe exemple.
Ingineria prompturilor cu context este abordarea cea mai rentabilă pentru a începe.

### Retrieval Augmented Generation (RAG)

LLM-urile au limitarea că pot folosi doar datele care au fost folosite în timpul antrenamentului lor pentru a genera un răspuns. Aceasta înseamnă că nu știu nimic despre faptele care s-au întâmplat după procesul lor de antrenament și nu pot accesa informații non-publice (cum ar fi datele companiei).
Aceasta se poate depăși prin RAG, o tehnică care suplimentează promptul cu date externe sub forma unor fragmente de documente, ținând cont de limitele lungimii promptului. Aceasta este susținută de unelte de baze de date Vector (cum ar fi [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) care recuperează fragmentele utile din diverse surse de date predefinite și le adaugă în Contextul promptului.

Această tehnică este foarte utilă atunci când o afacere nu dispune de suficiente date, timp sau resurse pentru a ajusta fin un LLM, dar dorește totuși să îmbunătățească performanța pe o sarcină specifică și să reducă riscurile unor răspunsuri halucinante, depășite sau nesusținute.

### Model ajustat fin

Ajustarea fină este un proces care valorifică învățarea prin transfer pentru a „adapta” modelul la o sarcină specifică sau pentru a rezolva o problemă anume. Spre deosebire de few-shot learning și RAG, rezultă într-un model nou generat, cu ponderi și bias-uri actualizate. Necesită un set de exemple de antrenament constând într-un singur input (promptul) și output-ul asociat (completarea).
Aceasta ar fi abordarea preferată dacă:

- **Se folosesc modele mai mici specifice pentru sarcini**. O afacere dorește să ajusteze fin un model mai mic pentru o sarcină restrânsă, în loc să apeleze repetat un model de frontieră mai mare, ceea ce duce la o soluție mai eficientă din punct de vedere al costurilor și mai rapidă.

- **Se ia în considerare latența**. Latența este importantă pentru o anumită utilizare, astfel încât nu este posibil să se folosească prompturi foarte lungi sau numărul de exemple din care modelul trebuie să învețe nu se potrivește cu limita de lungime a promptului.

- **Adaptarea unui comportament stabil**. O afacere are multe exemple de înaltă calitate și dorește ca modelul să urmeze în mod constant un anumit tipar de sarcină, format de ieșire, ton sau stil specific domeniului. Dacă problema principală sunt fapte proaspete sau cunoștințe private care se schimbă des, folosiți RAG în loc să vă bazați doar pe ajustarea fină.

### Model antrenat

Antrenarea unui LLM de la zero este fără îndoială cea mai dificilă și complexă abordare, necesitând cantități uriașe de date, resurse calificate și putere computațională adecvată. Această opțiune ar trebui luată în considerare doar într-un scenariu în care o afacere are un caz de utilizare specific domeniului și o cantitate mare de date centrate pe domeniu.

## Verificare a cunoștințelor

Care ar putea fi o abordare bună pentru a îmbunătăți rezultatele completărilor LLM?

1. Ingineria prompturilor cu context
1. RAG
1. Model ajustat fin

R: Toate trei pot ajuta. Începeți cu ingineria prompturilor și contextul pentru îmbunătățiri rapide și folosiți RAG când modelul are nevoie de fapte actuale sau date private de afaceri. Alegeți ajustarea fină când aveți suficiente exemple de înaltă calitate și aveți nevoie ca modelul să urmeze în mod constant o sarcină, format, ton sau tipar specific domeniului.

## 🚀 Provocare

Citiți mai multe despre cum puteți [folosi RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) pentru afacerea dvs.

## Treabă grozavă, continuați să învățați

După ce ați terminat această lecție, explorați colecția noastră de [Învățare Generativă AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă continua creșterea în cunoștințele de Generative AI!

Mutați-vă la Lecția 3 unde vom vedea cum să [construiți responsabil cu Generative AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->