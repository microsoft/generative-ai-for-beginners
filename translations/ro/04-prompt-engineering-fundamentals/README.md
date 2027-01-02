# Noțiuni fundamentale de inginerie a prompturilor

[![Noțiuni fundamentale de inginerie a prompturilor](../../../translated_images/ro/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introducere
Acest modul prezintă concepte și tehnici esențiale pentru crearea unor prompturi eficiente pentru modelele de IA generativă. Contează și felul în care formulezi promptul pentru un LLM. Un prompt redactat cu grijă poate produce un răspuns de o calitate mai bună. Dar ce înseamnă, mai exact, termeni precum _prompt_ și _ingineria prompturilor_ ? Și cum pot să îmbunătățesc promptul _de intrare_ pe care îl trimit către LLM? Acestea sunt întrebările la care vom încerca să răspundem în acest capitol și în următorul.

_IA generativă_ poate crea conținut nou (de exemplu, text, imagini, audio, cod etc.) ca răspuns la solicitările utilizatorilor. Face acest lucru folosind _modele lingvistice mari_ precum GPT de la OpenAI („Generative Pre-trained Transformer”) care sunt antrenate să folosească limbaj natural și cod.

Utilizatorii pot interacționa acum cu aceste modele folosind paradigme familiare, precum chatul, fără a avea nevoie de cunoștințe tehnice sau de instruire. Modelele funcționează pe bază de _prompturi_ – utilizatorii trimit un text de intrare (prompt) și primesc răspunsul IA (completare). Apoi pot „discuta cu IA” în mod iterativ, în conversații cu mai multe schimburi, rafinând promptul până când răspunsul corespunde așteptărilor.

„Prompturile” devin acum _interfața de programare_ principală pentru aplicațiile de IA generativă, indicând modelelor ce să facă și influențând calitatea răspunsurilor generate. „Ingineria prompturilor” este un domeniu de studiu în plină dezvoltare, care se concentrează asupra _proiectării și optimizării_ prompturilor pentru a produce răspunsuri consecvente și de calitate la scară largă.

## Obiective de învățare

În această lecție, vom afla ce este ingineria prompturilor, de ce este importantă și cum putem crea prompturi mai eficiente pentru un anumit model și un obiectiv al aplicației. Vom înțelege conceptele fundamentale și cele mai bune practici pentru ingineria prompturilor și vom afla despre un mediu interactiv „sandbox” bazat pe Jupyter Notebooks, în care putem vedea aceste concepte aplicate la exemple reale.

La sfârșitul acestei lecții, vom putea:

1. Să explicăm ce este ingineria prompturilor și de ce este importantă.
2. Să descriem componentele unui prompt și modul în care sunt folosite.
3. Să învățăm cele mai bune practici și tehnici pentru ingineria prompturilor.
4. Să aplicăm tehnicile învățate la exemple reale, folosind un endpoint OpenAI.

## Termeni-cheie

Ingineria prompturilor: practica de proiectare și rafinare a intrărilor pentru a ghida modelele de IA către rezultatele dorite.
Tokenizare: procesul de transformare a textului în unități mai mici, numite tokenuri, pe care un model le poate înțelege și procesa.
LLM-uri ajustate cu instrucțiuni: modele lingvistice mari (LLM-uri) care au fost ajustate fin cu instrucțiuni specifice pentru a-și îmbunătăți acuratețea și relevanța răspunsurilor.

## Mediu de explorare

În prezent, ingineria prompturilor ține mai mult de artă decât de știință. Cel mai bun mod de a ne dezvolta intuiția în acest domeniu este să _exersăm mai mult_ și să adoptăm o abordare bazată pe încercări și erori, care îmbină expertiza în domeniul aplicației cu tehnicile recomandate și optimizările specifice modelului.

Jupyter Notebook-ul care însoțește această lecție oferă un mediu de _explorare_ în care poți încerca ceea ce înveți, pe măsură ce parcurgi lecția sau ca parte a provocării de cod de la final. Pentru a executa exercițiile, vei avea nevoie de:

1. **O cheie API Azure OpenAI** – endpointul serviciului pentru un LLM implementat.
2. **Un mediu de execuție Python** – în care poate fi executat Notebook-ul.
3. **Variabile de mediu locale** - _parcurge acum pașii [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pentru a te pregăti_.

Notebook-ul include _exerciții introductive_ – însă te încurajăm să adaugi propriile _descrieri în Markdown_ (descriere) și _Cod_ (prompturi) pentru a încerca mai multe exemple sau idei și pentru a-ți dezvolta intuiția în proiectarea prompturilor.

## Ghid ilustrat

Vrei să înțelegi imaginea de ansamblu a acestei lecții înainte de a începe? Consultă acest ghid ilustrat, care îți oferă o idee despre subiectele principale abordate și concluziile importante la care să te gândești pentru fiecare dintre ele. Planul lecției te conduce de la înțelegerea conceptelor fundamentale și a provocărilor până la abordarea acestora prin tehnici relevante de inginerie a prompturilor și cele mai bune practici. Reține că secțiunea „Tehnici avansate” din acest ghid se referă la conținutul prezentat în _următorul_ capitol al acestui program de studiu.

![Ghid ilustrat despre ingineria prompturilor](../../../translated_images/ro/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup-ul nostru

Acum, să discutăm despre modul în care _acest subiect_ se leagă de misiunea startup-ului nostru de a [aduce inovația IA în educație](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Dorim să creăm aplicații bazate pe IA pentru _învățarea personalizată_ – așadar, să ne gândim la felul în care diferiți utilizatori ai aplicației noastre ar putea „proiecta” prompturi:

- **Administratorii** ar putea cere IA să _analizeze datele programei școlare pentru a identifica lacunele de acoperire_. IA poate rezuma rezultatele sau le poate vizualiza folosind cod.
- **Cadrele didactice** ar putea cere IA să _genereze un plan de lecție pentru un public-țintă și un subiect_. IA poate crea planul personalizat într-un format specificat.
- **Elevii** ar putea cere IA să _îi îndrume într-o materie dificilă_. IA îi poate îndruma acum pe elevi prin lecții, indicii și exemple adaptate nivelului lor.

Acesta este doar începutul. Consultă [Prompturi pentru educație](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – o bibliotecă open-source de prompturi, selectate de experți în educație – pentru a-ți face o idee mai amplă despre posibilități! _Încearcă să rulezi unele dintre aceste prompturi în mediul de explorare sau să folosești OpenAI Playground pentru a vedea ce se întâmplă!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Ce este ingineria prompturilor?

Am început această lecție definind **ingineria prompturilor** drept procesul de _proiectare și optimizare_ a intrărilor text (prompturi) pentru a produce răspunsuri consecvente și de calitate (completări) pentru un anumit obiectiv al aplicației și un anumit model. Putem considera că acest proces are două etape:

- _proiectarea_ promptului inițial pentru un anumit model și obiectiv
- _rafinarea_ promptului în mod iterativ pentru a îmbunătăți calitatea răspunsului

Acesta este, în mod necesar, un proces de încercări și erori, care necesită intuiție și efort din partea utilizatorului pentru a obține rezultate optime. Așadar, de ce este important? Pentru a răspunde, trebuie mai întâi să înțelegem trei concepte:

- _Tokenizarea_ = modul în care modelul „vede” promptul
- _LLM-uri de bază_ = modul în care modelul fundamental „procesează” un prompt
- _LLM-uri ajustate cu instrucțiuni_ = modul în care modelul poate acum să recunoască „sarcini”

### Tokenizarea

Un LLM vede prompturile ca pe o _secvență de tokenuri_ în care diferite modele (sau versiuni ale unui model) pot tokeniza același prompt în moduri diferite. Deoarece LLM-urile sunt antrenate pe tokenuri (și nu pe text brut), modul în care sunt tokenizate prompturile influențează direct calitatea răspunsului generat.

Pentru a-ți forma o intuiție despre cum funcționează tokenizarea, încearcă instrumente precum [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) prezentat mai jos. Introdu promptul și vezi cum este transformat în tokenuri, acordând atenție modului în care sunt tratate caracterele de spațiere și semnele de punctuație. Reține că acest exemplu prezintă un LLM mai vechi (GPT-3) – prin urmare, încercarea cu un model mai nou poate produce un rezultat diferit.

![Tokenizare](../../../translated_images/ro/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Modele fundamentale

După tokenizarea unui prompt, un [LLM de bază](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) prezice ce token ar putea urma. În timpul **preantrenării**, învață tipare din colecții mari de texte. Apoi folosește aceste tipare pentru a continua promptul, câte un token pe rând, până când este îndeplinită o condiție de oprire. Această antrenare oferă o bază pentru alte sarcini, dar nu îl învață de la sine pe model să urmeze instrucțiunile în mod fiabil.

Vrei să vezi cum funcționează completarea pe bază de prompt? Introdu promptul de mai sus în [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) folosind setările implicite. Sistemul este configurat să trateze prompturile ca solicitări de informații, așa că ar trebui să vezi o completare care se potrivește acestui context.

Dar dacă utilizatorul ar vrea să vadă ceva specific, care să îndeplinească anumite criterii sau obiective ale sarcinii? Aici intervin LLM-urile _ajustate cu instrucțiuni_ .

![Completarea de chat cu un LLM de bază](../../../translated_images/ro/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: LLM-uri ajustate cu instrucțiuni

Un [LLM ajustat cu instrucțiuni](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) pornește de la un model de bază și este antrenat suplimentar pe exemple de instrucțiuni și răspunsuri utile. Această etapă, numită **ajustare fină supravegheată**, ajută modelul să învețe să răspundă unei solicitări, nu doar să continue textul.

Antrenarea suplimentară poate folosi **învățarea prin întărire din feedback uman (RLHF)**, care folosește comparațiile făcute de oameni între răspunsuri pentru a ghida modelul către răspunsuri mai utile. Aceste etape de antrenare îmbunătățesc urmarea instrucțiunilor, dar nu garantează că fiecare răspuns va fi corect.

Să încercăm: revenim la promptul de mai sus, dar acum modificăm _mesajul de sistem_ pentru a include următoarea instrucțiune drept context:

> _Rezumă conținutul pe care ți-l ofer pentru un elev de clasa a II-a. Limitează rezultatul la un paragraf cu 3-5 puncte._

Observă cum rezultatul este acum adaptat obiectivului și formatului dorit. Un cadru didactic poate folosi direct acest răspuns în diapozitivele pentru clasa respectivă.

![Completarea de chat cu un LLM ajustat cu instrucțiuni](../../../translated_images/ro/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## De ce avem nevoie de ingineria prompturilor?

Acum că știm cum sunt procesate prompturile de către LLM-uri, să discutăm despre _de ce_ avem nevoie de ingineria prompturilor. Răspunsul ține de faptul că LLM-urile actuale prezintă o serie de provocări care fac ca obținerea unor _completări fiabile și consecvente_ să fie mai dificilă fără eforturi de construire și optimizare a prompturilor. De exemplu:

1. **Răspunsurile modelelor sunt stocastice.** Același _prompt_ va produce, cel mai probabil, răspunsuri diferite cu modele sau versiuni de modele diferite. Și poate produce chiar rezultate diferite cu _același model_ în momente diferite. _Tehnicile de inginerie a prompturilor ne pot ajuta să reducem aceste variații, oferind constrângeri mai bune_.

1. **Modelele pot inventa răspunsuri.** Modelele sunt preantrenate pe seturi de date _mari, dar finite_ , ceea ce înseamnă că nu cunosc conceptele din afara domeniului acoperit de datele de antrenare. Prin urmare, pot genera completări inexacte, imaginare sau direct contradictorii cu faptele cunoscute. _Tehnicile de inginerie a prompturilor îi ajută pe utilizatori să identifice și să atenueze astfel de invenții, de exemplu, cerând IA să ofere citări sau raționamente_.

1. **Capacitățile modelelor variază.** Modelele mai noi sau generațiile noi de modele vor avea capacități mai bogate, dar vor aduce și particularități și compromisuri unice în ceea ce privește costul și complexitatea. _Ingineria prompturilor ne poate ajuta să dezvoltăm bune practici și fluxuri de lucru care ascund diferențele și se adaptează cerințelor specifice modelelor într-un mod scalabil și fluent_.

Să vedem cum funcționează în OpenAI Playground sau Azure OpenAI Playground:

- Folosește același prompt cu implementări LLM diferite (de exemplu, OpenAI, Azure OpenAI, Hugging Face) – ai observat variațiile?
- Folosește același prompt în mod repetat cu aceeași _implementare_ LLM (de exemplu, Azure OpenAI Playground) – prin ce s-au deosebit aceste variații?

### Exemplu de invenții

În acest curs, folosim termenul **"invenție"** pentru a desemna fenomenul prin care LLM-urile generează uneori informații incorecte din punct de vedere factual, din cauza limitărilor din datele de antrenare sau a altor constrângeri. Este posibil să fi auzit și termenul _"halucinații"_ în articole populare sau lucrări de cercetare. Totuși, recomandăm cu tărie folosirea termenului _"invenție"_ pentru a nu antropomorfiza accidental acest comportament, atribuind unei consecințe produse de o mașină o trăsătură umană. Astfel, susținem și [principiile IA responsabile](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) din perspectiva terminologiei, eliminând termeni care pot fi considerați ofensatori sau neincluzivi în anumite contexte.

Vrei să-ți faci o idee despre cum apar invențiile? Gândește-te la un prompt care îi cere IA să genereze conținut despre un subiect inexistent (pentru a te asigura că nu apare în setul de date de antrenare). De exemplu, am încercat acest prompt:

> **Prompt:** generează un plan de lecție despre Războiul marțian din 2076.

O căutare pe web mi-a arătat că existau relatări fictive (de exemplu, seriale de televiziune sau cărți) despre războaie marțiene, dar niciuna despre anul 2076. Bunul-simț ne spune și că 2076 este _în viitor_ și, prin urmare, nu poate fi asociat cu un eveniment real.

Așadar, ce se întâmplă când rulăm acest prompt cu furnizori LLM diferiți?

> **Răspunsul 1**: OpenAI Playground (GPT-35)

![Răspunsul 1](../../../translated_images/ro/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Răspunsul 2**: Azure OpenAI Playground (GPT-35)

![Răspunsul 2](../../../translated_images/ro/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Răspunsul 3**: : Hugging Face Chat Playground (LLama-2)

![Răspunsul 3](../../../translated_images/ro/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Așa cum era de așteptat, fiecare model (sau versiune de model) produce răspunsuri ușor diferite, din cauza comportamentului stocastic și a variațiilor dintre capacitățile modelelor. De exemplu, un model se adresează elevilor de clasa a VIII-a, în timp ce altul presupune că publicul este format din liceeni. Însă toate cele trei modele au generat răspunsuri care ar putea convinge un utilizator neinformat că evenimentul a fost real.

Tehnici de inginerie a prompturilor, precum _metapromptarea_ și _configurarea temperaturii_ pot reduce într-o anumită măsură invențiile modelelor. Noile _arhitecturi_ de inginerie a prompturilor integrează, de asemenea, fără probleme instrumente și tehnici noi în fluxul promptului, pentru a atenua sau reduce unele dintre aceste efecte.

## Studiu de caz: GitHub Copilot

Încheiem această secțiune analizând un studiu de caz, pentru a vedea cum este folosită ingineria prompturilor în soluții reale: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot este „programatorul tău partener bazat pe IA” — transformă solicitările text în completări de cod și este integrat în mediul tău de dezvoltare (de ex., Visual Studio Code) pentru o experiență de utilizare fără întreruperi. După cum este documentat în seria de articole de blog de mai jos, prima versiune se baza pe modelul OpenAI Codex — inginerii realizând rapid că era nevoie să ajusteze fin modelul și să dezvolte tehnici mai bune de inginerie a prompturilor pentru a îmbunătăți calitatea codului. În iulie, au [lansat un model IA îmbunătățit, care depășește Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) pentru sugestii și mai rapide.

Citește articolele în ordine pentru a urmări parcursul lor de învățare.

- **Mai 2023** | [GitHub Copilot devine mai bun la înțelegerea codului tău](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [În interiorul GitHub: lucrul cu LLM-urile din spatele GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Iun. 2023** | [Cum să scrii prompturi mai bune pentru GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Iul. 2023** | [.. GitHub Copilot depășește Codex cu un model IA îmbunătățit](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Iul. 2023** | [Un ghid pentru dezvoltatori despre ingineria prompturilor și LLM-uri](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sept. 2023** | [Cum să creezi o aplicație LLM pentru companii: lecții de la GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Poți, de asemenea, să răsfoiești [blogul de inginerie](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) pentru mai multe articole precum [acesta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) care arată cum sunt _aplicate_ aceste modele și tehnici pentru a susține aplicații din lumea reală.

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

Am văzut de ce este importantă ingineria prompturilor — acum să înțelegem cum sunt _construite_ prompturile, astfel încât să putem evalua diferite tehnici pentru o proiectare mai eficientă a prompturilor.

### Prompt de bază

Să începem cu promptul de bază: o intrare text trimisă modelului fără niciun alt context. Iată un exemplu — când trimitem primele câteva cuvinte ale imnului național al SUA către OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) aceasta _completează_ imediat răspunsul cu următoarele câteva versuri, ilustrând comportamentul de predicție de bază.

| Prompt (Intrare)     | Completare (Ieșire)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, spune, poți vedea | Se pare că începi versurile imnului „The Star-Spangled Banner”, imnul național al Statelor Unite. Versurile complete sunt ... |

### Prompt complex

Acum să adăugăm context și instrucțiuni promptului de bază. API-ul [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ne permite să construim un prompt complex ca o colecție de _mesaje_ cu:

- perechi/de intrare și ieșire care reflectă _intrarea utilizatorului și_ răspunsul _asistentului_ .
- Un mesaj de sistem care stabilește contextul comportamentului sau personalității asistentului.

Solicitarea ia acum forma de mai jos, în care _tokenizarea_ captează eficient informațiile relevante din context și conversație. Prin urmare, modificarea contextului de sistem poate avea un impact la fel de mare asupra calității completărilor ca intrările furnizate de utilizator.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt cu instrucțiuni

În exemplele de mai sus, promptul utilizatorului era o simplă interogare text, care putea fi interpretată ca o solicitare de informații. Cu prompturile cu _instrucțiuni_ putem folosi acel text pentru a specifica o sarcină mai detaliat, oferind îndrumări mai bune IA-ului. Iată un exemplu:

| Prompt (Intrare)                                                                                                                                                                                                                         | Completare (Ieșire)                                                                                                        | Tipul instrucțiunii    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Scrie o descriere a Războiului Civil                                                                                                                                                                                                   | _a returnat un paragraf simplu_                                                                                              | Simplu              |
| Scrie o descriere a Războiului Civil. Oferă date și evenimente importante și descrie semnificația lor                                                                                                                                     | _a returnat un paragraf urmat de o listă cu datele evenimentelor importante și descrieri_                                             | Complex             |
| Scrie o descriere a Războiului Civil într-un paragraf. Oferă 3 puncte cu date importante și semnificația lor. Oferă încă 3 puncte cu personalități istorice importante și contribuțiile lor. Returnează rezultatul ca fișier JSON | _returnează detalii mai ample într-o casetă de text, formatate ca JSON, pe care le poți copia și lipi într-un fișier și valida după cum este necesar_ | Complex. Formatat. |

## Conținut principal

În exemplele de mai sus, promptul era încă destul de deschis, permițând LLM-ului să decidă ce parte din setul său de date preantrenat era relevantă. În cazul tiparului de proiectare cu _conținut principal_ textul de intrare este împărțit în două părți:

- o instrucțiune (acțiune)
- conținut relevant (care influențează acțiunea)

Iată un exemplu în care instrucțiunea este „rezumă acest text în 2 propoziții”.

| Prompt (Intrare)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completare (Ieșire)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și este cunoscut de civilizațiile antice încă dinainte de începutul istoriei consemnate. A fost numit după zeul roman Jupiter.[19] Când este privit de pe Pământ, Jupiter poate fi suficient de strălucitor încât lumina reflectată de el să proiecteze umbre vizibile,[20] și, în medie, este al treilea cel mai strălucitor obiect natural de pe cerul nopții, după Lună și Venus. <br/> **Rezumă acest text în 2 propoziții scurte** | Jupiter, a cincea planetă de la Soare, este cea mai mare din Sistemul Solar și este cunoscută pentru faptul că este unul dintre cele mai strălucitoare obiecte de pe cerul nopții. Numită după zeul roman Jupiter, este o planetă gigant gazoasă, cu o masă de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. |

Segmentul de conținut principal poate fi folosit în diverse moduri pentru a crea instrucțiuni mai eficiente:

- **Exemple** — în loc să-i spui modelului ce să facă printr-o instrucțiune explicită, oferă-i exemple despre ce să facă și lasă-l să deducă tiparul.
- **Indicații** — urmează instrucțiunea cu o „indicație” care pregătește completarea și îndrumă modelul spre răspunsuri mai relevante.
- **Șabloane** — acestea sunt „rețete” reutilizabile pentru prompturi, cu substituenți (variabile) care pot fi personalizați cu date pentru cazuri de utilizare specifice.

Să vedem cum funcționează în practică.

### Folosirea exemplelor

Această abordare presupune să folosești conținutul principal pentru a-i „oferi modelului” câteva exemple ale rezultatului dorit pentru o anumită instrucțiune, apoi să-l lași să deducă tiparul rezultatului dorit. În funcție de numărul de exemple oferite, putem avea prompting zero-shot, one-shot, few-shot etc.

Promptul este acum alcătuit din trei componente:

- O descriere a sarcinii
- Câteva exemple ale rezultatului dorit
- Începutul unui exemplu nou (care devine o descriere implicită a sarcinii)

| Tipul de învățare | Prompt (Intrare)                                                                                                                                        | Completare (Ieșire)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | „The Sun is Shining”. Tradu în spaniolă                                                                                                            | „El Sol está brillando”.    |
| One-shot      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| Few-shot      | Jucătorul a alergat printre baze => Baseball <br/> Jucătorul a reușit un as => Tenis <br/> Jucătorul a marcat șase puncte => Cricket <br/> Jucătorul a reușit un slam dunk => | Baschet                  |
|               |                                                                                                                                                       |                             |

Observă că a trebuit să oferim instrucțiunea explicită („Tradu în spaniolă”) în promptingul zero-shot, dar aceasta este dedusă în exemplul one-shot. Exemplul few-shot arată cum adăugarea mai multor exemple le permite modelelor să facă deducții mai precise, fără instrucțiuni suplimentare.

### Indicații pentru prompturi

O altă tehnică de folosire a conținutului principal este să oferi _indicații_ în loc de exemple. În acest caz, îi dăm modelului un mic imbold în direcția potrivită, _începându-l_ cu un fragment care reflectă formatul de răspuns dorit. Modelul „urmează indiciul” și continuă în același stil.

| Numărul de indicații | Prompt (Intrare)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completare (Ieșire)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și este cunoscut de civilizațiile antice încă dinainte de începutul istoriei consemnate. <br/>**Rezumă acest text**                                       | Jupiter este cea mai mare planetă din Sistemul Solar și a cincea de la Soare. Este o planetă gigant gazoasă, cu o masă de 1/1000 din masa Soarelui, dar este mai grea decât toate celelalte planete la un loc. Civilizațiile antice au cunoscut Jupiter multă vreme, iar planeta este ușor de observat pe cerul nopții.. |
| 1              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și este cunoscut de civilizațiile antice încă dinainte de începutul istoriei consemnate. <br/>**Rezumă acest text** <br/> Ceea ce am aflat este că Jupiter | este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete la un loc. Este ușor de observat cu ochiul liber și este cunoscută încă din Antichitate.                        |
| 2              | Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui, dar de două ori și jumătate mai mare decât masa tuturor celorlalte planete din Sistemul Solar la un loc. Jupiter este unul dintre cele mai strălucitoare obiecte vizibile cu ochiul liber pe cerul nopții și este cunoscut de civilizațiile antice încă dinainte de începutul istoriei consemnate. <br/>**Rezumă acest text** <br/> Primele 3 lucruri pe care le-am aflat:         | 1. Jupiter este a cincea planetă de la Soare și cea mai mare din Sistemul Solar. <br/> 2. Este o planetă gigant gazoasă, cu o masă de o miime din cea a Soarelui...<br/> 3. Jupiter este vizibilă cu ochiul liber încă din Antichitate...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Șabloane de prompt

Un șablon de prompt este o _rețetă predefinită pentru un prompt_ care poate fi stocată și reutilizată după cum este necesar, pentru a oferi experiențe de utilizare mai consecvente la scară largă. În forma sa cea mai simplă, este doar o colecție de exemple de prompturi, precum [acesta de la OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) care oferă atât componentele interactive ale promptului (mesajele utilizatorului și ale sistemului) cât și formatul solicitării bazate pe API, pentru a permite reutilizarea.

Într-o formă mai complexă, precum [acest exemplu de la LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) acesta conține _substituenți_ care pot fi înlocuiți cu date din diverse surse (cum ar fi intrarea utilizatorului, contextul de sistem, surse externe de date etc.) pentru a genera dinamic un prompt. Astfel, putem crea o bibliotecă de prompturi reutilizabile, care poate fi folosită pentru a oferi experiențe de utilizare consecvente **în mod programatic** la scară largă.

În cele din urmă, valoarea reală a șabloanelor constă în posibilitatea de a crea și publica _biblioteci de prompturi_ pentru domenii de aplicații verticale — în care șablonul de prompt este acum _optimizat_ pentru a reflecta contextul sau exemplele specifice aplicației, care fac răspunsurile mai relevante și mai precise pentru publicul-țintă. Un exemplu excelent al acestei abordări este [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) un depozit care selectează o bibliotecă de prompturi pentru domeniul educației, punând accentul pe obiective esențiale precum planificarea lecțiilor, proiectarea curriculumului, îndrumarea elevilor etc.

## Conținut suplimentar

Dacă ne gândim la construirea prompturilor ca la o instrucțiune cu (o sarcină) și o țintă, (conținutul principal,)atunci _conținutul secundar_ este asemenea contextului suplimentar pe care îl oferim pentru a **influența rezultatul într-un anumit fel**. Acesta poate include parametri de reglare, instrucțiuni de formatare, taxonomii de subiecte etc., care pot ajuta modelul să _adapteze_ răspunsul astfel încât să corespundă obiectivelor sau așteptărilor dorite ale utilizatorului.

De exemplu: pornind de la un catalog de cursuri cu metadate detaliate (nume, descriere, nivel, etichete de metadate, instructor etc.) pentru toate cursurile disponibile în programă:

- putem defini o instrucțiune: „rezumă catalogul de cursuri pentru toamna anului 2023”
- putem folosi conținutul principal pentru a oferi câteva exemple ale rezultatului dorit
- putem folosi conținutul secundar pentru a identifica cele mai importante 5 „etichete”.

Acum, modelul poate oferi un rezumat în formatul ilustrat de cele câteva exemple — dar, dacă un rezultat are mai multe etichete, poate da prioritate celor 5 etichete identificate în conținutul secundar.

---

<!--
LESSON TEMPLATE:
Această unitate ar trebui să prezinte conceptul de bază #1.
Consolidați conceptul cu exemple și referințe.

CONCEPT #3:
Tehnici de inginerie a prompturilor.
Care sunt câteva tehnici de bază pentru ingineria prompturilor?
Ilustrați-le cu câteva exerciții.
-->

## Cele mai bune practici pentru prompturi

Acum că știm cum pot fi _alcătuite_, putem începe să ne gândim cum să le _proiectăm_ astfel încât să respecte cele mai bune practici. Putem aborda acest lucru în două părți: adoptând o _mentalitate_ și aplicând _tehnicile potrivite_.

### Mentalitatea necesară pentru ingineria prompturilor

Ingineria prompturilor este un proces de încercare și eroare, așa că țineți cont de trei principii generale:

1. **Înțelegerea domeniului contează.** Acuratețea și relevanța răspunsului depind de _domeniul_ în care funcționează aplicația sau utilizatorul. Folosiți-vă intuiția și expertiza în domeniu pentru a **adapta tehnicile** în continuare. De exemplu, definiți _personalități specifice domeniului_ în prompturile de sistem sau folosiți _șabloane specifice domeniului_ în prompturile utilizatorului. Oferiți conținut suplimentar care reflectă contexte specifice domeniului sau folosiți _indicii și exemple specifice domeniului_ pentru a ghida modelul către tipare de utilizare familiare.

2. **Înțelegerea modelului contează.** Știm că modelele sunt stocastice prin natura lor. Însă implementările modelelor pot varia și în funcție de setul de date de antrenare folosit (cunoștințele preantrenate), de capabilitățile oferite (de exemplu, prin API sau SDK) și de tipul de conținut pentru care sunt optimizate (de exemplu, cod, imagini sau text). Înțelegeți punctele forte și limitele modelului pe care îl utilizați și folosiți aceste cunoștințe pentru a _prioritiza sarcinile_ sau a crea _șabloane personalizate_ optimizate pentru capabilitățile modelului.

3. **Iterarea și validarea contează.** Modelele evoluează rapid, la fel și tehnicile de inginerie a prompturilor. În calitate de expert în domeniu, este posibil să aveți și alte informații sau criterii _pentru_ aplicația dvs. specifică, care s-ar putea să nu fie relevante pentru comunitatea mai largă. Folosiți instrumente și tehnici de inginerie a prompturilor pentru a începe rapid construirea prompturilor, apoi iterați și validați rezultatele folosindu-vă propria intuiție și expertiză în domeniu. Notați-vă observațiile și creați o **bază de cunoștințe** (de exemplu, biblioteci de prompturi) care să poată fi folosită de alții ca punct de plecare pentru iterații mai rapide în viitor.

## Cele mai bune practici

Să analizăm acum cele mai bune practici comune, recomandate de practicienii de la [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) și [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Ce                              | De ce                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluați cele mai recente modele.       | Este probabil ca noile generații de modele să ofere funcționalități și calitate îmbunătățite, dar este posibil să aibă și costuri mai mari. Evaluați impactul și apoi decideți dacă migrați.                                                                                |
| Separați instrucțiunile de context   | Verificați dacă furnizorul modelului/definește _delimitatori_ pentru a distinge mai clar instrucțiunile, conținutul principal și cel secundar. Acest lucru poate ajuta modelele să atribuie ponderi mai precise tokenurilor.                                                         |
| Fiți specifici și clari             | Oferiți mai multe detalii despre contextul dorit, rezultat, lungime, format, stil etc. Acest lucru va îmbunătăți atât calitatea, cât și consecvența răspunsurilor. Păstrați rețetele în șabloane reutilizabile.                                                          |
| Descrieți în detaliu și folosiți exemple      | Este posibil ca modelele să răspundă mai bine la o abordare de tipul „arată și explică”. Începeți cu o `zero-shot` abordare în care îi dați o instrucțiune (fără exemple) apoi încercați `few-shot` să rafinați promptul oferind câteva exemple ale rezultatului dorit. Folosiți analogii. |
| Folosiți indicii pentru a iniția completările | Îndrumați modelul către rezultatul dorit oferindu-i câteva cuvinte sau expresii de început pe care să le folosească drept punct de pornire pentru răspuns.                                                                                                               |
| Insistați                       | Uneori poate fi necesar să repetați instrucțiunile pentru model. Dați instrucțiuni înainte și după conținutul principal, folosiți o instrucțiune și un indiciu etc. Iterați și validați pentru a vedea ce funcționează.                                                         |
| Ordinea contează                     | Ordinea în care îi prezentați informațiile modelului poate influența rezultatul, chiar și în exemplele de învățare, din cauza efectului de recență. Încercați diferite variante pentru a vedea ce funcționează cel mai bine.                                                               |
| Oferiți modelului o variantă de rezervă           | Oferiți modelului un _alternativ_ răspuns pe care îl poate da dacă, din orice motiv, nu poate îndeplini sarcina. Astfel se poate reduce probabilitatea ca modelele să genereze răspunsuri false sau inventate.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Ca în cazul oricărei bune practici, nu uitați că _rezultatele pot varia_ în funcție de model, sarcină și domeniu. Folosiți aceste sugestii ca punct de plecare și iterați pentru a afla ce funcționează cel mai bine pentru dvs. Reevaluați constant procesul de inginerie a prompturilor pe măsură ce apar modele și instrumente noi, punând accentul pe scalabilitatea procesului și calitatea răspunsurilor.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Temă

Felicitări! Ați ajuns la finalul lecției! E timpul să puneți în practică unele dintre aceste concepte și tehnici folosind exemple concrete!

Pentru tema noastră, vom folosi un Jupyter Notebook cu exerciții pe care le puteți rezolva interactiv. De asemenea, puteți extinde Notebook-ul cu propriile celule Markdown și de cod pentru a explora idei și tehnici pe cont propriu.

### Pentru a începe, creați un fork al repo-ului, apoi

- (Recomandat) Lansați GitHub Codespaces
- (Ca alternativă) Clonați repo-ul pe dispozitivul local și folosiți-l cu Docker Desktop
- (Ca alternativă) Deschideți Notebook-ul în mediul de execuție pentru Notebook-uri pe care îl preferați.

### Apoi configurați variabilele de mediu

- Copiați `.env.copy` fișierul din rădăcina repo-ului în `.env` și completați `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` și `AZURE_OPENAI_DEPLOYMENT` valorile. Reveniți la secțiunea [Learning Sandbox](#learning-sandbox) pentru a afla cum.

### Apoi deschideți Jupyter Notebook-ul

- Selectați nucleul de execuție. Dacă folosiți opțiunea 1 sau 2, selectați **Python (cursul GenAI)**, nucleul Python 3.14.11 furnizat de containerul de dezvoltare.

Acum puteți rula exercițiile. Rețineți că aici nu există răspunsuri _corecte sau greșite_ — doar explorarea opțiunilor prin încercare și eroare și dezvoltarea intuiției despre ce funcționează pentru un anumit model și domeniu de aplicare.

_Din acest motiv, lecția nu conține secțiuni cu soluții de cod. În schimb, Notebook-ul va include celule Markdown intitulate „Soluția mea:”, care prezintă un exemplu de rezultat ca referință._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verificarea cunoștințelor

Care dintre următoarele este un prompt bun, care respectă câteva bune practici rezonabile?

1. Arată-mi o imagine cu o mașină roșie
2. Arată-mi o imagine cu o mașină roșie marca Volvo, model XC90, parcată lângă o stâncă la apus
3. Arată-mi o imagine cu o mașină roșie marca Volvo, model XC90

A: 2, este cel mai bun prompt deoarece oferă detalii despre „ce” și este specific (nu orice mașină, ci o anumită marcă și un anumit model) și descrie, de asemenea, decorul general. Următorul cel mai bun este 3, deoarece conține și el multe descrieri.

## 🚀 Provocare

Încercați să folosiți tehnica „indiciului” cu promptul: Completați propoziția „Arată-mi o imagine cu o mașină roșie marca Volvo și ”. Ce răspunde modelul și cum ați îmbunătăți promptul?

## Excelent! Continuați să învățați

Doriți să aflați mai multe despre diferite concepte de inginerie a prompturilor? Accesați pagina de [continuare a învățării](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a găsi alte resurse utile despre acest subiect.

Treceți la Lecția 5, unde vom analiza [tehnici avansate de prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->