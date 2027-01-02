# Construirea aplicațiilor de chat bazate pe IA generativă

[![Construirea aplicațiilor de chat bazate pe IA generativă](../../../translated_images/ro/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Acum că am văzut cum putem construi aplicații de generare a textului, să analizăm aplicațiile de chat.

Aplicațiile de chat au devenit parte integrantă din viața noastră de zi cu zi, oferind mai mult decât un simplu mijloc de conversație informală. Ele sunt componente esențiale ale serviciilor pentru clienți, ale asistenței tehnice și chiar ale sistemelor sofisticate de consultanță. Probabil că ați primit ajutor de la o aplicație de chat nu cu mult timp în urmă. Pe măsură ce integrăm tehnologii mai avansate, precum IA generativă, în aceste platforme, complexitatea crește, la fel și provocările.

Trebuie să găsim răspunsuri la câteva întrebări:

- **Construirea aplicației**. Cum putem construi eficient și integra fără probleme aceste aplicații bazate pe IA pentru cazuri de utilizare specifice?
- **Monitorizarea**. După implementare, cum putem monitoriza și garanta că aplicațiile funcționează la cel mai înalt nivel de calitate, atât din punctul de vedere al funcționalității, cât și al respectării [celor șase principii ale IA responsabile](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Pe măsură ce înaintăm într-o epocă definită de automatizare și interacțiuni fluide între oameni și mașini, este esențial să înțelegem cum transformă IA generativă amploarea, profunzimea și adaptabilitatea aplicațiilor de chat. În această lecție vom analiza aspectele arhitecturale care susțin aceste sisteme complexe, vom aprofunda metodele de ajustare fină pentru sarcini specifice unui domeniu și vom evalua indicatorii și considerațiile relevante pentru asigurarea unei implementări responsabile a IA.

## Introducere

Această lecție cuprinde:

- Tehnici pentru construirea și integrarea eficientă a aplicațiilor de chat.
- Modul de aplicare a personalizării și ajustării fine în aplicații.
- Strategii și considerații pentru monitorizarea eficientă a aplicațiilor de chat.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea:

- Descrie considerațiile privind construirea și integrarea aplicațiilor de chat în sistemele existente.
- Personaliza aplicațiile de chat pentru cazuri de utilizare specifice.
- Identifica indicatorii-cheie și considerațiile necesare pentru monitorizarea și menținerea eficientă a calității aplicațiilor de chat bazate pe IA.
- Vă asigura că aplicațiile de chat utilizează IA în mod responsabil.

## Integrarea IA generative în aplicațiile de chat

Îmbunătățirea aplicațiilor de chat cu ajutorul IA generative nu înseamnă doar să le facem mai inteligente; este vorba despre optimizarea arhitecturii, performanței și interfeței cu utilizatorul pentru a oferi o experiență de calitate. Acest lucru presupune analizarea fundamentelor arhitecturale, a integrărilor API și a considerațiilor privind interfața cu utilizatorul. Această secțiune își propune să vă ofere un ghid cuprinzător pentru a naviga prin aceste aspecte complexe, fie că integrați aplicațiile în sisteme existente, fie că le construiți ca platforme independente.

La sfârșitul acestei secțiuni, veți avea competențele necesare pentru a crea și integra eficient aplicații de chat.

### Chatbot sau aplicație de chat?

Înainte de a începe să construim aplicații de chat, să comparăm „chatboturile” cu „aplicațiile de chat bazate pe IA”, care au roluri și funcționalități distincte. Scopul principal al unui chatbot este să automatizeze anumite sarcini conversaționale, cum ar fi răspunsul la întrebări frecvente sau urmărirea unui colet. De obicei, acesta funcționează pe baza unei logici bazate pe reguli sau a unor algoritmi IA complecși. În schimb, o aplicație de chat bazată pe IA este un mediu mult mai amplu, conceput pentru a facilita diverse forme de comunicare digitală între utilizatori, precum conversații prin text, voce și video. Caracteristica sa definitorie este integrarea unui model de IA generativă care simulează conversații nuanțate, asemănătoare celor umane, generând răspunsuri pe baza unei game variate de intrări și indicii contextuale. O aplicație de chat bazată pe IA generativă poate participa la discuții din domenii diverse, se poate adapta la evoluția contextului conversațional și chiar poate produce dialoguri creative sau complexe.

Tabelul de mai jos prezintă principalele diferențe și asemănări pentru a ne ajuta să înțelegem rolurile distincte ale acestora în comunicarea digitală.

| Chatbot                               | Aplicație de chat bazată pe IA generativă |
| ------------------------------------- | -------------------------------------- |
| Axat pe sarcini și bazat pe reguli           | Sensibilă la context                          |
| Adesea integrat în sisteme mai mari  | Poate găzdui unul sau mai multe chatboturi      |
| Limitat la funcții programate       | Încorporează modele de IA generativă      |
| Interacțiuni specializate și structurate | Capabil de discuții pe teme diverse     |

### Utilizarea funcționalităților predefinite cu SDK-uri și API-uri

Când construiți o aplicație de chat, un prim pas excelent este să evaluați ce există deja. Utilizarea SDK-urilor și API-urilor pentru a construi aplicații de chat este o strategie avantajoasă din mai multe motive. Integrând SDK-uri și API-uri bine documentate, vă poziționați strategic aplicația pentru succes pe termen lung și abordați preocupările legate de scalabilitate și întreținere.

- **Accelerează procesul de dezvoltare și reduce costurile indirecte**: Dacă vă bazați pe funcționalități predefinite în loc să le construiți singuri, operațiune costisitoare, vă puteți concentra asupra altor aspecte ale aplicației pe care le considerați mai importante, cum ar fi logica de business.
- **Performanță mai bună**: Când construiți funcționalități de la zero, vă veți întreba în cele din urmă: „Cum se scalează? Poate această aplicație să gestioneze o creștere bruscă a numărului de utilizatori?” SDK-urile și API-urile bine întreținute au adesea soluții încorporate pentru aceste probleme.
- **Întreținere mai ușoară**: Actualizările și îmbunătățirile sunt mai ușor de gestionat, deoarece majoritatea API-urilor și SDK-urilor necesită doar actualizarea unei biblioteci atunci când apare o versiune mai nouă.
- **Acces la tehnologie de ultimă generație**: Utilizarea modelelor ajustate fin și antrenate pe seturi extinse de date oferă aplicației capabilități de procesare a limbajului natural.

Accesarea funcționalităților unui SDK sau API presupune de obicei obținerea permisiunii de a utiliza serviciile oferite, adesea prin folosirea unei chei unice sau a unui token de autentificare. Vom folosi biblioteca Python OpenAI pentru a vedea cum funcționează acest lucru. Puteți încerca și pe cont propriu, folosind următorul [notebook pentru OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) sau [notebook pentru Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) din această lecție.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Exemplul de mai sus folosește modelul GPT-5 mini cu Responses API pentru a procesa solicitarea, dar observați că cheia API este configurată înainte de acest pas. Dacă nu ați configurat cheia, ați primi o eroare.

## Experiența utilizatorului (UX)

Principiile generale de UX se aplică și aplicațiilor de chat, însă iată câteva considerații suplimentare care devin deosebit de importante din cauza componentelor de învățare automată implicate.

- **Mecanism de clarificare a ambiguităților**: Modelele de IA generativă generează uneori răspunsuri ambigue. O funcție care le permite utilizatorilor să ceară clarificări poate fi utilă atunci când se confruntă cu această problemă.
- **Păstrarea contextului**: Modelele avansate de IA generativă pot reține contextul unei conversații, ceea ce poate fi esențial pentru experiența utilizatorului. Posibilitatea de a controla și gestiona contextul îmbunătățește experiența utilizatorului, dar introduce riscul păstrării informațiilor sensibile despre acesta. Considerațiile privind perioada de stocare a acestor informații, cum ar fi introducerea unei politici de retenție, pot echilibra nevoia de context cu protejarea confidențialității.
- **Personalizare**: Datorită capacității de a învăța și de a se adapta, modelele de IA oferă utilizatorilor o experiență individualizată. Personalizarea experienței utilizatorului prin funcții precum profilurile de utilizator nu doar îl face pe acesta să simtă că este înțeles, ci îl ajută și să găsească răspunsuri specifice, creând o interacțiune mai eficientă și mai satisfăcătoare.

Un exemplu de personalizare îl reprezintă setările „Instrucțiuni personalizate” din ChatGPT de la OpenAI. Acestea vă permit să oferiți informații despre dumneavoastră care pot constitui un context important pentru solicitările adresate. Iată un exemplu de instrucțiune personalizată.

![Setările pentru instrucțiuni personalizate din ChatGPT](../../../translated_images/ro/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Acest „profil” îi cere lui ChatGPT să creeze un plan de lecție despre liste înlănțuite. Observați că ChatGPT ține cont de faptul că utilizatoarea ar putea dori un plan de lecție mai detaliat, în funcție de experiența sa.

![O solicitare în ChatGPT pentru un plan de lecție despre liste înlănțuite](../../../translated_images/ro/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Cadrul Microsoft pentru mesajele de sistem adresate modelelor lingvistice mari

[Microsoft a oferit îndrumări](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) pentru redactarea unor mesaje de sistem eficiente la generarea răspunsurilor de către LLM-uri, structurate în patru domenii:

1. Definirea utilizatorilor cărora li se adresează modelul, precum și a capabilităților și limitărilor acestuia.
2. Definirea formatului de ieșire al modelului.
3. Oferirea de exemple specifice care demonstrează comportamentul dorit al modelului.
4. Adăugarea unor măsuri suplimentare de protecție a comportamentului.

### Accesibilitate

Indiferent dacă un utilizator are deficiențe de vedere, auz, motricitate sau cogniție, o aplicație de chat bine concepută ar trebui să poată fi folosită de toți. Lista următoare prezintă funcții specifice menite să îmbunătățească accesibilitatea pentru utilizatorii cu diverse deficiențe.

- **Funcții pentru deficiențe de vedere**: Teme cu contrast ridicat și text redimensionabil, compatibilitate cu cititoarele de ecran.
- **Funcții pentru deficiențe de auz**: Funcții de transformare a textului în vorbire și a vorbirii în text, indicii vizuale pentru notificările audio.
- **Funcții pentru deficiențe motorii**: Asistență pentru navigarea cu tastatura, comenzi vocale.
- **Funcții pentru deficiențe cognitive**: Opțiuni de limbaj simplificat.

## Personalizarea și ajustarea fină a modelelor lingvistice specifice unui domeniu

Imaginați-vă o aplicație de chat care înțelege jargonul companiei dumneavoastră și anticipează întrebările specifice adresate frecvent de utilizatorii săi. Merită menționate câteva abordări:

- **Utilizarea modelelor DSL**. DSL este prescurtarea de la „domain-specific language” (limbaj specific unui domeniu). Puteți folosi un așa-numit model DSL, antrenat pentru un anumit domeniu, ca să-i înțeleagă conceptele și scenariile.
- **Aplicarea ajustării fine**. Ajustarea fină este procesul de antrenare suplimentară a modelului cu date specifice.

## Personalizare: utilizarea unui DSL

Utilizarea modelelor lingvistice specifice unui domeniu (Modele DSL) poate spori implicarea utilizatorilor prin interacțiuni specializate și relevante contextual. Este vorba despre un model antrenat sau ajustat fin pentru a înțelege și genera text legat de un anumit domeniu, sector sau subiect. Opțiunile de utilizare a unui model DSL variază de la antrenarea unuia de la zero până la folosirea unor modele existente prin SDK-uri și API-uri. O altă opțiune este ajustarea fină, care presupune adaptarea unui model preantrenat existent la un domeniu specific.

## Personalizare: aplicarea ajustării fine

Ajustarea fină este luată adesea în considerare atunci când un model preantrenat nu este suficient de performant într-un domeniu specializat sau pentru o anumită sarcină.

De exemplu, întrebările medicale sunt complexe și necesită mult context. Atunci când un profesionist din domeniul medical pune un diagnostic unui pacient, se bazează pe o varietate de factori, precum stilul de viață sau afecțiunile preexistente, și poate chiar consulta jurnale medicale recente pentru a-și valida diagnosticul. În astfel de situații nuanțate, o aplicație de chat cu IA de uz general nu poate fi o sursă de încredere.

### Scenariu: o aplicație medicală

Să luăm în considerare o aplicație de chat concepută pentru a-i ajuta pe profesioniștii din domeniul medical, oferindu-le acces rapid la ghiduri de tratament, interacțiuni medicamentoase sau rezultate recente ale cercetărilor.

Un model de uz general ar putea fi suficient pentru a răspunde la întrebări medicale de bază sau pentru a oferi sfaturi generale, dar ar putea avea dificultăți în următoarele situații:

- **Cazuri foarte specifice sau complexe**. De exemplu, un neurolog ar putea întreba aplicația: „Care sunt cele mai bune practici actuale pentru tratarea epilepsiei farmacorezistente la copii?”
- **Lipsa informațiilor despre progresele recente**. Un model de uz general ar putea avea dificultăți în a oferi un răspuns actualizat care să includă cele mai recente progrese din neurologie și farmacologie.

În situații precum acestea, ajustarea fină a modelului cu un set de date medicale specializat îi poate îmbunătăți semnificativ capacitatea de a răspunde mai precis și mai fiabil la aceste întrebări medicale complexe. Pentru aceasta, este nevoie de acces la un set de date amplu și relevant, care să reflecte provocările și întrebările specifice domeniului cărora trebuie să li se răspundă.

## Considerații pentru o experiență de chat de înaltă calitate, bazată pe IA

Această secțiune prezintă criteriile aplicațiilor de chat „de înaltă calitate”, care includ colectarea unor indicatori ce pot conduce la acțiuni și respectarea unui cadru pentru utilizarea responsabilă a tehnologiei IA.

### Indicatori-cheie

Pentru a menține performanța de înaltă calitate a unei aplicații, este esențial să urmăriți indicatorii-cheie și aspectele relevante. Aceste măsurători nu doar asigură funcționalitatea aplicației, ci evaluează și calitatea modelului IA și experiența utilizatorului. Mai jos este o listă cu indicatori de bază, de IA și de experiență a utilizatorului care trebuie luați în considerare.

| Indicator                        | Definiție                                                                                                             | Considerații pentru dezvoltatorii de chat                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Disponibilitate**                    | Măsoară perioada în care aplicația este funcțională și accesibilă utilizatorilor.                                              | Cum veți reduce la minimum perioadele de nefuncționare?                                           |
| **Timp de răspuns**             | Timpul necesar aplicației pentru a răspunde la solicitarea unui utilizator.                                                          | Cum puteți optimiza procesarea solicitărilor pentru a îmbunătăți timpul de răspuns?           |
| **Precizie**                 | Raportul dintre predicțiile pozitive adevărate și numărul total de predicții pozitive                                     | Cum veți valida precizia modelului?                        |
| **Recall (Sensibilitate)**      | Raportul dintre predicțiile pozitive adevărate și numărul efectiv de cazuri pozitive                                               | Cum veți măsura și îmbunătăți recall-ul?                                  |
| **Scorul F1**                  | Media armonică a preciziei și recall-ului, care echilibrează compromisurile dintre acestea.                                   | Care este scorul F1 vizat? Cum veți echilibra precizia și recall-ul?  |
| **Perplexitate**                | Măsoară cât de bine se aliniază distribuția de probabilitate prezisă de model cu distribuția efectivă a datelor. | Cum veți reduce la minimum perplexitatea?                                         |
| **Indicatori ai satisfacției utilizatorilor** | Măsoară percepția utilizatorului asupra aplicației. De obicei, aceasta este evaluată prin sondaje.                                     | Cât de des veți colecta feedback de la utilizatori? Cum vă veți adapta pe baza acestuia? |
| **Rata de eroare**                | Rata cu care modelul face greșeli în înțelegere sau în rezultatele generate.                                                 | Ce strategii aveți pentru reducerea ratelor de eroare?               |
| **Cicluri de reantrenare**         | Frecvența cu care modelul este actualizat pentru a include date și informații noi.                                    | Cât de des veți reantrena modelul? Ce declanșează un ciclu de reantrenare?   |
| **Detectarea anomaliilor**         | Instrumente și tehnici pentru identificarea tiparelor neobișnuite care nu corespund comportamentului așteptat.                        | Cum veți răspunde la anomalii?                                        |

### Implementarea practicilor de IA responsabilă în aplicațiile de chat

Abordarea Microsoft privind IA responsabilă a identificat șase principii care ar trebui să ghideze dezvoltarea și utilizarea IA. Mai jos sunt prezentate principiile, definițiile lor și aspectele pe care dezvoltatorii de chat ar trebui să le ia în considerare, precum și motivele pentru care ar trebui să le trateze cu seriozitate.

| Principii             | Definiția Microsoft                                | Considerații pentru dezvoltatorii de chat                                      | De ce este important                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Echitate               | Sistemele AI ar trebui să trateze toate persoanele în mod echitabil.            | Asigurați-vă că aplicația de chat nu discriminează pe baza datelor utilizatorilor.  | Pentru a construi încredere și a promova incluziunea în rândul utilizatorilor; evită consecințele juridice.                |
| Fiabilitate și siguranță | Sistemele AI ar trebui să funcționeze în mod fiabil și sigur.        | Implementați testări și mecanisme de siguranță pentru a reduce la minimum erorile și riscurile.         | Asigură satisfacția utilizatorilor și previne posibilele prejudicii.                                 |
| Confidențialitate și securitate   | Sistemele AI ar trebui să fie sigure și să respecte confidențialitatea.      | Implementați măsuri solide de criptare și protecție a datelor.              | Pentru a proteja datele sensibile ale utilizatorilor și a respecta legile privind confidențialitatea.                         |
| Incluziune          | Sistemele AI ar trebui să ofere tuturor posibilitatea de a participa și să implice oamenii. | Proiectați interfața/și experiența utilizatorului astfel încât să fie accesibile și ușor de utilizat pentru publicuri diverse. | Asigură posibilitatea unui număr mai mare de persoane de a utiliza eficient aplicația.                   |
| Transparență           | Sistemele AI ar trebui să fie ușor de înțeles.                  | Oferiți documentație clară și explicații pentru răspunsurile AI.            | Este mai probabil ca utilizatorii să aibă încredere într-un sistem dacă înțeleg cum sunt luate deciziile. |
| Responsabilitate         | Oamenii ar trebui să răspundă pentru sistemele AI.          | Stabiliți un proces clar pentru auditarea și îmbunătățirea deciziilor AI.     | Permite îmbunătățirea continuă și luarea de măsuri corective în caz de greșeli.               |

## Exercițiu

Vezi [exercițiul](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Te va ghida printr-o serie de exerciții, de la rularea primelor solicitări de chat până la clasificarea și rezumarea textului și multe altele. Reține că exercițiile sunt disponibile în diferite limbaje de programare!

## Excelent! Continuă călătoria

După ce termini această lecție, consultă [colecția noastră de resurse pentru învățarea IA generative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda cunoștințele despre IA generativă!

Treci la Lecția 8 pentru a vedea cum poți începe să [construiești aplicații de căutare](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->