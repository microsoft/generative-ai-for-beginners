# Introducere în IA generativă și modelele lingvistice mari

[![Introducere în IA generativă și modelele lingvistice mari](../../../translated_images/ro/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

IA generativă este inteligența artificială capabilă să genereze text, imagini și alte tipuri de conținut. Ceea ce o face o tehnologie fantastică este faptul că democratizează IA: oricine o poate folosi cu ajutorul unui simplu prompt text, o propoziție scrisă în limbaj natural. Nu este nevoie să învățați un limbaj precum Java sau SQL pentru a realiza ceva util; tot ce trebuie să faceți este să folosiți propriul limbaj, să spuneți ce doriți, iar un model de IA vă va oferi o sugestie. Aplicațiile și impactul acestei tehnologii sunt considerabile: puteți scrie sau înțelege rapoarte, crea aplicații și multe altele, totul în câteva secunde.

În acest program de învățare, vom explora modul în care startupul nostru valorifică IA generativă pentru a debloca noi posibilități în domeniul educației și felul în care abordăm provocările inevitabile asociate implicațiilor sociale ale aplicării sale și limitărilor tehnologice.

## Introducere

În această lecție vom aborda:

- Introducere în scenariul de afaceri: ideea și misiunea startupului nostru.
- IA generativă și modul în care am ajuns la peisajul tehnologic actual.
- Modul de funcționare internă a unui model lingvistic mare.
- Principalele capabilități și cazuri practice de utilizare a modelelor lingvistice mari.

## Obiective de învățare

După finalizarea acestei lecții, veți înțelege:

- Ce este IA generativă și cum funcționează modelele lingvistice mari.
- Cum puteți valorifica modelele lingvistice mari pentru diferite cazuri de utilizare, cu accent pe scenariile din domeniul educației.

## Scenariu: startupul nostru din domeniul educației

Inteligența artificială generativă (IA) reprezintă apogeul tehnologiei IA, împingând limitele a ceea ce cândva părea imposibil. Modelele de IA generativă au diverse capabilități și aplicații, dar în cadrul acestui program vom explora felul în care revoluționează educația prin intermediul unui startup fictiv. Ne vom referi la acest startup ca la _startupul nostru_. Startupul nostru activează în domeniul educației și are misiunea ambițioasă de a

> _îmbunătăți accesibilitatea în procesul de învățare la nivel global, asigurând acces echitabil la educație și oferind experiențe de învățare personalizate fiecărui cursant, în funcție de nevoile sale_.

Echipa startupului nostru știe că nu va putea atinge acest obiectiv fără să valorifice unul dintre cele mai puternice instrumente ale timpurilor moderne – modelele lingvistice mari (MLM-uri).

Se preconizează că IA generativă va revoluționa modul în care învățăm și predăm astăzi: elevii vor avea la dispoziție profesori virtuali 24 de ore din 24, care le vor oferi cantități vaste de informații și exemple, iar profesorii vor putea valorifica instrumente inovatoare pentru a-și evalua elevii și a le oferi feedback.

![Cinci tineri elevi privesc un monitor - imagine generată cu DALLE2](../../../translated_images/ro/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Pentru început, să definim câteva concepte și terminologii de bază pe care le vom folosi pe parcursul acestui program de învățare.

## Cum am ajuns la IA generativă?

În ciuda _agitației_ extraordinare create recent de anunțarea modelelor de IA generativă, această tehnologie se dezvoltă de zeci de ani, primele eforturi de cercetare datând din anii ’60. Acum am ajuns într-un punct în care IA are capacități cognitive umane, precum conversația, așa cum se poate vedea, de exemplu, în cazul [OpenAI ChatGPT](https://openai.com/chatgpt) sau [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), care folosește tot un model GPT pentru funcția sa de căutare conversațională pe web.

Să ne întoarcem puțin în timp: primele prototipuri de IA erau chatboturi cu răspunsuri predefinite, care se bazau pe o bază de cunoștințe extrasă de la un grup de experți și reprezentată într-un computer. Răspunsurile din baza de cunoștințe erau declanșate de cuvintele-cheie care apăreau în textul introdus.
Cu toate acestea, în curând a devenit clar că o astfel de abordare, bazată pe chatboturi cu răspunsuri predefinite, nu era ușor de extins.

### O abordare statistică a IA: învățarea automată

Un moment de cotitură a avut loc în anii ’90, odată cu aplicarea unei abordări statistice în analiza textului. Aceasta a dus la dezvoltarea unor noi algoritmi – cunoscuți drept algoritmi de învățare automată – capabili să învețe tipare din date fără a fi programați explicit. Această abordare le permite mașinilor să simuleze înțelegerea limbajului uman: un model statistic este antrenat pe perechi de texte și etichete, permițându-i să clasifice texte de intrare necunoscute folosind o etichetă predefinită care reprezintă intenția mesajului.

### Rețele neuronale și asistenți virtuali moderni

În ultimii ani, evoluția tehnologică a componentelor hardware, capabile să gestioneze cantități mai mari de date și calcule mai complexe, a stimulat cercetarea în domeniul IA, ducând la dezvoltarea unor algoritmi avansați de învățare automată, cunoscuți drept rețele neuronale sau algoritmi de învățare profundă.

Rețelele neuronale (și, în special, rețelele neuronale recurente – RNN-uri) au îmbunătățit semnificativ procesarea limbajului natural, permițând reprezentarea mai fidelă a sensului textului și luarea în considerare a contextului unui cuvânt dintr-o propoziție.

Aceasta este tehnologia care a stat la baza asistenților virtuali apăruți în primul deceniu al noului secol, foarte pricepuți la interpretarea limbajului uman, identificarea unei nevoi și efectuarea unei acțiuni pentru a o satisface – de exemplu, oferind un răspuns predefinit sau apelând la un serviciu terț.

### IA generativă în prezent

Așa am ajuns la IA generativă din zilele noastre, care poate fi considerată o subcategorie a învățării profunde.

![IA, ML, DL și IA generativă](../../../translated_images/ro/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

După zeci de ani de cercetare în domeniul IA, o nouă arhitectură de model – numită _Transformer_ – a depășit limitele RNN-urilor, fiind capabilă să primească drept intrare secvențe de text mult mai lungi. Transformer-ele se bazează pe mecanismul de atenție, care permite modelului să acorde ponderi diferite intrărilor primite, „acordând mai multă atenție” acolo unde se concentrează informațiile cele mai relevante, indiferent de ordinea acestora în secvența de text.

Majoritatea modelelor recente de IA generativă – cunoscute și sub denumirea de modele lingvistice mari (MLM-uri), deoarece lucrează cu intrări și ieșiri textuale – se bazează într-adevăr pe această arhitectură. Interesant la aceste modele – antrenate pe o cantitate uriașă de date fără etichete, din surse diverse precum cărți, articole și site-uri web – este faptul că pot fi adaptate la o mare varietate de sarcini și pot genera texte corecte gramatical, care dau impresia de creativitate. Așadar, nu numai că au sporit considerabil capacitatea unei mașini de a „înțelege” un text de intrare, dar i-au permis și să genereze un răspuns original în limbaj uman.

## Cum funcționează modelele lingvistice mari?

În capitolul următor vom explora diferite tipuri de modele de IA generativă, dar deocamdată să vedem cum funcționează modelele lingvistice mari, concentrându-ne asupra modelelor GPT de la OpenAI (Transformer generativ pre-antrenat) modele.

- **Tokenizatorul: transformarea textului în numere**: Modelele lingvistice mari primesc un text ca intrare și generează un text ca ieșire. Fiind însă modele statistice, funcționează mult mai bine cu numere decât cu secvențe de text. De aceea, fiecare intrare este procesată de un tokenizator înainte de a fi folosită de modelul de bază. Un token este o porțiune de text – formată dintr-un număr variabil de caractere –, astfel că sarcina principală a tokenizatorului este să împartă intrarea într-o matrice de tokenuri. Apoi, fiecare token este asociat unui indice de token, adică reprezentarea numerică întreagă a porțiunii de text originale.

![Exemplu de tokenizare](../../../translated_images/ro/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Prezicerea tokenurilor de ieșire**: Având n tokenuri ca intrare (unde valoarea maximă pentru n diferă de la un model la altul), modelul poate prezice un token ca ieșire. Acest token este apoi adăugat la intrarea următoarei iterații, într-un proces de extindere treptată a ferestrei de context, ceea ce oferă o experiență mai bună utilizatorului, care primește câte o (sau mai multe) propoziție drept răspuns. Așa se explică de ce, dacă ați folosit vreodată ChatGPT, poate ați observat că uneori pare să se oprească la mijlocul unei propoziții.

- **Procesul de selecție și distribuția probabilităților**: Tokenul de ieșire este ales de model în funcție de probabilitatea ca acesta să apară după secvența de text curentă. Modelul prezice o distribuție a probabilităților pentru toate „următoarele tokenuri” posibile, calculată pe baza antrenării sale. Totuși, nu este ales întotdeauna tokenul cu cea mai mare probabilitate din distribuția rezultată. Alegerea include un anumit grad de aleatoriu, astfel încât modelul se comportă nedeterminist – nu obținem exact aceeași ieșire pentru aceeași intrare. Acest grad de aleatoriu este introdus pentru a simula procesul de gândire creativă și poate fi reglat folosind un parametru al modelului numit temperatură.

## Cum poate startupul nostru să valorifice modelele lingvistice mari?

Acum că înțelegem mai bine modul de funcționare internă a unui model lingvistic mare, să vedem câteva exemple practice ale celor mai obișnuite sarcini pe care le poate îndeplini destul de bine, având în vedere scenariul nostru de afaceri.
Am spus că principala capabilitate a unui model lingvistic mare este _generarea unui text de la zero, pornind de la o intrare textuală scrisă în limbaj natural_.

Dar ce fel de intrare și ieșire textuală?
Intrarea unui model lingvistic mare este cunoscută drept prompt, iar ieșirea drept completare, termen care se referă la mecanismul prin care modelul generează următorul token pentru a completa intrarea curentă. Vom analiza în detaliu ce este un prompt și cum îl puteți concepe pentru a obține maximum de la modelul nostru. Deocamdată, să spunem doar că un prompt poate include:

- O **instrucțiune** care specifică tipul de ieșire pe care îl așteptăm de la model. Uneori, instrucțiunea poate include exemple sau date suplimentare.

  1. Rezumarea unui articol, a unei cărți, a recenziilor despre produse și nu numai, precum și extragerea de informații relevante din date nestructurate.
    
    ![Exemplu de rezumare](../../../translated_images/ro/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Generarea de idei creative și conceperea unui articol, eseu, proiect și nu numai.
      
     ![Exemplu de scriere creativă](../../../translated_images/ro/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- O **întrebare**, adresată sub forma unei conversații cu un agent.
  
  ![Exemplu de conversație](../../../translated_images/ro/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- O porțiune de **text de completat**, care implică o solicitare de ajutor la redactare.
  
  ![Exemplu de completare a textului](../../../translated_images/ro/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- O porțiune de **cod** însoțită de o solicitare de explicare și documentare a acestuia sau un comentariu prin care se cere generarea unei bucăți de cod ce îndeplinește o anumită sarcină.
  
  ![Exemplu de programare](../../../translated_images/ro/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Exemplele de mai sus sunt destul de simple și nu urmăresc să demonstreze în mod exhaustiv capabilitățile modelelor lingvistice mari. Ele au rolul de a arăta potențialul utilizării IA generative, în special, dar nu exclusiv, în contexte educaționale.

De asemenea, rezultatele unui model de IA generativă nu sunt perfecte, iar uneori creativitatea modelului poate avea efecte nedorite, producând un text pe care utilizatorul îl poate interpreta drept o denaturare a realității sau care poate fi ofensator. IA generativă nu este inteligentă – cel puțin nu în sensul mai cuprinzător al inteligenței, care include raționamentul critic și creativ sau inteligența emoțională; nu este deterministă și nu este de încredere, deoarece informațiile inventate, precum referințe, conținuturi și afirmații eronate, pot fi amestecate cu informații corecte și prezentate într-un mod convingător și sigur pe sine. În lecțiile următoare vom aborda toate aceste limitări și vom vedea ce putem face pentru a le atenua.

## Temă

Tema voastră este să vă documentați mai mult despre [IA generativă](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) și să încercați să identificați un domeniu în care ați introduce astăzi IA generativă, dar unde aceasta nu este încă folosită. Cu ce ar fi diferit impactul față de metoda „tradițională”? Ați putea face ceva ce înainte nu era posibil sau ați putea lucra mai repede? Scrieți un rezumat de 300 de cuvinte despre cum ar arăta startupul vostru ideal bazat pe IA și includeți titluri precum „Problema”, „Cum aș folosi IA”, „Impactul” și, opțional, un plan de afaceri.

Dacă ați făcut această temă, s-ar putea să fiți chiar pregătiți să candidați la incubatorul Microsoft, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) unde oferim credite pentru Azure și OpenAI, mentorat și multe altele. Aflați mai multe!

## Verificarea cunoștințelor

Ce afirmație despre modelele lingvistice mari este adevărată?

1. Primiți exact același răspuns de fiecare dată.
1. Face totul perfect: adună numere foarte bine, generează cod funcțional etc.
1. Răspunsul poate varia chiar dacă folosiți același prompt. Modelul este, de asemenea, foarte bun la generarea unei prime versiuni, fie că este vorba despre text, fie despre cod. Dar trebuie să îmbunătățiți rezultatele.

R: 3. Un MLM este nedeterminist, iar răspunsul variază; cu toate acestea, puteți controla variația prin setarea temperaturii. De asemenea, nu ar trebui să vă așteptați ca modelul să facă totul perfect: rolul său este să preia cea mai mare parte a muncii, ceea ce înseamnă adesea că obțineți o primă încercare bună, pe care trebuie să o îmbunătățiți treptat.

## Felicitări pentru munca depusă! Continuați parcursul

După ce terminați această lecție, consultați [colecția de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

Treceți la lecția 2, unde vom vedea cum să [explorăm și să comparăm diferite tipuri de MLM-uri](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->