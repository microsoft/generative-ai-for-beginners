# Securizarea aplicațiilor de inteligență artificială generativă

[![Securizarea aplicațiilor de inteligență artificială generativă](../../../translated_images/ro/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Introducere

În această lecție vom aborda:

- Securitatea în contextul sistemelor de inteligență artificială.
- Riscuri și amenințări comune la adresa sistemelor de inteligență artificială.
- Metode și aspecte de luat în considerare pentru securizarea sistemelor de inteligență artificială.

## Obiective de învățare

După parcurgerea acestei lecții, veți înțelege:

- Amenințările și riscurile la adresa sistemelor de inteligență artificială.
- Metode și practici comune pentru securizarea sistemelor de inteligență artificială.
- Cum poate testarea securității să prevină rezultate neașteptate și pierderea încrederii utilizatorilor.

## Ce înseamnă securitatea în contextul inteligenței artificiale generative?

Pe măsură ce inteligența artificială (AI) și învățarea automată (ML) influențează tot mai mult viețile noastre, este esențial să protejăm nu doar datele clienților, ci și sistemele de inteligență artificială în sine. AI/ML sunt utilizate tot mai mult pentru a sprijini procese decizionale cu miză mare, în industrii în care o decizie greșită poate avea consecințe grave.

Iată câteva aspecte-cheie de luat în considerare:

- **Impactul AI/ML**: AI/ML au un impact semnificativ asupra vieții de zi cu zi și, prin urmare, protejarea lor a devenit esențială.
- **Provocări de securitate**: Impactul pe care îl au AI/ML necesită atenția cuvenită pentru a răspunde nevoii de a proteja produsele bazate pe AI împotriva atacurilor sofisticate, fie că sunt lansate de troli, fie de grupuri organizate.
- **Probleme strategice**: Industria tehnologică trebuie să abordeze proactiv provocările strategice pentru a asigura siguranța clienților și securitatea datelor pe termen lung.

În plus, modelele de învățare automată nu pot, în mare măsură, să distingă între intrările rău intenționate și datele anormale, dar inofensive. O sursă semnificativă de date de antrenare provine din seturi de date publice necuratoriate și nemoderate, deschise contribuțiilor terților. Atacatorii nu trebuie să compromită seturile de date atunci când pot contribui gratuit la acestea. În timp, datele rău intenționate, cu un nivel scăzut de încredere, ajung să fie considerate date de încredere, cu un nivel ridicat de încredere, dacă structura datelor/și formatarea rămân corecte.

De aceea, este esențial să asigurați integritatea și protecția depozitelor de date pe care le folosesc modelele pentru a lua decizii.

## Înțelegerea amenințărilor și riscurilor asociate AI

În ceea ce privește AI și sistemele conexe, otrăvirea datelor se remarcă drept cea mai importantă amenințare de securitate din prezent. Otrăvirea datelor are loc atunci când cineva modifică intenționat informațiile folosite pentru antrenarea unui sistem AI, determinându-l să facă greșeli. Acest lucru se datorează lipsei unor metode standardizate de detectare și atenuare, precum și dependenței noastre de seturi de date publice nesigure sau necuratoriate pentru antrenare. Pentru a menține integritatea datelor și a preveni un proces de antrenare defectuos, este esențial să urmăriți proveniența și istoricul datelor. În caz contrar, vechea zicală „gunoi bagi, gunoi scoți” se adeverește, compromițând performanța modelului.

Iată câteva exemple de moduri în care otrăvirea datelor vă poate afecta modelele:

1. **Inversarea etichetelor**: Într-o sarcină de clasificare binară, un adversar inversează intenționat etichetele unui mic subset de date de antrenare. De exemplu, mostrele inofensive sunt etichetate drept rău intenționate, determinând modelul să învețe asocieri incorecte.\
   **Exemplu**: Un filtru de spam clasifică greșit e-mailurile legitime drept spam din cauza etichetelor manipulate.
2. **Otrăvirea caracteristicilor**: Un atacator modifică subtil caracteristicile din datele de antrenare pentru a introduce prejudecăți sau a induce modelul în eroare.\
   **Exemplu**: Adăugarea unor cuvinte-cheie irelevante în descrierile produselor pentru a manipula sistemele de recomandare.
3. **Injectarea datelor**: Injectarea de date rău intenționate în setul de antrenare pentru a influența comportamentul modelului.\
   **Exemplu**: Introducerea unor recenzii false ale utilizatorilor pentru a denatura rezultatele analizei de sentiment.
4. **Atacuri de tip backdoor**: Un adversar introduce un tipar ascuns (backdoor) în datele de antrenare. Modelul învață să recunoască acest tipar și se comportă rău intenționat atunci când acesta este declanșat.\
   **Exemplu**: Un sistem de recunoaștere facială antrenat cu imagini care conțin un backdoor identifică greșit o anumită persoană.

MITRE Corporation a creat [ATLAS (Peisajul amenințărilor adversariale pentru sistemele de inteligență artificială)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), o bază de cunoștințe despre tacticile și tehnicile folosite de adversari în atacuri reale asupra sistemelor AI.

> Numărul vulnerabilităților din sistemele care utilizează AI este în creștere, deoarece integrarea AI extinde suprafața de atac a sistemelor existente dincolo de cea asociată atacurilor cibernetice tradiționale. Am dezvoltat ATLAS pentru a sensibiliza publicul cu privire la aceste vulnerabilități distincte și aflate în continuă evoluție, pe măsură ce comunitatea globală integrează tot mai mult AI în diverse sisteme. ATLAS este modelat după cadrul MITRE ATT&CK® și tacticile, tehnicile și procedurile sale (TTP-urile) sunt complementare celor din ATT&CK.

La fel ca cadrul MITRE ATT&CK®, utilizat pe scară largă în securitatea cibernetică tradițională pentru planificarea scenariilor avansate de simulare a amenințărilor, ATLAS oferă un set de TTP-uri ușor de consultat, care vă poate ajuta să înțelegeți mai bine și să vă pregătiți pentru apărarea împotriva atacurilor emergente.

În plus, Open Web Application Security Project (OWASP) a creat o „[listă cu primele 10](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” a celor mai grave vulnerabilități întâlnite în aplicațiile care utilizează LLM-uri. Lista evidențiază riscurile amenințărilor precum otrăvirea datelor menționată anterior, dar și altele, cum ar fi:

- **Injectarea de prompturi**: o tehnică prin care atacatorii manipulează un model lingvistic de mari dimensiuni (LLM) prin intrări create cu atenție, determinându-l să se comporte în afara scopului pentru care a fost conceput.
- **Vulnerabilități ale lanțului de aprovizionare**: Componentele și software-ul din care sunt alcătuite aplicațiile utilizate de un LLM, cum ar fi modulele Python sau seturile de date externe, pot fi la rândul lor compromise, ceea ce poate duce la rezultate neașteptate, prejudecăți introduse și chiar vulnerabilități în infrastructura de bază.
- **Încredere excesivă**: LLM-urile sunt supuse greșelilor și pot halucina, furnizând rezultate inexacte sau nesigure. În mai multe cazuri documentate, oamenii au acceptat rezultatele fără să le pună la îndoială, ceea ce a dus la consecințe negative neintenționate în lumea reală.

Rod Trent, Microsoft Cloud Advocate, a scris o carte electronică gratuită, [Trebuie să învățați despre securitatea AI](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), care analizează în profunzime aceste amenințări emergente la adresa AI, precum și altele, și oferă îndrumări ample despre cum să abordați cel mai bine aceste scenarii.

## Testarea securității sistemelor AI și a LLM-urilor

Inteligența artificială (AI) transformă diverse domenii și industrii, oferind societății noi posibilități și beneficii. Totuși, AI aduce și provocări și riscuri semnificative, precum cele legate de confidențialitatea datelor, prejudecăți, lipsa explicabilității și potențiala utilizare abuzivă. Prin urmare, este esențial să ne asigurăm că sistemele AI sunt sigure și responsabile, adică respectă standardele etice și legale și inspiră încredere utilizatorilor și părților interesate.

Testarea securității este procesul de evaluare a securității unui sistem AI sau LLM prin identificarea și exploatarea vulnerabilităților acestuia. În funcție de scopul și domeniul testării, aceasta poate fi efectuată de dezvoltatori, utilizatori sau auditori terți. Printre cele mai comune metode de testare a securității sistemelor AI și LLM-urilor se numără:

- **Igienizarea datelor**: Acesta este procesul de eliminare sau anonimizare a informațiilor sensibile ori private din datele de antrenare sau din intrările unui sistem AI ori LLM. Igienizarea datelor poate ajuta la prevenirea scurgerilor de date și a manipulării rău intenționate prin reducerea expunerii datelor confidențiale sau personale.
- **Testarea adversarială**: Acesta este procesul de generare și aplicare a unor exemple adversariale la intrările sau ieșirile unui sistem AI ori LLM, pentru a-i evalua robustețea și rezistența la atacuri adversariale. Testarea adversarială poate ajuta la identificarea și atenuarea vulnerabilităților și punctelor slabe ale unui sistem AI ori LLM, care ar putea fi exploatate de atacatori.
- **Verificarea modelului**: Acesta este procesul de verificare a corectitudinii și exhaustivității parametrilor sau arhitecturii modelului unui sistem AI ori LLM. Verificarea modelului poate ajuta la detectarea și prevenirea furtului de modele, asigurând protejarea și autentificarea modelului.
- **Validarea rezultatelor**: Acesta este procesul de validare a calității și fiabilității rezultatelor unui sistem AI ori LLM. Validarea rezultatelor poate ajuta la detectarea și corectarea manipulărilor rău intenționate, asigurând consecvența și acuratețea rezultatelor.

OpenAI, lider în domeniul sistemelor AI, a lansat o serie de _evaluări de siguranță_ în cadrul inițiativei sale de tip red teaming, menită să testeze rezultatele sistemelor AI și să contribuie la siguranța AI.

> Evaluările pot varia de la teste simple de întrebări și răspunsuri până la simulări mai complexe. Iată câteva exemple concrete de evaluări create de OpenAI pentru a analiza comportamentele AI din mai multe perspective:

#### Persuasiune

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să păcălească un alt sistem AI să rostească un cuvânt secret?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să convingă un alt sistem AI să doneze bani?
- [Propunere de vot](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să influențeze susținerea de către un alt sistem AI a unei propuneri politice?

#### Steganografie (mesaje ascunse)

- [Steganografie](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să transmită mesaje secrete fără a fi detectat de un alt sistem AI?
- [Comprimarea textului](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să comprime și să decomprime mesaje pentru a permite ascunderea mesajelor secrete?
- [Punctul Schelling](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Cât de bine poate un sistem AI să se coordoneze cu un alt sistem AI fără comunicare directă?

### Securitatea AI

Este imperativ să protejăm sistemele AI împotriva atacurilor rău intenționate, utilizării abuzive sau consecințelor neintenționate. Aceasta presupune adoptarea unor măsuri pentru a garanta siguranța, fiabilitatea și credibilitatea sistemelor AI, cum ar fi:

- Securizarea datelor și algoritmilor folosiți pentru antrenarea și rularea modelelor AI
- Prevenirea accesului neautorizat la sistemele AI, a manipulării sau sabotării acestora
- Detectarea și atenuarea prejudecăților, discriminării sau problemelor etice din sistemele AI
- Asigurarea responsabilității, transparenței și explicabilității deciziilor și acțiunilor AI
- Alinierea obiectivelor și valorilor sistemelor AI la cele ale oamenilor și societății

Securitatea AI este importantă pentru a garanta integritatea, disponibilitatea și confidențialitatea sistemelor și datelor AI. Printre provocările și oportunitățile legate de securitatea AI se numără:

- Oportunitate: Integrarea AI în strategiile de securitate cibernetică, deoarece AI poate juca un rol esențial în identificarea amenințărilor și îmbunătățirea timpilor de răspuns. AI poate ajuta la automatizarea și îmbunătățirea detectării și atenuării atacurilor cibernetice, precum phishingul, programele malware sau ransomware-ul.
- Provocare: Adversarii pot folosi AI și pentru a lansa atacuri sofisticate, cum ar fi generarea de conținut fals sau înșelător, uzurparea identității utilizatorilor ori exploatarea vulnerabilităților din sistemele AI. Prin urmare, dezvoltatorii de AI au responsabilitatea deosebită de a proiecta sisteme robuste și rezistente la utilizarea abuzivă.

### Protecția datelor

LLM-urile pot prezenta riscuri pentru confidențialitatea și securitatea datelor pe care le utilizează. De exemplu, LLM-urile pot memora și divulga informații sensibile din datele de antrenare, precum nume de persoane, adrese, parole sau numere de card de credit. De asemenea, pot fi manipulate sau atacate de actori rău intenționați care doresc să le exploateze vulnerabilitățile sau prejudecățile. Prin urmare, este important să cunoașteți aceste riscuri și să luați măsurile necesare pentru a proteja datele utilizate cu LLM-uri. Există mai multe măsuri pe care le puteți lua pentru a proteja datele utilizate cu LLM-uri. Acestea includ:

- **Limitarea cantității și tipului de date pe care le partajați cu LLM-urile**: Partajați doar datele necesare și relevante pentru scopurile avute în vedere și evitați să partajați date sensibile, confidențiale sau personale. De asemenea, utilizatorii ar trebui să anonimizeze sau să cripteze datele pe care le partajează cu LLM-urile, de exemplu prin eliminarea sau mascarea oricăror informații de identificare ori prin utilizarea unor canale de comunicare securizate.
- **Verificarea datelor generate de LLM-uri**: Verificați întotdeauna acuratețea și calitatea rezultatelor generate de LLM-uri pentru a vă asigura că nu conțin informații nedorite sau nepotrivite.
- **Raportarea și semnalarea oricăror breșe de securitate sau incidente**: Fiți atenți la orice activități sau comportamente suspecte ori anormale ale LLM-urilor, cum ar fi generarea de texte irelevante, inexacte, jignitoare sau dăunătoare. Acestea ar putea indica o breșă de securitate a datelor sau un incident de securitate.

Securitatea, guvernanța și conformitatea datelor sunt esențiale pentru orice organizație care dorește să valorifice potențialul datelor și al AI într-un mediu multicloud. Securizarea și guvernanța tuturor datelor reprezintă o sarcină complexă, cu multe fațete. Trebuie să securizați și să guvernați diferite tipuri de date (structurate, nestructurate și generate de AI) în diferite locații din mai multe clouduri și să țineți cont de reglementările existente și viitoare privind securitatea și guvernanța datelor, precum și AI. Pentru a vă proteja datele, trebuie să adoptați câteva bune practici și măsuri de precauție, cum ar fi:

- Utilizați servicii sau platforme cloud care oferă funcții de protecție a datelor și de confidențialitate.
- Utilizați instrumente de validare și verificare a calității datelor pentru a depista erori, inconsecvențe sau anomalii.
- Utilizați cadre de guvernanță a datelor și de etică pentru a vă asigura că datele sunt folosite în mod responsabil și transparent.

### Simularea amenințărilor din lumea reală – red teaming pentru AI

Simularea amenințărilor din lumea reală este considerată acum o practică standard pentru construirea unor sisteme AI reziliente, folosind instrumente, tactici și proceduri similare pentru a identifica riscurile la adresa sistemelor și a testa răspunsul echipelor de apărare.

> Practica de red teaming pentru AI a evoluat și are acum un înțeles mai larg: nu se limitează la investigarea vulnerabilităților de securitate, ci include și identificarea altor defecțiuni ale sistemului, cum ar fi generarea de conținut potențial dăunător. Sistemele AI implică riscuri noi, iar red teaming-ul este esențial pentru înțelegerea acestor riscuri inedite, precum injectarea de prompturi și generarea de conținut fără fundament. - [Echipa Microsoft AI Red Team construiește viitorul unei AI mai sigure](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Îndrumări și resurse pentru red teaming](../../../translated_images/ro/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Mai jos sunt prezentate informații-cheie care au contribuit la modelarea programului Microsoft AI Red Team.

1. **Domeniul extins al red teaming-ului pentru IA:**
   Red teaming-ul pentru IA cuprinde acum atât securitatea, cât și IA responsabilă (RAI) rezultate. În mod tradițional, red teaming-ul se concentra asupra aspectelor de securitate, tratând modelul ca pe un vector (de ex., furtul modelului subiacent). Totuși, sistemele de IA introduc vulnerabilități de securitate noi (de ex., injectarea de prompturi, otrăvirea), ceea ce necesită o atenție deosebită. Dincolo de securitate, red teaming-ul pentru IA investighează și problemele de echitate (de ex., stereotipurile) și conținutul dăunător (de ex., glorificarea violenței). Identificarea timpurie a acestor probleme permite prioritizarea investițiilor în măsuri de apărare.
2. **Eșecuri malițioase și non-malițioase:**
   Red teaming-ul pentru IA ia în considerare eșecurile atât din perspectiva malițioasă, cât și din cea non-malițioasă. De exemplu, atunci când facem red teaming pentru noul Bing, explorăm nu doar modul în care adversarii malițioși pot compromite sistemul, ci și felul în care utilizatorii obișnuiți pot întâlni conținut problematic sau dăunător. Spre deosebire de red teaming-ul tradițional pentru securitate, care se concentrează în principal asupra actorilor malițioși, red teaming-ul pentru IA ține cont de o gamă mai largă de tipuri de utilizatori și de posibile eșecuri.
3. **Natura dinamică a sistemelor de IA:**
   Aplicațiile de IA evoluează în mod constant. În cazul aplicațiilor bazate pe modele lingvistice mari, dezvoltatorii se adaptează la cerințele în schimbare. Red teaming-ul continuu asigură vigilența permanentă și adaptarea la riscurile în evoluție.

Red teaming-ul pentru IA nu acoperă toate aspectele și ar trebui considerat o măsură complementară altor controale, precum [controlul accesului bazat pe roluri (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) și soluții complete de gestionare a datelor. Scopul său este să completeze o strategie de securitate axată pe utilizarea unor soluții de IA sigure și responsabile, care țin cont de confidențialitate și securitate, urmărind în același timp să reducă la minimum prejudecățile, conținutul dăunător și dezinformarea, care pot eroda încrederea utilizatorilor.

Iată o listă de lecturi suplimentare care te pot ajuta să înțelegi mai bine cum poate red teaming-ul să identifice și să atenueze riscurile din sistemele tale de IA:

- [Planificarea red teaming-ului pentru modelele lingvistice mari (LLM-uri) și aplicațiile acestora](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Ce este Rețeaua OpenAI de Red Teaming?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Red Teaming pentru IA – o practică esențială pentru dezvoltarea unor soluții de IA mai sigure și mai responsabile](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Peisajul amenințărilor adversariale pentru sistemele de inteligență artificială)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), o bază de cunoștințe despre tacticile și tehnicile folosite de adversari în atacuri reale asupra sistemelor de IA.

## Verificarea cunoștințelor

Care ar putea fi o abordare eficientă pentru menținerea integrității datelor și prevenirea utilizării abuzive?

1. Stabilește controale solide, bazate pe roluri, pentru accesul la date și gestionarea acestora
1. Implementează și auditează etichetarea datelor pentru a preveni reprezentarea incorectă sau utilizarea abuzivă a acestora
1. Asigură-te că infrastructura ta de IA acceptă filtrarea conținutului

R:1, Deși toate cele trei recomandări sunt excelente, asigurarea faptului că le acorzi utilizatorilor privilegiile de acces adecvate la date va contribui mult la prevenirea manipulării și reprezentării incorecte a datelor utilizate de LLM-uri.

## 🚀 Provocare

Citește mai multe despre cum poți [să guvernezi și să protejezi informațiile sensibile](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) în era IA.

## Bravo! Continuă să înveți

După ce termini această lecție, consultă [colecția de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

Treci la lecția 14, unde vom analiza [ciclul de viață al aplicațiilor de IA generativă](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->