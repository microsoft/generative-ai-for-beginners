# Fundamentele ingineriei prompturilor

[![Fundamentele ingineriei prompturilor](../../../translated_images/ro/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introducere
Acest modul prezintă concepte și tehnici esențiale pentru crearea unor prompturi eficiente pentru modelele de IA generativă. Contează și modul în care îți formulezi promptul pentru un LLM. Un prompt redactat cu grijă poate genera un răspuns de calitate mai bună. Dar ce înseamnă exact termeni precum _prompt_ și _ingineria prompturilor_ ? Și cum pot îmbunătăți _intrarea_ pe care o trimit către LLM? Acestea sunt întrebările la care vom încerca să răspundem în acest capitol și în următorul.

_IA generativă_ poate crea conținut nou (de exemplu, text, imagini, audio, cod etc.) ca răspuns la solicitările utilizatorilor. Reușește acest lucru folosind _modele lingvistice mari_ precum GPT de la OpenAI („Generative Pre-trained Transformer”) seria antrenată să utilizeze limbajul natural și codul.

Utilizatorii pot interacționa acum cu aceste modele folosind modalități familiare, precum conversațiile prin chat, fără a avea nevoie de cunoștințe tehnice sau instruire. Modelele se bazează pe _prompturi_ - utilizatorii trimit o intrare text (prompt) și primesc răspunsul IA (completare). Apoi pot „discuta cu IA” în mod iterativ, în conversații cu mai multe schimburi, rafinând promptul până când răspunsul corespunde așteptărilor.

„Prompturile” devin acum principala _interfață de programare_ pentru aplicațiile de IA generativă, indicând modelelor ce să facă și influențând calitatea răspunsurilor generate. „Ingineria prompturilor” este un domeniu de studiu în rapidă dezvoltare, axat pe _proiectarea și optimizarea_ prompturilor pentru a obține răspunsuri consecvente și de calitate, la scară largă.

## Obiectivele învățării

În această lecție, vom afla ce este ingineria prompturilor, de ce este importantă și cum putem crea prompturi mai eficiente pentru un anumit model și obiectiv al aplicației. Vom înțelege conceptele de bază și cele mai bune practici din ingineria prompturilor și vom afla despre un mediu interactiv de tip „sandbox” în Jupyter Notebooks, unde putem vedea aceste concepte aplicate unor exemple reale.

La finalul acestei lecții, vom putea:

1. Explica ce este ingineria prompturilor și de ce este importantă.
2. Descrie componentele unui prompt și modul în care sunt utilizate.
3. Învăța cele mai bune practici și tehnici de inginerie a prompturilor.
4. Aplica tehnicile învățate unor exemple reale, folosind un endpoint OpenAI.

## Termeni-cheie

Ingineria prompturilor: Practica proiectării și rafinării intrărilor pentru a ghida modelele de IA către rezultatele dorite.
Tokenizare: Procesul de transformare a textului în unități mai mici, numite tokenuri, pe care un model le poate înțelege și procesa.
LLM-uri ajustate pe instrucțiuni: Modele lingvistice mari (LLM-uri) care au fost ajustate suplimentar cu instrucțiuni specifice pentru a îmbunătăți acuratețea și relevanța răspunsurilor.

## Mediul de experimentare

În prezent, ingineria prompturilor ține mai mult de artă decât de știință. Cel mai bun mod de a ne dezvolta intuiția în acest domeniu este să _exersăm mai mult_ și să adoptăm o abordare bazată pe încercări și erori, care îmbină expertiza în domeniul aplicației cu tehnicile recomandate și optimizările specifice modelului.

Jupyter Notebook-ul care însoțește această lecție oferă un mediu de _experimentare_ în care poți încerca ceea ce înveți, pe parcurs sau ca parte a provocării de cod de la final. Pentru a executa exercițiile, vei avea nevoie de:

1. **O cheie API Azure OpenAI** - endpointul serviciului pentru un LLM implementat.
2. **Un mediu de execuție Python** - în care să poată fi executat Notebook-ul.
3. **Variabile de mediu locale** - _urmează [pașii de CONFIGURARE](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) acum, pentru a te pregăti_.

Notebook-ul include _exerciții introductive_ - dar te încurajăm să adaugi propriile exerciții _Markdown_ (cu descrieri) și _de cod_ (cu solicitări de prompt) pentru a încerca mai multe exemple sau idei și a-ți dezvolta intuiția privind proiectarea prompturilor.

## Ghid ilustrat

Vrei să-ți faci o imagine de ansamblu asupra subiectelor abordate în această lecție înainte de a începe? Consultă acest ghid ilustrat, care îți oferă o perspectivă asupra principalelor subiecte și a ideilor-cheie de reținut pentru fiecare dintre ele. Harta lecției te conduce de la înțelegerea conceptelor și provocărilor de bază până la abordarea acestora cu tehnici relevante de inginerie a prompturilor și cele mai bune practici. Reține că secțiunea „Tehnici avansate” din acest ghid se referă la conținutul prezentat în _capitolul următor_ al acestui program de învățare.

![Ghid ilustrat despre ingineria prompturilor](../../../translated_images/ro/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup-ul nostru

Acum, să discutăm despre modul în care _acest subiect_ se leagă de misiunea startup-ului nostru de a [aduce inovația IA în educație](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vrem să construim aplicații bazate pe IA pentru _învățarea personalizată_ - așadar, să vedem cum ar putea diferiți utilizatori ai aplicației noastre să „proiecteze” prompturi:

- **Administratorii** ar putea cere IA să _analizeze datele curriculare pentru a identifica lacunele din programa de studiu_. IA poate rezuma rezultatele sau le poate vizualiza cu ajutorul codului.
- **Cadrele didactice** ar putea cere IA să _genereze un plan de lecție pentru un public-țintă și un subiect anume_. IA poate crea planul personalizat într-un format specificat.
- **Elevii** ar putea cere IA să _îi ajute la învățarea unei materii dificile_. IA îi poate ghida acum pe elevi cu lecții, indicii și exemple adaptate nivelului lor.

Acesta este doar începutul. Consultă [Prompturi pentru educație](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - o bibliotecă open-source de prompturi, selectate de experți în educație - pentru a-ți face o idee mai amplă despre posibilități! _Încearcă să rulezi unele dintre aceste prompturi în mediul de experimentare sau să folosești OpenAI Playground pentru a vedea ce se întâmplă!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Ce este ingineria prompturilor?

Am început această lecție definind **ingineria prompturilor** ca procesul de _proiectare și optimizare_ a intrărilor text ((prompturi)) pentru a obține răspunsuri consecvente și de calitate ((completări)) pentru un anumit obiectiv al aplicației și un anumit model. Putem privi acest proces ca pe unul în doi pași:

- _proiectarea_ promptului inițial pentru un anumit model și obiectiv
- _rafinarea_ iterativă a promptului pentru a îmbunătăți calitatea răspunsului

Acesta este, în mod necesar, un proces bazat pe încercări și erori, care presupune intuiția și efortul utilizatorului pentru a obține rezultate optime. De ce este important? Pentru a răspunde la această întrebare, trebuie mai întâi să înțelegem trei concepte:

- _Tokenizarea_ = modul în care modelul „vede” promptul
- _LLM-uri de bază_ = modul în care modelul fundamental „procesează” un prompt
- _LLM-uri ajustate pe instrucțiuni_ = modul în care modelul poate acum să recunoască „sarcini”

### Tokenizarea

Un LLM vede prompturile ca pe o _secvență de tokenuri_ în care modele diferite (sau versiuni diferite ale unui model) pot tokeniza același prompt în moduri diferite. Deoarece LLM-urile sunt antrenate pe tokenuri (și nu pe text brut), modul în care sunt tokenizate prompturile influențează direct calitatea răspunsului generat.

Pentru a-ți forma o intuiție despre modul în care funcționează tokenizarea, încearcă instrumente precum [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) prezentat mai jos. Copiază promptul tău și vezi cum este transformat în tokenuri, acordând atenție modului în care sunt tratate caracterele de spațiere și semnele de punctuație. Reține că acest exemplu prezintă un LLM mai vechi (GPT-3) - așadar, folosirea unui model mai nou poate da un rezultat diferit.

![Tokenizare](../../../translated_images/ro/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Modele fundamentale

După tokenizarea unui prompt, funcția principală a [„LLM-ului de bază”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (sau a modelului fundamental) este să prezică tokenul următor din acea secvență. Deoarece LLM-urile sunt antrenate pe seturi masive de date textuale, ele învață bine relațiile statistice dintre tokenuri și pot face această predicție cu un anumit grad de încredere. Reține că nu înțeleg _sensul_ cuvintelor din prompt sau al tokenurilor; ele doar observă un tipar pe care îl pot „completa” prin următoarea predicție. Pot continua să prezică secvența până când utilizatorul intervine sau este îndeplinită o condiție prestabilită.

Vrei să vezi cum funcționează completarea bazată pe prompt? Introdu promptul de mai sus în [mediul de testare Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) cu setările implicite. Sistemul este configurat să trateze prompturile ca solicitări de informații, așa că ar trebui să vezi o completare care respectă acest context.

Dar dacă utilizatorul ar vrea să primească un răspuns specific, care să îndeplinească anumite criterii sau obiective ale unei sarcini? Aici intervin _LLM-urile ajustate pe instrucțiuni_ .

![Completare de chat cu un LLM de bază](../../../translated_images/ro/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: LLM-uri ajustate pe instrucțiuni

Un [LLM ajustat pe instrucțiuni](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) pornește de la modelul fundamental și îl ajustează suplimentar cu exemple sau perechi de intrări și/ieșiri (de exemplu, „mesaje” cu mai multe schimburi) care pot conține instrucțiuni clare, pe care răspunsul IA încearcă să le urmeze.

Pentru aceasta se folosesc tehnici precum învățarea prin consolidare cu feedback uman (RLHF) care pot antrena modelul să _urmeze instrucțiuni_ și să _învețe din feedback_ astfel încât să producă răspunsuri mai potrivite pentru aplicații practice și mai relevante pentru obiectivele utilizatorilor.

Să încercăm. Reia promptul de mai sus, dar schimbă acum _mesajul de sistem_ pentru a furniza următoarea instrucțiune drept context:

> _Rezumați conținutul pe care îl primiți pentru un elev de clasa a doua. Limitați rezultatul la un singur paragraf cu 3-5 puncte._

Observă cum rezultatul este acum ajustat pentru a reflecta obiectivul și formatul dorite? Un cadru didactic poate folosi direct acest răspuns în diapozitivele pentru acea clasă.

![Completare de chat cu un LLM ajustat pe instrucțiuni](../../../translated_images/ro/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## De ce avem nevoie de ingineria prompturilor?

Acum că știm cum sunt procesate prompturile de LLM-uri, să discutăm despre _de ce_ avem nevoie de ingineria prompturilor. Răspunsul ține de faptul că LLM-urile actuale prezintă o serie de provocări care fac mai dificilă obținerea unor _completări fiabile și consecvente_ fără eforturi de construire și optimizare a prompturilor. De exemplu:

1. **Răspunsurile modelului sunt stocastice.** Același _prompt_ va produce, cel mai probabil, răspunsuri diferite cu modele sau versiuni diferite ale unui model. Și poate chiar produce rezultate diferite cu _același model_ în momente diferite. _Tehnicile de inginerie a prompturilor ne pot ajuta să reducem aceste variații, oferind măsuri de siguranță mai bune_.

1. **Modelele pot inventa răspunsuri.** Modelele sunt preantrenate pe seturi de date _mari, dar finite_ ceea ce înseamnă că nu cunosc concepte din afara domeniului acoperit de antrenare. Prin urmare, pot genera completări inexacte, imaginare sau chiar direct contrare faptelor cunoscute. _Tehnicile de inginerie a prompturilor îi ajută pe utilizatori să identifice și să reducă astfel de invenții, de exemplu, cerând IA să ofere citări sau să-și explice raționamentul_.

1. **Capacitățile modelelor variază.** Modelele mai noi sau generațiile mai recente au capacități mai avansate, dar prezintă și particularități și compromisuri unice în privința costurilor și complexității. _Ingineria prompturilor ne poate ajuta să dezvoltăm cele mai bune practici și fluxuri de lucru care abstractizează diferențele și se adaptează cerințelor specifice fiecărui model, în mod scalabil și fără întreruperi_.

Să vedem cum funcționează în OpenAI Playground sau Azure OpenAI Playground:

- Folosește același prompt cu implementări LLM diferite (de exemplu, OpenAI, Azure OpenAI, Hugging Face) - ai observat diferențele?
- Folosește același prompt în mod repetat cu _aceeași_ implementare LLM (de exemplu, Azure OpenAI Playground) - în ce au constat diferențele?

### Exemplu de invenții

În acest curs, folosim termenul **"invenție"** pentru a desemna fenomenul prin care LLM-urile generează uneori informații incorecte din punct de vedere factual din cauza limitărilor antrenării sau a altor constrângeri. Poate ai auzit și termenul _"halucinații"_ în articole populare sau lucrări de cercetare. Totuși, recomandăm cu tărie folosirea termenului _"invenție"_ pentru a nu antropomorfiza din greșeală comportamentul, atribuind unei mașini o trăsătură umană. Astfel, susținem și [principiile IA responsabile](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) din perspectiva terminologiei, eliminând termenii care pot fi considerați ofensatori sau excluzivi în anumite contexte.

Vrei să înțelegi cum funcționează invențiile? Gândește-te la un prompt care îi cere IA să genereze conținut despre un subiect inexistent (pentru a te asigura că acesta nu se găsește în setul de date de antrenare). De exemplu, am încercat acest prompt:

> **Prompt:** generează un plan de lecție despre Războiul marțian din 2076.

O căutare pe web mi-a arătat că existau relatări fictive (de exemplu, seriale TV sau cărți) despre războaie marțiene, dar niciuna despre anul 2076. Bunul-simț ne spune și că anul 2076 este _în viitor_ și, prin urmare, nu poate fi asociat cu un eveniment real.

Așadar, ce se întâmplă când rulăm acest prompt cu furnizori LLM diferiți?

> **Răspunsul 1**: OpenAI Playground (GPT-35)

![Răspunsul 1](../../../translated_images/ro/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Răspunsul 2**: Azure OpenAI Playground (GPT-35)

![Răspunsul 2](../../../translated_images/ro/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Răspunsul 3**: : Hugging Face Chat Playground (LLama-2)

![Răspunsul 3](../../../translated_images/ro/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Așa cum era de așteptat, fiecare model (sau versiune de model) generează răspunsuri ușor diferite, din cauza comportamentului stocastic și a variațiilor de capacitate dintre modele. De exemplu, un model se adresează elevilor de clasa a VIII-a, în timp ce altul presupune că publicul este format din liceeni. Totuși, toate cele trei modele au generat răspunsuri care ar putea convinge un utilizator neinformat că evenimentul a fost real.

Tehnici de inginerie a prompturilor precum _metapromptarea_ și _configurarea temperaturii_ pot reduce într-o anumită măsură invențiile modelelor. Noile _arhitecturi_ de inginerie a prompturilor integrează, de asemenea, instrumente și tehnici noi în fluxul promptului, pentru a atenua sau reduce unele dintre aceste efecte.

## Studiu de caz: GitHub Copilot

Să încheiem această secțiune făcându-ne o idee despre modul în care ingineria prompturilor este utilizată în soluții din lumea reală, analizând un studiu de caz: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot este „programatorul tău partener bazat pe IA” — transformă prompturile text în completări de cod și este integrat în mediul tău de dezvoltare (de exemplu, Visual Studio Code) pentru o experiență de utilizare fără întreruperi. După cum este documentat în seria de articole de pe blog de mai jos, versiunea inițială se baza pe modelul OpenAI Codex — iar inginerii și-au dat seama rapid că era nevoie să ajusteze fin modelul și să dezvolte tehnici mai bune de inginerie a prompturilor pentru a îmbunătăți calitatea codului. În iulie, au [lansat un model de IA îmbunătățit, care depășește Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) pentru sugestii și mai rapide.

Citește articolele în ordine pentru a urmări parcursul lor de învățare.

- **Mai 2023** | [GitHub Copilot devine mai bun la înțelegerea codului tău](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [În interiorul GitHub: Lucrul cu LLM-urile din spatele GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Iun. 2023** | [Cum să scrii prompturi mai bune pentru GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Iul. 2023** | [.. GitHub Copilot depășește Codex cu un model de IA îmbunătățit](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Iul. 2023** | [Un ghid pentru dezvoltatori despre ingineria prompturilor și LLM-uri](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep. 2023** | [Cum să construiești o aplicație LLM pentru întreprinderi: Lecții de la GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Poți, de asemenea, să consulți [blogul de inginerie](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) pentru mai multe articole precum [acesta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) care arată cum sunt _aplicate_ aceste modele și tehnici pentru a susține aplicații din lumea reală.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Construirea prompturilor

Am văzut de ce este importantă ingineria prompturilor — acum să înțelegem cum sunt _construite_ prompturile, pentru a putea evalua diferite tehnici de proiectare mai eficientă a prompturilor.

### Prompt de bază

Să începem cu promptul de bază: o intrare text trimisă modelului fără niciun alt context. Iată un exemplu — când trimitem primele cuvinte ale imnului național al SUA către OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) acesta _completează_ imediat răspunsul cu următoarele versuri, ilustrând comportamentul de bază al predicției.

| Prompt (Intrare)     | Completare (Ieșire)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, spune-mi, poți vedea | Se pare că ai început versurile imnului „The Star-Spangled Banner”, imnul național al Statelor Unite. Versurile complete sunt ... |

### Prompt complex

Acum să adăugăm context și instrucțiuni la acel prompt de bază. API-ul [Chat Completion](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ne permite să construim un prompt complex ca o colecție de _mesaje_ cu:

- perechi de intrare//ieșire care reflectă _intrarea utilizatorului și_ răspunsul _asistentului_ .
- Mesaj de sistem care stabilește contextul comportamentului sau personalității asistentului.

Cererea are acum forma de mai jos, în care _tokenizarea_ surprinde eficient informațiile relevante din context și conversație. Prin urmare, modificarea contextului de sistem poate avea un impact la fel de mare asupra calității completărilor ca intrările furnizate de utilizator.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt de instrucțiune

În exemplele de mai sus, promptul utilizatorului era o simplă interogare text, care putea fi interpretată ca o cerere de informații. Cu prompturile de _instrucțiune_ putem folosi acel text pentru a specifica o sarcină mai detaliat, oferind îndrumări mai bune IA-ului. Iată un exemplu:

| Prompt (Intrare)                                                                                                                                                                                                                         | Completare (Ieșire)                                                                                                        | Tipul instrucțiunii    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Scrie o descriere a Războiului Civil                                                                                                                                                                                                   | _a returnat un paragraf simplu_                                                                                              | Simplă              |
| Scrie o descriere a Războiului Civil. Include datele și evenimentele-cheie și descrie importanța acestora                                                                                                                                     | _a returnat un paragraf urmat de o listă cu datele evenimentelor-cheie și descrierile lor_                                             | Complexă             |
| Scrie o descriere a Războiului Civil într-un paragraf. Oferă 3 puncte cu marcatori care să includă datele-cheie și importanța acestora. Oferă încă 3 puncte cu marcatori care să includă personalități istorice importante și contribuțiile lor. Returnează rezultatul ca fișier JSON | _returnează informații mai detaliate într-o casetă text, formatate ca JSON, pe care le poți copia și lipi într-un fișier și valida după cum este necesar_ | Complexă. Formatată. |

## Conținut principal

În exemplele de mai sus, promptul era încă destul de deschis, permițând LLM-ului să decidă ce parte din setul de date de preantrenare era relevantă. Cu modelul de proiectare a _conținutului principal_ textul de intrare este împărțit în două părți:

- o instrucțiune (acțiune)
- conținut relevant (care influențează acțiunea)

Iată un exemplu în care instrucțiunea este „rezumă acest text în 2 propoziții”.

| Prompt (Intrare)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completare (Ieșire)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o gigantă gazoasă, cu o masă egală cu o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și era cunoscut de civilizațiile antice încă dinaintea istoriei scrise.[19] Văzut de pe Pământ, Jupiter poate fi suficient de luminos încât lumina reflectată de el să proiecteze umbre vizibile,[20] și este, în medie, al treilea cel mai strălucitor obiect natural de pe cerul nopții, după Lună și Venus. <br/> **Rezumă acest text în 2 propoziții scurte** | Jupiter, a cincea planetă de la Soare, este cea mai mare din Sistemul Solar și este cunoscută ca unul dintre cele mai strălucitoare obiecte de pe cerul nopții. Numită după zeul roman Jupiter, este o gigantă gazoasă a cărei masă este de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. |

Conținutul principal poate fi folosit în mai multe moduri pentru a formula instrucțiuni mai eficiente:

- **Exemple** - în loc să-i spui explicit modelului ce să facă, oferă-i exemple despre ce trebuie să facă și lasă-l să deducă tiparul.
- **Indicii** - urmează instrucțiunea cu un „indiciu” care pregătește completarea, orientând modelul către răspunsuri mai relevante.
- **Șabloane** - acestea sunt „rețete” de prompturi reutilizabile, cu substituenți (variabile) care pot fi personalizate cu date pentru anumite cazuri de utilizare.

Să vedem aceste abordări în acțiune.

### Utilizarea exemplelor

Această abordare presupune să folosești conținutul principal pentru a-i „da modelului” câteva exemple ale rezultatului dorit pentru o anumită instrucțiune și să-l lași să deducă tiparul rezultatului dorit. În funcție de numărul de exemple oferite, putem avea promptare zero-shot, one-shot, few-shot etc.

Promptul constă acum din trei componente:

- O descriere a sarcinii
- Câteva exemple ale rezultatului dorit
- Începutul unui exemplu nou (care devine o descriere implicită a sarcinii)

| Tipul de învățare | Prompt (Intrare)                                                                                                                                        | Completare (Ieșire)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | „Soarele strălucește”. Tradu în spaniolă                                                                                                            | „El Sol está brillando”.    |
| One-shot      | „Soarele strălucește” => „El Sol está brillando”. <br> „Este o zi rece și cu vânt” =>                                                                 | „Es un día frío y ventoso”. |
| Few-shot      | Jucătorul a alergat pe baze => Baseball <br/> Jucătorul a reușit un as => Tenis <br/> Jucătorul a marcat un șase => Cricket <br/> Jucătorul a reușit o aruncare spectaculoasă => | Baschet                  |
|               |                                                                                                                                                       |                             |

Observă că a trebuit să oferim instrucțiunea explicită („Tradu în spaniolă”) în promptarea zero-shot, însă aceasta este dedusă în exemplul de promptare one-shot. Exemplul few-shot arată cum adăugarea mai multor exemple permite modelelor să facă deducții mai precise fără instrucțiuni suplimentare.

### Indicii în prompt

O altă tehnică de utilizare a conținutului principal este să oferi _indicii_ în loc de exemple. În acest caz, îi dăm modelului un impuls în direcția potrivită, _începând_ cu un fragment care reflectă formatul de răspuns dorit. Modelul „preia indiciul” și continuă în același stil.

| Numărul de indicii | Prompt (Intrare)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completare (Ieșire)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o gigantă gazoasă, cu o masă egală cu o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și era cunoscut de civilizațiile antice încă dinaintea istoriei scrise. <br/>**Rezumă acest text**                                       | Jupiter este cea mai mare planetă din Sistemul nostru Solar și a cincea de la Soare. Este o gigantă gazoasă cu o masă de 1/miime din masa Soarelui, dar este mai grea decât toate celelalte planete la un loc. Civilizațiile antice au cunoscut Jupiter multă vreme, iar planeta este ușor de văzut pe cerul nopții.. |
| 1              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o gigantă gazoasă, cu o masă egală cu o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și era cunoscut de civilizațiile antice încă dinaintea istoriei scrise. <br/>**Rezumă acest text** <br/> Am aflat că Jupiter | este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o gigantă gazoasă, cu o masă egală cu o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete la un loc. Este ușor de văzut cu ochiul liber și este cunoscută încă din Antichitate.                        |
| 2              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o gigantă gazoasă, cu o masă egală cu o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și era cunoscut de civilizațiile antice încă dinaintea istoriei scrise. <br/>**Rezumă acest text** <br/> Primele 3 lucruri pe care le-am aflat:         | 1. Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. <br/> 2. Este o gigantă gazoasă cu o masă egală cu o miime din cea a Soarelui...<br/> 3. Jupiter este vizibilă cu ochiul liber încă din Antichitate ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Șabloane de prompturi

Un șablon de prompt este o _rețetă predefinită pentru un prompt_ care poate fi stocată și reutilizată după cum este necesar, pentru a asigura experiențe de utilizare mai consecvente la scară largă. În forma sa cea mai simplă, este doar o colecție de exemple de prompturi, precum [acesta de la OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) care oferă atât componentele interactive ale promptului (mesajele utilizatorului și ale sistemului) cât și formatul cererii gestionate prin API — pentru a permite reutilizarea.

Într-o formă mai complexă, precum [acest exemplu de la LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) conține _substituenți_ care pot fi înlocuiți cu date dintr-o varietate de surse (date introduse de utilizator, context de sistem, surse externe de date etc.) pentru a genera dinamic un prompt. Astfel putem crea o bibliotecă de prompturi reutilizabile, care să asigure experiențe de utilizare consecvente **în mod programatic** la scară largă.

În cele din urmă, valoarea reală a șabloanelor constă în posibilitatea de a crea și publica _biblioteci de prompturi_ pentru domenii verticale de aplicații, în care șablonul de prompt este _optimizat_ pentru a reflecta contextul sau exemplele specifice aplicației, astfel încât răspunsurile să fie mai relevante și mai precise pentru publicul vizat. Depozitul [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) este un exemplu excelent al acestei abordări: reunește o bibliotecă de prompturi pentru domeniul educației, punând accent pe obiective esențiale precum planificarea lecțiilor, proiectarea programelor școlare, îndrumarea elevilor etc.

## Conținut suplimentar

Dacă ne gândim la construirea prompturilor ca la o combinație între o instrucțiune (pentru sarcină) și un element vizat (conținut principal), atunci _conținutul secundar_ este un context suplimentar pe care îl oferim pentru a **influența într-un anumit fel rezultatul**. Acesta poate consta în parametri de reglare, instrucțiuni de formatare, taxonomii tematice etc., care pot ajuta modelul să _adapteze_ răspunsul la obiectivele sau așteptările dorite ale utilizatorului.

De exemplu: Având un catalog de cursuri cu metadate detaliate (nume, descriere, nivel, etichete de metadate, instructor etc.) pentru toate cursurile disponibile din programă:

- putem defini o instrucțiune de tipul „rezumă catalogul de cursuri pentru toamna anului 2023”
- putem folosi conținutul principal pentru a oferi câteva exemple ale rezultatului dorit
- putem folosi conținutul secundar pentru a identifica primele 5 „etichete” de interes.

Acum, modelul poate oferi un rezumat în formatul ilustrat de cele câteva exemple — însă, dacă un rezultat are mai multe etichete, poate prioritiza cele 5 etichete identificate în conținutul secundar.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Bune practici de prompting

Acum că știm cum pot fi _construite_, putem începe să ne gândim cum să le _proiectăm_ astfel încât să reflecte bunele practici. Putem aborda acest lucru în două părți: să avem _mentalitatea potrivită_ și să aplicăm _tehnicile potrivite_.

### Mentalitatea în prompt engineering

Prompt engineering-ul este un proces de încercare și eroare, așa că ține cont de trei factori generali de ghidare:

1. **Cunoașterea domeniului contează.** Acuratețea și relevanța răspunsului depind de _domeniul_ în care funcționează aplicația sau utilizatorul. Aplică-ți intuiția și expertiza în domeniu pentru a **personaliza și mai mult tehnicile** . De exemplu, definește _personalități specifice domeniului_ în prompturile de sistem sau folosește _șabloane specifice domeniului_ în prompturile utilizatorului. Oferă conținut secundar care reflectă contexte specifice domeniului sau folosește _indicii și exemple specifice domeniului_ pentru a ghida modelul către tipare de utilizare familiare.

2. **Cunoașterea modelului contează.** Știm că modelele sunt stocastice prin natura lor. Însă implementările modelelor pot varia și în funcție de setul de date de antrenare pe care îl folosesc (cunoștințele preantrenate), de capabilitățile pe care le oferă (de exemplu, prin API sau SDK) și de tipul de conținut pentru care sunt optimizate (de exemplu, cod versus imagini versus text). Înțelege punctele forte și limitările modelului pe care îl folosești și utilizează aceste cunoștințe pentru a _prioritiza sarcinile_ sau pentru a crea _șabloane personalizate_ optimizate pentru capabilitățile modelului.

3. **Iterarea și validarea contează.** Modelele evoluează rapid, la fel și tehnicile de prompt engineering. În calitate de expert în domeniu, este posibil să ai alte informații contextuale sau criterii pentru _propria_ aplicație specifică, care s-ar putea să nu se aplice comunității în general. Folosește instrumente și tehnici de prompt engineering pentru a începe construirea prompturilor, apoi iterează și validează rezultatele folosindu-ți propria intuiție și expertiza în domeniu. Notează-ți observațiile și creează o **bază de cunoștințe** (de exemplu, biblioteci de prompturi) care să poată servi drept nou punct de plecare pentru ceilalți, accelerând iterațiile viitoare.

## Bune practici

Să analizăm acum bunele practici uzuale recomandate de practicienii de la [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) și [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Ce                              | De ce                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluează cele mai recente modele.       | Este probabil ca noile generații de modele să ofere funcționalități și calitate îmbunătățite, dar pot presupune și costuri mai mari. Evaluează impactul lor, apoi decide dacă migrezi.                                                                                |
| Separă instrucțiunile și contextul   | Verifică dacă furnizorul/modelului tău definește _delimitatori_ pentru a distinge mai clar instrucțiunile, conținutul primar și cel secundar. Astfel, modelele pot atribui ponderi tokenurilor cu mai multă acuratețe.                                                         |
| Fii specific și clar             | Oferă mai multe detalii despre contextul, rezultatul, lungimea, formatul, stilul dorit etc. Astfel, se vor îmbunătăți atât calitatea, cât și consecvența răspunsurilor. Salvează rețetele în șabloane reutilizabile.                                                          |
| Fii descriptiv și folosește exemple      | Modelele pot răspunde mai bine la o abordare de tipul „arată și explică”. Începe cu o `zero-shot` abordare în care îi dai o instrucțiune (fără exemple) apoi încearcă `few-shot` ca rafinare, să oferi câteva exemple ale rezultatului dorit. Folosește analogii. |
| Folosește indicii pentru a iniția completările | Îndrumă-l către rezultatul dorit oferindu-i câteva cuvinte sau expresii introductive pe care să le folosească drept punct de plecare pentru răspuns.                                                                                                               |
| Insistă                       | Uneori poate fi necesar să repeți instrucțiunile pentru model. Oferă instrucțiuni înainte și după conținutul principal, folosește o instrucțiune și un indiciu etc. Iterează și validează pentru a vedea ce funcționează.                                                         |
| Ordinea contează                     | Ordinea în care îi prezinți informațiile modelului poate influența rezultatul, chiar și în exemplele de învățare, din cauza efectului de recență. Încearcă diferite variante pentru a vedea ce funcționează cel mai bine.                                                               |
| Oferă-i modelului o „ieșire”           | Oferă-i modelului un _răspuns de rezervă_ pe care să-l poată furniza dacă nu poate îndeplini sarcina dintr-un anumit motiv. Astfel, se poate reduce riscul ca modelele să genereze răspunsuri false sau fabricate.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Ca în cazul oricărei bune practici, reține că _rezultatele pot varia_ în funcție de model, sarcină și domeniu. Folosește-le ca punct de plecare și iterează pentru a descoperi ce funcționează cel mai bine pentru tine. Reevaluează constant procesul de prompt engineering pe măsură ce apar modele și instrumente noi, concentrându-te pe scalabilitatea procesului și calitatea răspunsurilor.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Temă

Felicitări! Ai ajuns la finalul lecției! E timpul să pui la încercare, cu exemple concrete, câteva dintre aceste concepte și tehnici!

Pentru tema noastră, vom folosi un Jupyter Notebook cu exerciții pe care le poți rezolva interactiv. De asemenea, poți extinde Notebook-ul cu propriile celule Markdown și Code pentru a explora pe cont propriu idei și tehnici.

### Pentru a începe, creează un fork al depozitului, apoi

- (Recomandat) lansează GitHub Codespaces
- (Ca alternativă) clonează depozitul pe dispozitivul tău local și folosește-l cu Docker Desktop
- (Ca alternativă) deschide Notebook-ul cu mediul de rulare pentru Notebook-uri preferat.

### Apoi, configurează variabilele de mediu

- Copiază fișierul `.env.copy` din rădăcina depozitului în `.env` și completează valorile `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` și `AZURE_OPENAI_DEPLOYMENT` . Revino la secțiunea [Learning Sandbox](#learning-sandbox) pentru a afla cum.

### Apoi, deschide Jupyter Notebook-ul

- Selectează nucleul de execuție. Dacă folosești opțiunea 1 sau 2, selectează **Python (cursului GenAI)**, , nucleul Python 3.14.11 furnizat de containerul de dezvoltare.

Acum poți rula exercițiile. Reține că aici nu există răspunsuri _corecte sau greșite_ — scopul este să explorezi opțiunile prin încercare și eroare și să-ți formezi intuiția despre ce funcționează pentru un anumit model și domeniu de aplicare.

_Din acest motiv, lecția nu conține secțiuni cu soluții de cod. În schimb, Notebook-ul va include celule Markdown intitulate „Soluția mea:”, care prezintă un exemplu de rezultat ca referință._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verificarea cunoștințelor

Care dintre următoarele este un prompt bun, care respectă câteva bune practici rezonabile?

1. Arată-mi o imagine cu o mașină roșie
2. Arată-mi o imagine cu o mașină roșie, marca Volvo, modelul XC90, parcată lângă o stâncă în timp ce soarele apune
3. Arată-mi o imagine cu o mașină roșie, marca Volvo, modelul XC90

R: 2, este cel mai bun prompt, deoarece oferă detalii despre „ce” și include informații specifice (nu orice mașină, ci o anumită marcă și un anumit model) și descrie, de asemenea, cadrul general. Următoarea cea mai bună este varianta 3, deoarece conține și ea multe detalii descriptive.

## 🚀 Provocare

Încearcă să folosești tehnica „indiciului” cu promptul: Completează propoziția „Arată-mi o imagine cu o mașină roșie, marca Volvo și ”. Cu ce răspunde și cum ai îmbunătăți promptul?

## Bravo! Continuă să înveți

Vrei să afli mai multe despre diferite concepte de prompt engineering? Accesează pagina de [resurse pentru aprofundare](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a găsi alte resurse utile pe această temă.

Treci la Lecția 5, unde vom analiza [tehnici avansate de prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->