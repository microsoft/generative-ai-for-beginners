# Crearea de aplicații AI low-code

[![Crearea de aplicații AI low-code](../../../translated_images/ro/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Dați clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

## Introducere

Acum că am învățat cum să creăm aplicații care generează imagini, să discutăm despre low-code. Inteligența artificială generativă poate fi folosită în diverse domenii, inclusiv în low-code, dar ce înseamnă low-code și cum putem adăuga AI în acest domeniu?

Crearea de aplicații și soluții a devenit mai ușoară atât pentru dezvoltatorii tradiționali, cât și pentru persoanele fără experiență în dezvoltare, datorită platformelor de dezvoltare low-code. Aceste platforme vă permit să creați aplicații și soluții cu puțin cod sau chiar fără cod. Acest lucru este posibil prin oferirea unui mediu vizual de dezvoltare, în care puteți să glisați și să fixați componente pentru a crea aplicații și soluții. Astfel, puteți crea aplicații și soluții mai rapid și cu mai puține resurse. În această lecție, vom aprofunda utilizarea low-code și îmbunătățirea dezvoltării low-code cu AI, folosind Power Platform.

Power Platform le oferă organizațiilor oportunitatea de a-și ajuta echipele să-și creeze propriile soluții într-un mediu intuitiv low-code sau no-code. Acest mediu simplifică procesul de creare a soluțiilor. Cu Power Platform, soluțiile pot fi create în zile sau săptămâni, în loc de luni sau ani. Power Platform este alcătuită din cinci produse-cheie: Power Apps, Power Automate, Power BI, Power Pages și Copilot Studio.

Această lecție abordează:

- Introducere în AI generativă în Power Platform
- Introducere în Copilot și utilizarea acestuia
- Utilizarea AI generative pentru a crea aplicații și fluxuri în Power Platform
- Înțelegerea modelelor AI din Power Platform cu AI Builder
- Crearea de agenți inteligenți cu Microsoft Copilot Studio

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Înțelegeți cum funcționează Copilot în Power Platform.

- Creați o aplicație de urmărire a temelor elevilor pentru startup-ul nostru din domeniul educației.

- Creați un flux de procesare a facturilor care folosește AI pentru a extrage informații din facturi.

- Aplicați cele mai bune practici atunci când utilizați modelul AI Create Text with GPT.

- Înțelegeți ce este Microsoft Copilot Studio și cum să creați agenți inteligenți cu acesta.

Instrumentele și tehnologiile pe care le veți folosi în această lecție sunt:

- **Power Apps**, pentru aplicația de urmărire a temelor elevilor, care oferă un mediu de dezvoltare low-code pentru crearea de aplicații de urmărire, gestionare și interacțiune cu datele.

- **Dataverse**, pentru stocarea datelor aplicației de urmărire a temelor elevilor. Dataverse oferă o platformă de date low-code pentru stocarea datelor aplicației.

- **Power Automate**, pentru fluxul de procesare a facturilor, oferind un mediu de dezvoltare low-code pentru crearea fluxurilor de lucru care automatizează procesul de procesare a facturilor.

- **AI Builder**, pentru modelul AI de procesare a facturilor, în care veți folosi modele AI predefinite pentru a procesa facturile startup-ului nostru.

## AI generativă în Power Platform

Îmbunătățirea dezvoltării low-code și a aplicațiilor cu ajutorul AI generative este un domeniu-cheie de interes pentru Power Platform. Scopul este de a permite tuturor să creeze aplicații, site-uri și tablouri de bord bazate pe AI și să automatizeze procese cu ajutorul AI, _fără a necesita cunoștințe de știința datelor_. Acest obiectiv este atins prin integrarea AI generative în experiența de dezvoltare low-code din Power Platform, sub forma Copilot și AI Builder.

### Cum funcționează?

Copilot este un asistent AI care vă permite să creați soluții Power Platform descriind cerințele în mai mulți pași conversaționali, folosind limbaj natural. De exemplu, îi puteți cere asistentului AI să precizeze ce câmpuri va folosi aplicația, iar acesta va crea atât aplicația, cât și modelul de date aferent. Sau puteți specifica modul de configurare a unui flux în Power Automate.

Puteți folosi funcționalitățile bazate pe Copilot în ecranele aplicației, pentru a le permite utilizatorilor să descopere informații utile prin conversații interactive.

AI Builder este o funcționalitate AI low-code disponibilă în Power Platform, care vă permite să folosiți modele AI pentru automatizarea proceselor și anticiparea rezultatelor. Cu AI Builder, puteți integra AI în aplicațiile și fluxurile care se conectează la datele din Dataverse sau din diverse surse de date cloud, precum SharePoint, OneDrive sau Azure.

Copilot este disponibil în toate produsele Power Platform: Power Apps, Power Automate, Power BI, Power Pages și Copilot Studio (denumit anterior Power Virtual Agents). AI Builder este disponibil în Power Apps și Power Automate. În această lecție, ne vom concentra asupra utilizării Copilot și AI Builder în Power Apps și Power Automate pentru a crea o soluție pentru startup-ul nostru din domeniul educației.

### Copilot în Power Apps

Ca parte a Power Platform, Power Apps oferă un mediu de dezvoltare low-code pentru crearea de aplicații de urmărire, gestionare și interacțiune cu datele. Este o suită de servicii pentru dezvoltarea aplicațiilor, cu o platformă de date scalabilă și posibilitatea de conectare la servicii cloud și la date locale. Power Apps vă permite să creați aplicații care rulează în browsere, pe tablete și pe telefoane și care pot fi partajate cu colegii. Power Apps le facilitează utilizatorilor dezvoltarea de aplicații printr-o interfață simplă, astfel încât orice utilizator dintr-o companie sau dezvoltator profesionist să poată crea aplicații personalizate. Experiența de dezvoltare a aplicațiilor este, de asemenea, îmbunătățită cu AI generativă prin Copilot.

Funcționalitatea de asistent AI Copilot din Power Apps vă permite să descrieți tipul de aplicație de care aveți nevoie și informațiile pe care doriți să le urmărească, colecteze sau afișeze. Apoi, Copilot generează o aplicație Canvas adaptabilă, pe baza descrierii dvs. Ulterior, puteți personaliza aplicația în funcție de nevoile dvs. AI Copilot generează și sugerează, de asemenea, un tabel Dataverse cu câmpurile necesare pentru stocarea datelor pe care doriți să le urmăriți, precum și câteva date eșantion. Mai târziu, în această lecție, vom vedea ce este Dataverse și cum îl puteți folosi în Power Apps. Apoi, puteți personaliza tabelul în funcție de nevoile dvs. folosind funcționalitatea de asistent AI Copilot, prin pași conversaționali. Această funcționalitate este disponibilă direct pe ecranul de pornire Power Apps.

### Copilot în Power Automate

Ca parte a Power Platform, Power Automate le permite utilizatorilor să creeze fluxuri de lucru automatizate între aplicații și servicii. Acesta ajută la automatizarea proceselor de afaceri repetitive, precum comunicarea, colectarea datelor și aprobarea deciziilor. Interfața simplă le permite utilizatorilor cu orice nivel de competență tehnică, (de la începători la dezvoltatori cu experiență) să automatizeze sarcinile de lucru. Experiența de dezvoltare a fluxurilor de lucru este, de asemenea, îmbunătățită cu AI generativă prin Copilot.

Funcționalitatea de asistent AI Copilot din Power Automate vă permite să descrieți tipul de flux de care aveți nevoie și acțiunile pe care doriți să le efectueze. Apoi, Copilot generează un flux pe baza descrierii dvs. Ulterior, puteți personaliza fluxul în funcție de nevoile dvs. AI Copilot generează și sugerează, de asemenea, acțiunile necesare pentru a efectua sarcina pe care doriți să o automatizați. Mai târziu, în această lecție, vom vedea ce sunt fluxurile și cum le puteți folosi în Power Automate. Apoi, puteți personaliza acțiunile în funcție de nevoile dvs. folosind funcționalitatea de asistent AI Copilot, prin pași conversaționali. Această funcționalitate este disponibilă direct pe ecranul de pornire Power Automate.

## Crearea de agenți inteligenți cu Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (denumit anterior Power Virtual Agents) este componenta low-code din Power Platform pentru crearea de **agenți AI** — copiloți conversaționali care pot răspunde la întrebări, efectua acțiuni și automatiza sarcini în numele utilizatorilor dvs. La fel ca în restul Power Platform, acești agenți sunt creați într-un mediu vizual, bazat în primul rând pe limbaj natural: descrieți ce doriți să facă agentul, iar Copilot Studio vă ajută să-i configurați instrucțiunile, cunoștințele și acțiunile.

Pentru startup-ul nostru din domeniul educației, ați putea crea un agent care răspunde la întrebările elevilor despre cursuri, verifică termenele-limită pentru teme și chiar îi trimite un e-mail unui instructor — toate acestea fără a scrie cod.

Iată câteva dintre cele mai recente funcționalități care fac Copilot Studio puternic:

- **Răspunsuri generative bazate pe cunoștințele dvs.**. În loc să redactați manual fiecare conversație, puteți conecta **surse de cunoștințe** — site-uri web publice, SharePoint, OneDrive, Dataverse, fișiere încărcate sau date de întreprindere prin conectori — iar agentul generează răspunsuri fundamentate pe acestea.

- **Orchestrare generativă**. În loc să se bazeze pe expresii declanșatoare rigide, agentul folosește AI pentru a înțelege o solicitare și a decide dinamic ce cunoștințe, subiecte și acțiuni să combine pentru a o îndeplini, inclusiv prin înlănțuirea mai multor pași.

- **Acțiuni și conectori**. Agenții pot *face* lucruri, nu doar să converseze. Puteți oferi unui agent acțiuni susținute de peste 1.500 de conectori Power Platform predefiniți, fluxuri Power Automate, API-uri REST personalizate, solicitări sau servere **Model Context Protocol (MCP)** .

- **Agenți autonomi**. Agenții nu se limitează la răspunsuri într-o fereastră de chat. Puteți crea **agenți autonomi** care sunt declanșați de evenimente — cum ar fi primirea unui e-mail nou, crearea unei înregistrări noi în Dataverse sau încărcarea unui fișier — și apoi acționează în fundal pentru a finaliza o sarcină.

- **Orchestrarea mai multor agenți**. Agenții pot apela alți agenți. Un agent Copilot Studio poate transfera o solicitare către alți agenți sau poate fi extins cu ajutorul acestora, inclusiv al agenților publicați în Microsoft 365 Copilot și al celor creați în Microsoft Foundry.

- **Alegerea modelului**. Pe lângă modelele încorporate, puteți aduce modele din catalogul de modele Microsoft Foundry pentru a adapta modul în care agentul raționează și răspunde.

- **Publicare oriunde**. După creare, un agent poate fi publicat pe mai multe canale — Microsoft Teams, Microsoft 365 Copilot, un site web sau o aplicație personalizată și altele — securitatea, autentificarea și analiza fiind gestionate prin experiența de administrare Power Platform.

Puteți începe să vă creați primul agent accesând [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) și puteți afla mai multe din [documentația Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Temă: Gestionarea temelor elevilor și a facturilor startup-ului nostru cu ajutorul Copilot

Startup-ul nostru oferă cursuri online elevilor. Acesta a crescut rapid și acum întâmpină dificultăți în a face față cererii pentru cursurile sale. Startup-ul v-a angajat în calitate de dezvoltator Power Platform pentru a-l ajuta să creeze o soluție low-code care să-i permită să gestioneze temele elevilor și facturile. Soluția ar trebui să-i ajute să urmărească și să gestioneze temele elevilor prin intermediul unei aplicații și să automatizeze procesarea facturilor printr-un flux de lucru. Vi s-a cerut să folosiți AI generativă pentru a dezvolta soluția.

Când începeți să folosiți Copilot, puteți utiliza [biblioteca de solicitări Copilot pentru Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) pentru a începe cu solicitările. Această bibliotecă conține o listă de solicitări pe care le puteți folosi pentru a crea aplicații și fluxuri cu Copilot. De asemenea, puteți folosi solicitările din bibliotecă pentru a vedea cum să vă descrieți cerințele către Copilot.

### Creați o aplicație de urmărire a temelor elevilor pentru startup-ul nostru

Cadrele didactice din startup-ul nostru au întâmpinat dificultăți în urmărirea temelor elevilor. Au folosit o foaie de calcul pentru a urmări temele, dar acest lucru a devenit dificil de gestionat odată cu creșterea numărului de elevi. V-au cerut să creați o aplicație care să-i ajute să urmărească și să gestioneze temele elevilor. Aplicația ar trebui să le permită să adauge teme noi, să vizualizeze temele, să le actualizeze și să le șteargă. De asemenea, aplicația ar trebui să le permită cadrelor didactice și elevilor să vadă temele care au fost evaluate și pe cele care nu au fost evaluate.

Veți crea aplicația folosind Copilot în Power Apps, urmând pașii de mai jos:

1. Accesați [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) ecranul de pornire.

1. Folosiți zona de text de pe ecranul de pornire pentru a descrie aplicația pe care doriți să o creați. De exemplu, **_Vreau să creez o aplicație pentru urmărirea și gestionarea temelor elevilor_**. Faceți clic pe butonul **Trimiteți** pentru a trimite solicitarea către AI Copilot.

![Descrieți aplicația pe care doriți să o creați](../../../translated_images/ro/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot va sugera un tabel Dataverse cu câmpurile necesare pentru stocarea datelor pe care doriți să le urmăriți, precum și câteva date eșantion. Apoi, puteți personaliza tabelul în funcție de nevoile dvs. folosind funcționalitatea de asistent AI Copilot, prin pași conversaționali.

   > **Important**: Dataverse este platforma de date care stă la baza Power Platform. Este o platformă de date low-code pentru stocarea datelor aplicației. Este un serviciu complet gestionat, care stochează în siguranță date în Microsoft Cloud și este furnizat în mediul dvs. Power Platform. Include funcționalități integrate de guvernanță a datelor, precum clasificarea datelor, proveniența datelor, controlul granular al accesului și altele. Puteți afla mai multe despre Dataverse [aici](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Câmpuri sugerate pentru noul tabel](../../../translated_images/ro/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Cadrele didactice doresc să le trimită e-mailuri elevilor care și-au predat temele, pentru a-i ține la curent cu progresul acestora. Puteți folosi Copilot pentru a adăuga un câmp nou în tabel, în care să stocați adresa de e-mail a elevului. De exemplu, puteți folosi următoarea solicitare pentru a adăuga un câmp nou în tabel: **_Vreau să adaug o coloană pentru a stoca adresa de e-mail a elevului_**. Faceți clic pe butonul **Trimiteți** pentru a trimite solicitarea către AI Copilot.

![Adăugarea unui câmp nou](../../../translated_images/ro/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot va genera un câmp nou, pe care îl puteți personaliza apoi în funcție de nevoile dvs.

1. După ce ați terminat cu tabelul, faceți clic pe butonul **Creați aplicația** pentru a crea aplicația.

1. AI Copilot va genera o aplicație Canvas adaptabilă, pe baza descrierii dvs. Apoi, puteți personaliza aplicația în funcție de nevoile dvs.

1. Pentru ca cadrele didactice să le poată trimite e-mailuri elevilor, puteți folosi Copilot pentru a adăuga un ecran nou în aplicație. De exemplu, puteți folosi următoarea solicitare pentru a adăuga un ecran nou în aplicație: **_Vreau să adaug un ecran pentru a trimite e-mailuri elevilor_**. Faceți clic pe butonul **Trimiteți** pentru a trimite solicitarea către AI Copilot.

![Adăugarea unui ecran nou folosind o instrucțiune de tip solicitare](../../../translated_images/ro/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot va genera un ecran nou, pe care îl puteți personaliza apoi în funcție de nevoile dvs.

1. După ce ai terminat de lucrat cu aplicația, fă clic pe **Salvare** pentru a salva aplicația.

1. Pentru a partaja aplicația cu cadrele didactice, fă clic pe **Partajare** apoi fă clic din nou pe butonul **Partajare** . Apoi poți partaja aplicația cu cadrele didactice introducând adresele lor de e-mail.

> **Tema ta**: Aplicația pe care tocmai ai creat-o este un început bun, dar poate fi îmbunătățită. Cu funcția de e-mail, cadrele didactice pot trimite e-mailuri elevilor doar manual, fiind nevoite să le introducă adresele de e-mail. Poți folosi Copilot pentru a crea o automatizare care să le permită cadrelor didactice să trimită automat e-mailuri elevilor atunci când aceștia își predau temele? Indiciu: cu solicitarea potrivită, poți folosi Copilot în Power Automate pentru a crea această automatizare.

### Creează un tabel cu informațiile despre facturi pentru startupul nostru

Echipa financiară a startupului nostru întâmpină dificultăți în urmărirea facturilor. A folosit o foaie de calcul pentru a urmări facturile, dar gestionarea acesteia a devenit dificilă pe măsură ce a crescut numărul de facturi. Membrii echipei ți-au cerut să creezi un tabel care să îi ajute să stocheze, să urmărească și să gestioneze informațiile despre facturile primite. Tabelul ar trebui folosit pentru a crea o automatizare care să extragă toate informațiile despre facturi și să le stocheze în tabel. De asemenea, tabelul ar trebui să permită echipei financiare să vadă care facturi au fost plătite și care nu.

Power Platform are o platformă de date subiacentă numită Dataverse, care îți permite să stochezi datele pentru aplicațiile și soluțiile tale. Dataverse oferă o platformă de date cu puțin cod pentru stocarea datelor aplicației. Este un serviciu gestionat integral care stochează în siguranță datele în Microsoft Cloud și este furnizat în mediul tău Power Platform. Include funcții integrate de guvernanță a datelor, precum clasificarea datelor, proveniența datelor, controlul accesului granular și altele. Poți afla mai multe [despre Dataverse aici](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

De ce ar trebui să folosim Dataverse pentru startupul nostru? Tabelele standard și personalizate din Dataverse oferă o opțiune de stocare sigură, în cloud, pentru datele tale. Tabelele îți permit să stochezi diferite tipuri de date, la fel cum ai putea folosi mai multe foi de lucru într-un singur registru de lucru Excel. Poți folosi tabelele pentru a stoca date specifice organizației sau nevoilor de afaceri. Printre beneficiile pe care startupul nostru le va obține folosind Dataverse se numără:

- **Ușor de gestionat**: Atât metadatele, cât și datele sunt stocate în cloud, așa că nu trebuie să îți faci griji cu privire la detaliile modului în care sunt stocate sau gestionate. Te poți concentra pe crearea aplicațiilor și soluțiilor tale.

- **Sigur**: Dataverse oferă o opțiune de stocare sigură, în cloud, pentru datele tale. Poți controla cine are acces la datele din tabele și cum le poate accesa, folosind securitatea bazată pe roluri.

- **Metadate bogate**: Tipurile de date și relațiile sunt folosite direct în Power Apps

- **Logică și validare**: Poți folosi reguli de business, câmpuri calculate și reguli de validare pentru a aplica logica de business și a menține acuratețea datelor.

Acum că știi ce este Dataverse și de ce ar trebui să îl folosești, hai să vedem cum poți folosi Copilot pentru a crea un tabel în Dataverse care să răspundă cerințelor echipei noastre financiare.

> **Notă** : Vei folosi acest tabel în secțiunea următoare pentru a crea o automatizare care să extragă toate informațiile despre facturi și să le stocheze în tabel.

Pentru a crea un tabel în Dataverse folosind Copilot, urmează pașii de mai jos:

1. Accesează ecranul de pornire [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. În bara de navigare din stânga, selectează **Tabele** apoi fă clic pe **Descrie tabelul nou**.

![Selectează un tabel nou](../../../translated_images/ro/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. În ecranul **Descrie tabelul nou** , folosește zona de text pentru a descrie tabelul pe care vrei să îl creezi. De exemplu, **_Vreau să creez un tabel pentru stocarea informațiilor despre facturi_**. Fă clic pe butonul **Trimite** pentru a trimite solicitarea către Copilot AI.

![Descrie tabelul](../../../translated_images/ro/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI va sugera un tabel Dataverse cu câmpurile necesare pentru stocarea datelor pe care vrei să le urmărești și cu câteva date de exemplu. Apoi poți personaliza tabelul în funcție de nevoile tale, folosind funcția de asistent Copilot AI prin conversație.

![Tabel Dataverse sugerat](../../../translated_images/ro/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Echipa financiară dorește să trimită un e-mail furnizorului pentru a-l informa despre starea actuală a facturii. Poți folosi Copilot pentru a adăuga un câmp nou în tabel, în care să stochezi adresa de e-mail a furnizorului. De exemplu, poți folosi următoarea solicitare pentru a adăuga un câmp nou în tabel: **_Vreau să adaug o coloană pentru stocarea adresei de e-mail a furnizorului_**. Fă clic pe butonul **Trimite** pentru a trimite solicitarea către Copilot AI.

1. Copilot AI va genera un câmp nou, pe care îl poți personaliza apoi în funcție de nevoile tale.

1. După ce ai terminat de lucrat la tabel, fă clic pe butonul **Creează** pentru a crea tabelul.

## Modele AI în Power Platform cu AI Builder

AI Builder este o funcționalitate AI cu puțin cod, disponibilă în Power Platform, care îți permite să folosești modele AI pentru a automatiza procese și a anticipa rezultate. Cu AI Builder poți adăuga funcții AI în aplicațiile și fluxurile tale care se conectează la datele din Dataverse sau la diverse surse de date din cloud, precum SharePoint, OneDrive sau Azure.

## Modele AI predefinite și modele AI personalizate

AI Builder oferă două tipuri de modele AI: modele AI predefinite și modele AI personalizate. Modelele AI predefinite sunt modele AI gata de utilizare, antrenate de Microsoft și disponibile în Power Platform. Acestea te ajută să adaugi inteligență aplicațiilor și fluxurilor tale fără să fie nevoie să colectezi date și apoi să creezi, să antrenezi și să publici propriile modele. Poți folosi aceste modele pentru a automatiza procese și a anticipa rezultate.

Printre modelele AI predefinite disponibile în Power Platform se numără:

- **Extragerea expresiilor-cheie**: Acest model extrage expresiile-cheie din text.
- **Detectarea limbii**: Acest model detectează limba unui text.
- **Analiza sentimentului**: Acest model detectează sentimente pozitive, negative, neutre sau mixte în text.
- **Cititor de cărți de vizită**: Acest model extrage informații de pe cărțile de vizită.
- **Recunoașterea textului**: Acest model extrage textul din imagini.
- **Detectarea obiectelor**: Acest model detectează și extrage obiecte din imagini.
- **Procesarea documentelor**: Acest model extrage informații din formulare.
- **Procesarea facturilor**: Acest model extrage informații din facturi.

Cu modelele AI personalizate, poți aduce propriul model în AI Builder, astfel încât acesta să funcționeze ca orice model personalizat AI Builder, permițându-ți să îl antrenezi cu propriile date. Poți folosi aceste modele pentru a automatiza procese și a anticipa rezultate atât în Power Apps, cât și în Power Automate. Există limitări atunci când folosești propriul model. Citește mai multe despre aceste [limitări](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![Modele AI Builder](../../../translated_images/ro/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Temă #2 - Creează un flux de procesare a facturilor pentru startupul nostru

Echipa financiară întâmpină dificultăți în procesarea facturilor. A folosit o foaie de calcul pentru a urmări facturile, dar gestionarea acesteia a devenit dificilă pe măsură ce a crescut numărul de facturi. Membrii echipei ți-au cerut să creezi un flux de lucru care să îi ajute să proceseze facturile cu ajutorul inteligenței artificiale. Fluxul de lucru ar trebui să le permită să extragă informații din facturi și să le stocheze într-un tabel Dataverse. De asemenea, fluxul de lucru ar trebui să le permită să trimită echipei financiare un e-mail cu informațiile extrase.

Acum că știi ce este AI Builder și de ce ar trebui să îl folosești, hai să vedem cum poți utiliza modelul AI de procesare a facturilor din AI Builder, despre care am vorbit mai devreme, pentru a crea un flux de lucru care să ajute echipa financiară să proceseze facturile.

Pentru a crea un flux de lucru care să ajute echipa financiară să proceseze facturile folosind modelul AI de procesare a facturilor din AI Builder, urmează pașii de mai jos:

1. Accesează ecranul de pornire [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. Folosește zona de text de pe ecranul de pornire pentru a descrie fluxul de lucru pe care vrei să îl creezi. De exemplu, **_Procesează o factură când ajunge în căsuța mea poștală_**. Fă clic pe butonul **Trimite** pentru a trimite solicitarea către Copilot AI.

   ![Copilot Power Automate](../../../translated_images/ro/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. Copilot AI va sugera acțiunile necesare pentru a efectua sarcina pe care vrei să o automatizezi. Poți face clic pe butonul **Următorul** pentru a parcurge pașii următori.

4. În pasul următor, Power Automate îți va solicita să configurezi conexiunile necesare pentru flux. După ce ai terminat, fă clic pe butonul **Creează fluxul** pentru a crea fluxul.

5. Copilot AI va genera un flux, pe care îl poți personaliza apoi în funcție de nevoile tale.

6. Actualizează declanșatorul fluxului și setează câmpul **Folder** la folderul în care vor fi stocate facturile. De exemplu, poți seta folderul la **Inbox**. Fă clic pe **Afișează opțiunile avansate** și setează câmpul **Numai cu atașamente** la **Da**. Astfel, fluxul va rula numai când primește un e-mail cu atașament în folder.

7. Elimină din flux următoarele acțiuni: **HTML în text**, **Compunere**, **Compunere 2**, **Compunere 3** și **Compunere 4** deoarece nu le vei folosi.

8. Elimină acțiunea **Condiție** din flux, deoarece nu o vei folosi. Ar trebui să arate ca în captura de ecran următoare:

   ![Power Automate, eliminarea acțiunilor](../../../translated_images/ro/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Fă clic pe butonul **Adaugă o acțiune** și caută **Dataverse**. Selectează acțiunea **Adaugă un rând nou** .

10. În acțiunea **Extrage informații din facturi** , actualizează câmpul **Fișierul facturii** astfel încât să indice către **Conținutul atașamentului** din e-mail. Astfel, fluxul va extrage informații din atașamentul care conține factura.

11. Selectează **tabelul** pe care l-ai creat mai devreme. De exemplu, poți selecta tabelul **Informații despre facturi** . Alege conținutul dinamic din acțiunea anterioară pentru a completa următoarele câmpuri:

    - ID
    - Sumă
    - Dată
    - Nume
    - Stare – setează câmpul **Stare** la **În așteptare**.
    - E-mailul furnizorului – folosește conținutul dinamic **De la** din declanșatorul **Când sosește un e-mail nou** .

    ![Power Automate: adăugarea unui rând](../../../translated_images/ro/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. După ce ai terminat de lucrat la flux, fă clic pe butonul **Salvare** pentru a salva fluxul. Apoi poți testa fluxul trimițând un e-mail cu o factură în folderul specificat în declanșator.

> **Tema ta**: Fluxul pe care tocmai l-ai creat este un început bun. Acum trebuie să te gândești cum poți crea o automatizare care să permită echipei noastre financiare să trimită furnizorului un e-mail pentru a-l informa despre starea actuală a facturii. Indiciu: fluxul trebuie să ruleze atunci când se schimbă starea facturii.

## Folosește un model AI de generare a textului în Power Automate

Modelul AI Create Text with GPT din AI Builder îți permite să generezi text pe baza unei solicitări și este bazat pe serviciul Microsoft Azure OpenAI. Cu această funcționalitate, poți integra GPT (Generative Pre-Trained Transformer) în aplicațiile și fluxurile tale pentru a crea o varietate de fluxuri automatizate și aplicații informative.

Modelele GPT sunt antrenate pe cantități mari de date, ceea ce le permite să genereze text care seamănă mult cu limbajul uman atunci când primesc o solicitare. Atunci când sunt integrate în automatizarea fluxurilor de lucru, modelele AI precum GPT pot fi folosite pentru a eficientiza și automatiza o gamă largă de sarcini.

De exemplu, poți crea fluxuri care generează automat texte pentru diverse cazuri de utilizare, precum ciorne de e-mailuri, descrieri de produse și altele. De asemenea, poți folosi modelul pentru a genera text în diverse aplicații, precum chatboți și aplicații de servicii pentru clienți, care le permit agenților să răspundă eficient solicitărilor clienților.

![creează o solicitare](../../../translated_images/ro/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Pentru a afla cum să folosești acest model AI în Power Automate, parcurge modulul [Adaugă inteligență cu AI Builder și GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Felicitări! Continuă să înveți

După ce termini această lecție, consultă colecția noastră [Colecție de învățare despre inteligența artificială generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre inteligența artificială generativă!

Vrei să personalizezi Copilot și să profiți mai mult de el? Explorează [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — o colecție de instrucțiuni, agenți, competențe și configurații contribuite de comunitate, care te ajută să profiți la maximum de GitHub Copilot.

Accesează lecția 11, unde vom vedea cum să [integrezi inteligența artificială generativă cu Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->