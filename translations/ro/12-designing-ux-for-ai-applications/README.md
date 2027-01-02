# Proiectarea experienței utilizatorului pentru aplicații AI

[![Proiectarea experienței utilizatorului pentru aplicații AI](../../../translated_images/ro/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Experiența utilizatorului este un aspect foarte important al dezvoltării aplicațiilor. Utilizatorii trebuie să poată folosi aplicația eficient pentru a îndeplini sarcini. Eficiența este un lucru, dar trebuie și să proiectați aplicații care să poată fi folosite de toată lumea, pentru a le face _accesibile_. Acest capitol se va concentra asupra acestui aspect, astfel încât, sperăm, să ajungeți să proiectați o aplicație pe care oamenii o pot și doresc să o folosească.

## Introducere

Experiența utilizatorului este modul în care un utilizator interacționează cu un anumit produs sau serviciu și îl folosește, fie că este vorba despre un sistem, un instrument sau un design. În dezvoltarea aplicațiilor de inteligență artificială, dezvoltatorii se concentrează nu numai pe asigurarea unei experiențe eficiente pentru utilizatori, ci și pe respectarea principiilor etice. În această lecție, vom aborda modul de creare a aplicațiilor de inteligență artificială (IA) care răspund nevoilor utilizatorilor.

Lecția va aborda următoarele subiecte:

- Introducere în experiența utilizatorului și înțelegerea nevoilor acestuia
- Proiectarea aplicațiilor AI pentru încredere și transparență
- Proiectarea aplicațiilor AI pentru colaborare și feedback

## Obiective de învățare

După parcurgerea acestei lecții, veți putea:

- Să înțelegeți cum se creează aplicații AI care răspund nevoilor utilizatorilor.
- Să proiectați aplicații AI care promovează încrederea și colaborarea.

### Cunoștințe necesare

Acordați-vă puțin timp pentru a citi mai multe despre [experiența utilizatorului și gândirea de design.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Introducere în experiența utilizatorului și înțelegerea nevoilor acestuia

În startup-ul nostru educațional fictiv, avem doi utilizatori principali: profesori și elevi. Fiecare dintre aceștia are nevoi specifice. Designul centrat pe utilizator îi acordă acestuia prioritate, asigurându-se că produsele sunt relevante și utile pentru persoanele cărora le sunt destinate.

Aplicația ar trebui să fie **utilă, fiabilă, accesibilă și plăcută** pentru a oferi o experiență bună utilizatorului.

### Ușurință în utilizare

A fi utilă înseamnă că aplicația oferă funcționalități potrivite scopului pentru care a fost concepută, cum ar fi automatizarea procesului de notare sau generarea de cartonașe pentru recapitulare. O aplicație care automatizează procesul de notare ar trebui să poată acorda în mod precis și eficient note lucrărilor elevilor, pe baza unor criterii prestabilite. În mod similar, o aplicație care generează cartonașe pentru recapitulare ar trebui să poată crea întrebări relevante și variate pe baza datelor sale.

### Fiabilitate

A fi fiabilă înseamnă că aplicația își poate îndeplini sarcina în mod consecvent și fără erori. Totuși, inteligența artificială, la fel ca oamenii, nu este perfectă și poate face greșeli. Aplicațiile se pot confrunta cu erori sau situații neașteptate care necesită intervenția sau corectarea de către o persoană. Cum gestionați erorile? În ultima secțiune a acestei lecții, vom aborda modul în care sistemele și aplicațiile AI sunt proiectate pentru colaborare și feedback.

### Accesibilitate

A fi accesibilă înseamnă să extindă experiența utilizatorului la persoane cu diverse abilități, inclusiv la cele cu dizabilități, asigurându-se că nimeni nu este exclus. Respectarea îndrumărilor și principiilor de accesibilitate face ca soluțiile AI să fie mai incluzive, mai ușor de folosit și mai utile pentru toți utilizatorii.

### Plăcută

A fi plăcută înseamnă că aplicația este agreabilă de folosit. O experiență atractivă pentru utilizator poate avea un impact pozitiv asupra acestuia, încurajându-l să revină la aplicație și sporind veniturile afacerii.

![imagine care ilustrează aspecte de luat în considerare pentru UX în AI](../../../translated_images/ro/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Nu orice provocare poate fi rezolvată cu ajutorul AI. AI vă îmbunătățește experiența utilizatorului, fie prin automatizarea sarcinilor manuale, fie prin personalizarea experiențelor utilizatorilor.

## Proiectarea aplicațiilor AI pentru încredere și transparență

Construirea încrederii este esențială în proiectarea aplicațiilor AI. Încrederea îi oferă utilizatorului siguranța că aplicația va duce treaba la bun sfârșit, va furniza rezultate consecvente, iar rezultatele vor corespunde nevoilor sale. Un risc în acest domeniu este lipsa de încredere sau încrederea excesivă. Lipsa de încredere apare atunci când un utilizator are puțină sau deloc încredere într-un sistem AI, ceea ce îl determină să respingă aplicația. Încrederea excesivă apare atunci când un utilizator supraestimează capacitățile unui sistem AI și ajunge să aibă prea multă încredere în acesta. De exemplu, într-un sistem automatizat de notare, încrederea excesivă ar putea face ca profesorul să nu mai verifice unele lucrări pentru a se asigura că sistemul de notare funcționează corect. Acest lucru ar putea duce la note incorecte sau nedrepte pentru elevi ori la ratarea unor oportunități de feedback și îmbunătățire.

Două modalități de a pune încrederea în centrul procesului de proiectare sunt explicabilitatea și controlul.

### Explicabilitate

Atunci când AI contribuie la luarea unor decizii, de exemplu la transmiterea cunoștințelor generațiilor viitoare, este esențial ca profesorii și părinții să înțeleagă cum sunt luate deciziile de către AI. Aceasta este explicabilitatea: înțelegerea modului în care aplicațiile AI iau decizii. Proiectarea în vederea explicabilității presupune adăugarea unor detalii care arată cum a ajuns AI la rezultat. Publicul trebuie să știe că rezultatul este generat de AI, nu de o persoană. De exemplu, în loc să spuneți „Începeți acum să discutați cu tutorele”, spuneți „Folosiți tutorele AI, care se adaptează nevoilor dvs. și vă ajută să învățați în ritmul propriu.”

![o pagină de destinație a unei aplicații, cu o ilustrație clară a explicabilității în aplicațiile AI](../../../translated_images/ro/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Un alt exemplu este modul în care AI folosește datele utilizatorilor și datele personale. De exemplu, un utilizator cu profilul de elev poate avea anumite restricții asociate profilului său. Este posibil ca AI să nu poată dezvălui răspunsurile la întrebări, dar îl poate ajuta pe utilizator să se gândească la modul în care poate rezolva o problemă.

![AI răspunde la întrebări în funcție de profilul utilizatorului](../../../translated_images/ro/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Un ultim aspect esențial al explicabilității este simplificarea explicațiilor. Este posibil ca elevii și profesorii să nu fie experți în AI; prin urmare, explicațiile despre ceea ce poate sau nu poate face aplicația ar trebui să fie simple și ușor de înțeles.

![explicații simplificate despre capacitățile AI](../../../translated_images/ro/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Control

AI generativă creează o colaborare între AI și utilizator; de exemplu, utilizatorul poate modifica prompturile pentru a obține rezultate diferite. În plus, după generarea unui rezultat, utilizatorii ar trebui să îl poată modifica, pentru a avea un sentiment de control. De exemplu, când folosiți Microsoft Copilot (cunoscut anterior ca Bing Chat), vă puteți adapta promptul în funcție de format, ton și lungime. În plus, puteți aduce modificări rezultatului și îl puteți ajusta, așa cum se arată mai jos:

![rezultatele căutării Bing cu opțiuni de modificare a promptului și a rezultatului](../../../translated_images/ro/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

O altă funcție din Microsoft Copilot care îi permite utilizatorului să controleze aplicația este posibilitatea de a accepta sau refuza utilizarea datelor de către AI. Într-o aplicație școlară, un elev ar putea dori să folosească atât propriile notițe, cât și resursele profesorilor ca material pentru recapitulare.

![rezultatele căutării Bing cu opțiuni de modificare a promptului și a rezultatului](../../../translated_images/ro/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Atunci când proiectați aplicații AI, este esențial să fiți intenționați, pentru a vă asigura că utilizatorii nu ajung să aibă încredere excesivă și așteptări nerealiste de la capacitățile aplicației. O modalitate de a face acest lucru este să creați un pas suplimentar între prompturi și rezultate. Reamintiți-i utilizatorului că interacționează cu AI, nu cu o altă persoană

## Proiectarea aplicațiilor AI pentru colaborare și feedback

După cum am menționat anterior, AI generativă creează o colaborare între utilizator și AI. În majoritatea interacțiunilor, utilizatorul introduce un prompt, iar AI generează un rezultat. Ce se întâmplă dacă rezultatul este incorect? Cum gestionează aplicația erorile atunci când apar? Dă vina pe utilizator sau își ia timp să explice eroarea?

Aplicațiile AI ar trebui concepute astfel încât să poată primi și oferi feedback. Acest lucru nu numai că ajută la îmbunătățirea sistemului AI, ci și consolidează încrederea utilizatorilor. Procesul de proiectare ar trebui să includă o buclă de feedback; de exemplu, utilizatorii pot indica simplu dacă le place sau nu rezultatul, printr-un deget ridicat sau coborât.

O altă modalitate de a gestiona această situație este să comunicați clar capacitățile și limitele sistemului. Atunci când un utilizator face o solicitare care depășește capacitățile AI, ar trebui să existe și o modalitate de a gestiona situația, așa cum se arată mai jos.

![Oferirea de feedback și gestionarea erorilor](../../../translated_images/ro/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Erorile de sistem sunt frecvente în aplicațiile în care utilizatorul poate avea nevoie de ajutor cu informații din afara domeniului acoperit de AI sau în care aplicația poate limita numărul de întrebări/sau subiecte pentru care un utilizator poate genera rezumate. De exemplu, este posibil ca o aplicație AI antrenată cu date despre un număr limitat de subiecte, precum istoria și matematica, să nu poată răspunde la întrebări despre geografie. Pentru a remedia această situație, sistemul AI poate răspunde astfel: „Ne pare rău, produsul nostru a fost antrenat cu date din următoarele domenii: .... Nu pot răspunde la întrebarea adresată.”

Aplicațiile AI nu sunt perfecte și, prin urmare, vor face greșeli. Atunci când vă proiectați aplicațiile, ar trebui să vă asigurați că le permiteți utilizatorilor să ofere feedback și să gestionați erorile într-un mod simplu și ușor de explicat.

## Temă

Alegeți oricare dintre aplicațiile AI pe care le-ați creat până acum și luați în considerare implementarea următoarelor măsuri:

- **Plăcere în utilizare:** Gândiți-vă cum puteți face aplicația mai plăcută. Adăugați explicații peste tot? Încurajați utilizatorul să exploreze? Cum formulați mesajele de eroare?

- **Ușurință în utilizare:** Dezvoltarea unei aplicații web. Asigurați-vă că aplicația poate fi navigată atât cu mouse-ul, cât și cu tastatura.

- **Încredere și transparență:** Nu aveți încredere deplină în AI și în rezultatele sale; gândiți-vă cum ați putea implica o persoană în proces, pentru a verifica rezultatul. De asemenea, luați în considerare și implementați alte modalități de a obține încredere și transparență.

- **Control:** Oferiți-i utilizatorului control asupra datelor pe care le furnizează aplicației. Implementați o modalitate prin care utilizatorul poate accepta sau refuza colectarea datelor în aplicația AI.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Continuați să învățați!

După ce parcurgeți această lecție, consultați [colecția de materiale de învățare despre AI generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre AI generativă!

Treceți la lecția 13, unde vom analiza cum să [securizați aplicațiile AI](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->