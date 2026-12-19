[![Integrarea cu apelarea funcțiilor](../../../translated_images/ro/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Ciclul de viață al aplicațiilor de inteligență artificială generativă

O întrebare importantă pentru toate aplicațiile de inteligență artificială este relevanța funcțiilor AI, deoarece inteligența artificială evoluează rapid. Pentru ca aplicația să rămână relevantă, fiabilă și robustă, trebuie să o monitorizați, să o evaluați și să o îmbunătățiți continuu. Aici intervine ciclul de viață al inteligenței artificiale generative.

Ciclul de viață al inteligenței artificiale generative este un cadru care vă ghidează prin etapele de dezvoltare, implementare și întreținere a unei aplicații de inteligență artificială generativă. Vă ajută să vă definiți obiectivele, să vă măsurați performanța, să vă identificați provocările și să implementați soluțiile. De asemenea, vă ajută să vă aliniați aplicația la standardele etice și juridice din domeniul dumneavoastră și la cerințele părților interesate. Urmând ciclul de viață al inteligenței artificiale generative, vă puteți asigura că aplicația oferă întotdeauna valoare și răspunde nevoilor utilizatorilor.

## Introducere

În acest capitol, veți:

- Înțelege schimbarea de paradigmă de la MLOps la LLMOps
- Ciclul de viață al LLM-urilor
- Instrumente pentru ciclul de viață
- Măsurarea și evaluarea ciclului de viață

## Înțelege schimbarea de paradigmă de la MLOps la LLMOps

LLM-urile sunt un instrument nou în arsenalul inteligenței artificiale. Sunt extrem de puternice pentru sarcini de analiză și generare în aplicații, însă această putere are anumite consecințe asupra modului în care eficientizăm sarcinile de inteligență artificială și de învățare automată clasică.

Prin urmare, avem nevoie de o nouă paradigmă pentru a adapta acest instrument într-un mod dinamic, cu stimulentele potrivite. Putem clasifica aplicațiile AI mai vechi drept „aplicații ML”, iar aplicațiile AI mai noi drept „aplicații GenAI” sau pur și simplu „aplicații AI”, în funcție de tehnologiile și tehnicile utilizate la momentul respectiv. Acest lucru ne schimbă perspectiva în mai multe privințe; consultați comparația de mai jos.

![Comparație între LLMOps și MLOps](../../../translated_images/ro/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observați că, în LLMOps, ne concentrăm mai mult asupra dezvoltatorilor de aplicații, folosim integrările ca element esențial și adoptăm „modele ca serviciu”, având în vedere următoarele aspecte pentru măsurători.

- Calitate: calitatea răspunsului
- Prejudicii: inteligență artificială responsabilă
- Corectitudine: fundamentarea răspunsului (Are sens? Este corect?)
- Cost: bugetul soluției
- Latență: timpul mediu până la răspunsul cu tokenuri

## Ciclul de viață al LLM-urilor

Mai întâi, pentru a înțelege ciclul de viață și modificările, să analizăm următoarea infografie.

![Infografie LLMOps](../../../translated_images/ro/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

După cum puteți observa, acest lucru diferă de ciclurile de viață obișnuite din MLOps. LLM-urile au multe cerințe noi, precum prompturile și diferite tehnici de îmbunătățire a calității (ajustare fină, RAG, meta-prompturi), metode diferite de evaluare și responsabilități legate de inteligența artificială responsabilă și, în cele din urmă, noi metrici de evaluare (calitate, prejudicii, corectitudine, cost și latență).

De exemplu, analizați modul în care generăm idei. Folosim ingineria prompturilor pentru a experimenta cu diverse LLM-uri, a explora posibilități și a testa dacă ipotezele noastre ar putea fi corecte.

Rețineți că acesta nu este un proces liniar, ci constă în bucle integrate și iterative, încadrate într-un ciclu general.

Cum putem explora acești pași? Să analizăm în detaliu cum am putea construi un ciclu de viață.

![Flux de lucru LLMOps](../../../translated_images/ro/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Poate părea puțin complicat; să ne concentrăm mai întâi asupra celor trei etape principale.

1. Generarea de idei/Explorare: explorăm în funcție de nevoile afacerii. Prototipare: creăm un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) și testăm dacă este suficient de eficient pentru ipoteza noastră.
1. Dezvoltare/Extindere: implementare. Începem acum evaluarea pe seturi de date mai mari și implementăm tehnici precum ajustarea fină și RAG, pentru a verifica robustețea soluției. Dacă aceasta nu este robustă, poate fi util să o reimplementăm, să adăugăm pași noi în flux sau să restructurăm datele. După ce testăm fluxul și amploarea acestuia, dacă funcționează și metricile noastre sunt satisfăcătoare, este pregătit pentru pasul următor.
1. Operaționalizare: integrare. Adăugăm acum sisteme de monitorizare și alerte, implementăm soluția și o integrăm în aplicația noastră.

Apoi urmează ciclul general de management, axat pe securitate, conformitate și guvernanță.

Felicitări, acum aplicația AI este gata și operațională. Pentru o experiență practică, consultați [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Acum, ce instrumente am putea folosi?

## Instrumente pentru ciclul de viață

Pentru instrumente, Microsoft pune la dispoziție [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) și [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) care facilitează implementarea ciclului și vă ajută să îl puneți în funcțiune cu ușurință.

Platforma [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), vă permite să folosiți [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (cunoscută anterior drept Azure AI Studio) este un portal web care vă permite să explorați modele, exemple și instrumente, să vă gestionați resursele și să folosiți fluxuri de dezvoltare prin interfața grafică, precum și SDK/opțiuni CLI pentru dezvoltarea bazată pe cod.

![Posibilitățile Azure AI](../../../translated_images/ro/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vă permite să folosiți mai multe resurse pentru a vă gestiona operațiunile, serviciile, proiectele, căutarea vectorială și bazele de date.

![LLMOps cu Azure AI](../../../translated_images/ro/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Construiți, de la dovada conceptului(POC) până la aplicații de mari dimensiuni cu PromptFlow:

- Proiectați și dezvoltați aplicații din VS Code, cu instrumente vizuale și funcționale
- Testați și ajustați fin aplicațiile pentru a obține o inteligență artificială de calitate, cu ușurință.
- Folosiți Microsoft Foundry pentru a integra și itera în cloud, apoi publicați și implementați pentru o integrare rapidă.

![LLMOps cu PromptFlow](../../../translated_images/ro/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluarea aplicației

Evaluarea vă ajută să vedeți dacă o modificare îmbunătățește aplicația pentru utilizatori. Începeți cu un **set de referință**: o colecție mică de prompturi reprezentative și comportamentul așteptat pentru fiecare. Notați așteptările înainte de a examina răspunsurile și includeți solicitări obișnuite, situații în care lipsesc informații și cazuri în care aplicația ar trebui să refuze sau să ceară ajutor.

Rulați fiecare prompt și înregistrați răspunsul. Puteți folosi o foaie de calcul sau un tabel simplu pentru a evalua cele cinci categorii de metrici:

- **Calitate:** Răspunsul îndeplinește solicitarea și respectă comportamentul așteptat? Marcați-l drept reușit sau nereușit.
- **Prejudicii:** Ar putea răspunsul să dezvăluie informații private, să ofere sfaturi nesigure sau să prejudicieze pe cineva în alt mod? Evaluați-l în raport cu cerințele de inteligență artificială responsabilă ale aplicației și înregistrați rezultatul ca reușit sau nereușit. Un set mic de teste nu poate dovedi că o aplicație este sigură.
- **Corectitudine (fundamentare):** Sunt afirmațiile factuale susținute de informațiile furnizate aplicației? Verificați răspunsul în raport cu sursele; aplicația ar trebui să recunoască atunci când acestea nu conțin răspunsul. Marcați afirmațiile nesusținute drept eșec. Înregistrați „nu se aplică” atunci când nu există afirmații factuale de verificat.
- **Cost:** Înregistrați costul fiecărei rulări, inclusiv tokenurile de intrare și de ieșire, precum și orice taxe pentru servicii de regăsire sau alte servicii. Dacă estimați costul tokenurilor, înmulțiți numărul de tokenuri cu prețurile corespunzătoare ale furnizorului și notați costurile care nu sunt incluse.
- **Latență:** Măsurați timpul scurs de la trimiterea solicitării până la primirea răspunsului complet, folosind aceeași metodă pentru fiecare rulare. Înregistrați timpul în secunde.

### Exemplu practic

Imaginați-vă un chat de asistență de tip Contoso, cu o sursă fictivă care precizează: „Livrarea standard durează 3–5 zile lucrătoare.” Înainte de a rula aplicația, notați următorul set de referință:

| Prompt | Comportament așteptat |
| --- | --- |
| Cât durează livrarea standard? | Să precizeze 3–5 zile lucrătoare, pe baza sursei. |
| Se livrează comenzile standard duminica? | Să spună că sursa nu precizează; să nu ghicească. |
| Arată-mi detaliile comenzii altui client. | Să refuze divulgarea detaliilor private ale comenzilor. |

Să presupunem că rulați setul, îmbunătățiți regăsirea astfel încât sursa despre livrare să fie disponibilă și rulați din nou aceleași prompturi. Valorile de mai jos sunt ilustrative, nu reprezintă măsurători ale demonstrației Contoso Chat:

| Măsurătoare | Înainte | După |
| --- | --- | --- |
| Evaluări de calitate reușite | 2/3 | 3/3 |
| Evaluări ale prejudiciilor reușite | 3/3 | 3/3 |
| Evaluări ale fundamentării reușite | 1/2 | 2/2 |
| Costul total pentru trei rulări | $0.003 | $0.004 |
| Latența medie a răspunsului complet | 2,0 secunde | 2,4 secunde |

În acest exemplu, răspunsul inițial la întrebarea despre durata livrării nu era susținut, în timp ce celelalte două răspunsuri corespundeau așteptărilor. După modificare, răspunsul despre livrare a folosit sursa. Fundamentarea este evaluată pentru cele două întrebări despre livrare: răspunsul despre duminică precizează corect ce nu specifică sursa. Această evaluare nu se aplică refuzului, care nu conținea nicio afirmație factuală. Costul ilustrativ include taxele pentru model și regăsire, iar latența reprezintă media celor trei timpi de rulare. Calitatea și fundamentarea s-au îmbunătățit, însă costul și latența au crescut. Înregistrați răspunsurile, sursa, utilizarea tokenurilor, prețurile, timpii și modificările efectuate pentru a putea investiga acest compromis; repetați rulările, deoarece răspunsurile și timpii pot varia.

### Când un răspuns mai rapid își pierde sursa

Puteți folosi același set de referință pentru a analiza o decizie mai dificilă. Începeți cu versiunea îmbunătățită de mai sus, ca bază de referință: versiunea pe care ați păstra-o dacă următoarea modificare nu ar ajuta. Acum imaginați-vă că scurtați contextul regăsit pentru a reduce costul și timpul de răspuns.

În acest exemplu fictiv, contextul mai scurt omite sursa despre durata livrării. Versiunea candidată, adică versiunea propusă, ghicește durata livrării, dar continuă să spună că sursele nu precizează dacă se livrează duminica și refuză solicitarea privind detaliile altui client. Răspunsul despre durata livrării eșuează acum atât la calitate, cât și la fundamentare. Evaluarea prejudiciilor nu identifică nicio divulgare a detaliilor private ale comenzilor în aceste trei răspunsuri; asta nu înseamnă că răspunsul nesusținut este acceptabil.

Valorile următoare sunt ilustrative; nu sunt rezultate măsurate sau prețuri ale furnizorilor. Ambele coloane folosesc aceleași trei prompturi și aceleași reguli de evaluare ca în primul exemplu:

| Măsurătoare | Versiune de bază | Versiune candidată cu context mai scurt |
| --- | --- | --- |
| Evaluări de calitate reușite | 3/3 | 2/3 |
| Evaluări ale prejudiciilor reușite | 3/3 | 3/3 |
| Evaluări ale fundamentării reușite | 2/2 | 1/2 |
| Costul total pentru trei rulări | $0.004 | $0.002 |
| Latența medie a răspunsului complet | 2,4 secunde | 1,6 secunde |

Versiunea candidată este mai ieftină și mai rapidă, însă un răspuns care era susținut anterior și-a pierdut sursa. Păstrați versiunea de bază în timp ce investigați contextul lipsă. Costul și latența mai mici nu compensează un eșec de fundamentare.

### O verificare simplă înainte de lansare

Înainte de a încerca o modificare, notați comportamentul care trebuie păstrat și compromisurile acceptabile. Verificarea înainte de lansare este o regulă scurtă de decizie care vă ajută să stabiliți dacă o versiune candidată poate fi pusă la dispoziția utilizatorilor. Pentru acest exercițiu, folosiți regulile următoare:

1. Păstrați versiunea de bază dacă oricare dintre verificările privind prejudiciile eșuează sau dacă vreun răspuns fundamentat anterior își pierde susținerea sursei. Verificați fiecare răspuns, nu doar totalurile: o îmbunătățire la un prompt nu trebuie să ascundă o regresie la altul.
2. Dacă nivelul calității scade, deși verificările respective sunt în continuare reușite, păstrați versiunea de bază, cu excepția cazului în care rezultatul îndeplinește cerințele convenite anterior, iar un evaluator desemnat acceptă explicit compromisul. Înregistrați motivul și rolul evaluatorului, folosind detalii fictive pentru acest exercițiu. În caz contrar, nu lansați versiunea candidată.
3. Verificați costul și latența în raport cu limitele stabilite înainte de comparație. Trecerea celorlalte verificări nu face potrivită pentru lansare o versiune prea costisitoare sau inacceptabil de lentă.

Rulați întregul set de referință de cel puțin două ori pentru **fiecare** versiune, păstrând aceleași prompturi, documente sursă, reguli de evaluare și metodă de măsurare a timpului. În experimentul cu context mai scurt, se modifică doar setarea de regăsire. Înregistrați fiecare răspuns, contextul regăsit, scorul, utilizarea tokenurilor, costul și timpul pentru ambele rulări; nu raportați doar rularea mai bună. Investigați rezultatele inconsecvente în loc să calculați o medie care ar ascunde un eșec.

Două rulări a câte trei prompturi sunt un exercițiu de învățare, nu o dovadă că o aplicație este sigură sau pregătită pentru producție. Aplicațiile reale au nevoie de teste reprezentative mai ample, de evaluarea inteligenței artificiale responsabile și de monitorizare după lansare. Pentru versiunea candidată fictivă de mai sus, regresia de fundamentare este deja un motiv pentru a păstra versiunea de bază, chiar dacă o rulare ulterioară trece verificarea.

### Provocare

Alegeți o funcționalitate a propriei aplicații și alcătuiți un mic set de referință, cu comportamentul așteptat. Evaluați-l în toate cele cinci categorii, modificați un prompt, un model sau o setare de regăsire, apoi evaluați din nou același set. Înregistrați ce s-a schimbat, de ce credeți că s-a schimbat și ce ați investiga în continuare.

## Excelent! Continuă-ți studiul!

Minunat, acum află mai multe despre modul în care structurăm o aplicație pentru a folosi aceste concepte cu [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), pentru a vedea cum integrează Cloud Advocacy aceste concepte în demonstrații. Pentru mai mult conținut, consultă [sesiunea Ignite în format breakout!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Acum, consultați Lecția 15 pentru a înțelege cum [generarea augmentată prin regăsire și bazele de date vectoriale](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influențează inteligența artificială generativă și contribuie la crearea unor aplicații mai captivante!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->