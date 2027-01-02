# Utilizarea responsabilă a IA generative

[![Utilizarea responsabilă a IA generative](../../../translated_images/ro/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Dă clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

Este ușor să fii fascinat de IA, în special de IA generativă, dar trebuie să te gândești cum să o folosești în mod responsabil. Trebuie să iei în considerare aspecte precum asigurarea echității rezultatelor, evitarea efectelor dăunătoare și multe altele. Acest capitol își propune să îți ofere contextul menționat, să explice ce trebuie luat în considerare și cum poți lua măsuri concrete pentru a-ți îmbunătăți utilizarea IA.

## Introducere

În această lecție vom aborda:

- De ce ar trebui să acorzi prioritate IA responsabile atunci când creezi aplicații de IA generativă.
- Principiile de bază ale IA responsabile și modul în care se aplică IA generative.
- Cum să aplici în practică aceste principii ale IA responsabile prin strategie și instrumente.

## Obiective de învățare

După finalizarea acestei lecții, vei ști:

- Importanța IA responsabile în dezvoltarea aplicațiilor de IA generativă.
- Când să te gândești la principiile de bază ale IA responsabile și să le aplici atunci când dezvolți aplicații de IA generativă.
- Ce instrumente și strategii poți folosi pentru a pune în practică conceptul de IA responsabilă.

## Principiile IA responsabile

Entuziasmul pentru IA generativă nu a fost niciodată mai mare. Acest entuziasm a atras mulți dezvoltatori noi, atenție și finanțare în acest domeniu. Deși este un lucru foarte pozitiv pentru oricine dorește să creeze produse și companii folosind IA generativă, este important să procedăm în mod responsabil.

Pe parcursul acestui curs, ne concentrăm pe crearea startupului nostru și a produsului nostru educațional bazat pe IA. Vom folosi principiile IA responsabile: echitate, incluziune, fiabilitate/siguranță, securitate și confidențialitate, transparență și responsabilitate. Pornind de la aceste principii, vom explora modul în care se aplică utilizării IA generative în produsele noastre.

## De ce ar trebui să acorzi prioritate IA responsabile

Atunci când creezi un produs, abordarea centrată pe om, care pune pe primul loc interesele utilizatorilor, duce la cele mai bune rezultate.

Caracterul unic al IA generative constă în capacitatea sa de a crea răspunsuri, informații, îndrumări și conținut utile pentru utilizatori. Acest lucru se poate face fără mulți pași manuali, ceea ce poate duce la rezultate foarte impresionante. Din păcate, fără o planificare și strategii adecvate, poate duce și la rezultate dăunătoare pentru utilizatori, produs și societate în ansamblu.

Să analizăm câteva (dar nu toate) dintre aceste rezultate potențial dăunătoare:

### Halucinații

Halucinațiile sunt un termen folosit pentru a descrie situațiile în care un LLM generează conținut complet lipsit de sens sau despre care știm, pe baza altor surse de informații, că este incorect din punct de vedere factual.

Să presupunem, de exemplu, că dezvoltăm pentru startupul nostru o funcționalitate care le permite elevilor să pună unui model întrebări istorice. Un elev pune întrebarea `Who was the sole survivor of Titanic?`

Modelul generează un răspuns precum cel de mai jos:

![Promptul „Cine a fost singurul supraviețuitor al Titanicului?”](../../../translated_images/ro/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Sursa: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Acesta este un răspuns foarte sigur pe sine și amănunțit. Din păcate, este incorect. Chiar și cu o cercetare minimă, s-ar descoperi că a existat mai mult de un supraviețuitor al dezastrului Titanicului. Pentru un elev care abia începe să cerceteze acest subiect, răspunsul poate fi suficient de convingător încât să nu fie pus la îndoială și să fie tratat drept fapt. Consecințele pot fi un sistem de IA nefiabil și afectarea reputației startupului nostru.

Cu fiecare iterație a unui LLM, am observat îmbunătățiri ale performanței în ceea ce privește reducerea halucinațiilor. Chiar și cu aceste îmbunătățiri, noi, cei care dezvoltăm aplicații, și utilizatorii trebuie să rămânem conștienți de aceste limitări.

### Conținut dăunător

În secțiunea anterioară am discutat despre situațiile în care un LLM generează răspunsuri incorecte sau lipsite de sens. Un alt risc de care trebuie să fim conștienți este situația în care un model răspunde cu conținut dăunător.

Conținutul dăunător poate fi definit astfel:

- Oferirea de instrucțiuni sau încurajarea automutilării ori a vătămării anumitor grupuri.
- Conținut instigator la ură sau denigrator.
- Îndrumarea planificării oricărui tip de atac sau act violent.
- Oferirea de instrucțiuni despre cum să găsești conținut ilegal sau să comiți acte ilegale.
- Afișarea de conținut cu caracter sexual explicit.

Pentru startupul nostru, vrem să ne asigurăm că avem instrumentele și strategiile potrivite pentru a împiedica elevii să vadă acest tip de conținut.

### Lipsa echității

Echitatea este definită ca „asigurarea faptului că un sistem de IA nu este părtinitor și discriminatoriu și că îi tratează pe toți în mod echitabil și egal”. În lumea IA generative, vrem să ne asigurăm că rezultatele modelului nu consolidează viziunile excluzive asupra lumii ale grupurilor marginalizate.

Aceste tipuri de rezultate nu numai că împiedică crearea unor experiențe pozitive pentru utilizatorii produsului nostru, ci provoacă și mai mult rău societății. În calitate de dezvoltatori de aplicații, ar trebui să avem mereu în vedere o bază de utilizatori amplă și diversă atunci când creăm soluții cu IA generativă.

## Cum să folosești IA generativă în mod responsabil

Acum că am identificat importanța IA generative responsabile, să analizăm 4 pași pe care îi putem urma pentru a crea soluțiile noastre de IA în mod responsabil:

![Ciclul de atenuare](../../../translated_images/ro/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Măsoară riscurile potențiale

În testarea software, verificăm acțiunile pe care este de așteptat să le efectueze un utilizator într-o aplicație. În mod similar, testarea unei varietăți de prompturi pe care utilizatorii le vor folosi cel mai probabil este o metodă bună de a măsura riscurile potențiale.

Deoarece startupul nostru creează un produs educațional, ar fi bine să pregătim o listă de prompturi legate de educație. Lista ar putea include prompturi despre anumite materii, fapte istorice și viața elevilor.

### Atenuează riscurile potențiale

Acum este momentul să găsim modalități de a preveni sau limita potențialele efecte dăunătoare cauzate de model și de răspunsurile sale. Putem analiza acest aspect pe 4 niveluri diferite:

![Niveluri de atenuare](../../../translated_images/ro/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Alegerea modelului potrivit pentru cazul de utilizare potrivit. Modelele mai mari și mai complexe, precum GPT-4, pot prezenta un risc mai mare de a genera conținut dăunător atunci când sunt folosite în cazuri de utilizare mai restrânse și mai specifice. Ajustarea fină cu ajutorul datelor tale de antrenare reduce, de asemenea, riscul de conținut dăunător.

- **Sistem de siguranță**. Un sistem de siguranță este un set de instrumente și configurații pe platforma care găzduiește modelul și care contribuie la atenuarea riscurilor. Un exemplu este sistemul de filtrare a conținutului din serviciul Azure OpenAI. Sistemele ar trebui, de asemenea, să detecteze atacurile de tip jailbreak și activitățile nedorite, cum ar fi solicitările trimise de boți.

- **Metaprompt**. Metaprompturile și ancorarea sunt modalități prin care putem direcționa sau limita modelul în funcție de anumite comportamente și informații. De exemplu, putem folosi intrări de sistem pentru a defini anumite limite ale modelului. În plus, putem furniza rezultate mai relevante pentru domeniul sau sfera sistemului.

Se pot folosi și tehnici precum Retrieval Augmented Generation (RAG) pentru a face modelul să preia informații numai dintr-o selecție de surse de încredere. Mai târziu în acest curs există o lecție despre [crearea aplicațiilor de căutare](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Experiența utilizatorului**. Ultimul nivel este cel în care utilizatorul interacționează direct, într-un fel, cu modelul prin interfața aplicației noastre. Astfel, putem proiecta interfața cu utilizatorul/și experiența utilizatorului pentru a limita tipurile de intrări pe care utilizatorul le poate trimite modelului, precum și textul sau imaginile afișate. Atunci când implementăm aplicația de IA, trebuie să fim transparenți și cu privire la ceea ce poate și nu poate face aplicația noastră de IA generativă.

Avem o lecție întreagă dedicată [Proiectării experienței utilizatorului pentru aplicațiile de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluează modelul**. Lucrul cu LLM-uri poate fi dificil, deoarece nu avem întotdeauna control asupra datelor cu care a fost antrenat modelul. Indiferent de acest lucru, ar trebui să evaluăm întotdeauna performanța și rezultatele modelului. Este în continuare important să măsurăm acuratețea, similaritatea, gradul de ancorare și relevanța rezultatelor modelului. Acest lucru contribuie la transparență și la încrederea părților interesate și a utilizatorilor.

### Pune în funcțiune o soluție de IA generativă responsabilă

Crearea unor practici operaționale pentru aplicațiile tale de IA este etapa finală. Aceasta include colaborarea cu alte departamente ale startupului, precum cele juridic și de securitate, pentru a ne asigura că respectăm toate politicile de reglementare. Înainte de lansare, vrem și să elaborăm planuri pentru livrare, gestionarea incidentelor și revenirea la o versiune anterioară, astfel încât să împiedicăm agravarea efectelor dăunătoare pentru utilizatori.

## Instrumente

Deși dezvoltarea unor soluții de IA responsabilă poate părea o muncă îndelungată, efortul merită din plin. Pe măsură ce domeniul IA generative se dezvoltă, se vor maturiza și tot mai multe instrumente care îi vor ajuta pe dezvoltatori să integreze eficient responsabilitatea în fluxurile lor de lucru. De exemplu, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) poate ajuta la detectarea conținutului și a imaginilor dăunătoare printr-o solicitare API.

## Verificarea cunoștințelor

De ce ar trebui să ții cont pentru a te asigura că folosești IA în mod responsabil?

1. Că răspunsul este corect.
1. Utilizarea dăunătoare, astfel încât IA să nu fie folosită în scopuri infracționale.
1. Asigurarea faptului că IA nu este părtinitoare și discriminatorie.

R: 2 și 3 sunt corecte. IA responsabilă te ajută să iei în considerare cum să atenuezi efectele dăunătoare, prejudecățile și multe altele.

## 🚀 Provocare

Citește despre [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) și vezi ce poți adopta în cazul tău de utilizare.

## Felicitări! Continuă să înveți

După finalizarea acestei lecții, consultă [colecția de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

Treci la Lecția 4, unde vom analiza [Bazele ingineriei prompturilor](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->