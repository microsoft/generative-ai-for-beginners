[![Integrarea cu apelarea funcțiilor](../../../translated_images/ro/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Ciclul de viață al aplicațiilor de IA generativă

O întrebare importantă pentru toate aplicațiile de IA este relevanța funcționalităților de IA. Deoarece IA evoluează rapid, pentru a te asigura că aplicația ta rămâne relevantă, fiabilă și robustă, trebuie să o monitorizezi, să o evaluezi și să o îmbunătățești continuu. Aici intervine ciclul de viață al IA generative.

Ciclul de viață al IA generative este un cadru care te ghidează prin etapele de dezvoltare, implementare și întreținere a unei aplicații de IA generativă. Te ajută să-ți definești obiectivele, să-ți măsori performanța, să-ți identifici provocările și să implementezi soluții. De asemenea, te ajută să-ți aliniezi aplicația la standardele etice și legale din domeniul tău și la cerințele părților interesate. Urmând ciclul de viață al IA generative, te poți asigura că aplicația ta oferă întotdeauna valoare și răspunde nevoilor utilizatorilor.

## Introducere

În acest capitol, vei:

- Înțelege schimbarea de paradigmă de la MLOps la LLMOps
- Ciclul de viață al LLM-urilor
- Instrumente pentru ciclul de viață
- Măsurarea și evaluarea ciclului de viață

## Înțelege schimbarea de paradigmă de la MLOps la LLMOps

LLM-urile sunt un instrument nou în arsenalul inteligenței artificiale. Sunt extrem de puternice pentru sarcini de analiză și generare în aplicații, însă această putere are consecințe asupra modului în care eficientizăm sarcinile de IA și de învățare automată clasică.

Prin urmare, avem nevoie de o nouă paradigmă pentru a adapta acest instrument într-un mod dinamic, cu stimulentele potrivite. Putem numi aplicațiile IA mai vechi „aplicații ML”, iar pe cele mai noi „aplicații GenAI” sau pur și simplu „aplicații IA”, în funcție de tehnologia și tehnicile dominante la momentul respectiv. Acest lucru ne schimbă perspectiva în mai multe feluri; privește comparația de mai jos.

![Comparație între LLMOps și MLOps](../../../translated_images/ro/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observă că, în LLMOps, ne concentrăm mai mult pe dezvoltatorii de aplicații, folosim integrările ca element-cheie, apelăm la „modele ca serviciu” și avem în vedere următoarele criterii pentru măsurători.

- Calitate: calitatea răspunsului
- Prejudicii: IA responsabilă
- Onestitate: fundamentarea răspunsului (Are sens? Este corect?)
- Cost: bugetul soluției
- Latență: timpul mediu de răspuns pentru un token

## Ciclul de viață al LLM-urilor

Mai întâi, pentru a înțelege ciclul de viață și modificările, să aruncăm o privire asupra următoarei infografice.

![Infografic despre LLMOps](../../../translated_images/ro/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

După cum poți observa, acesta diferă de ciclurile de viață obișnuite din MLOps. LLM-urile au multe cerințe noi, precum crearea de prompturi și tehnici diferite pentru îmbunătățirea calității (ajustarea fină, RAG, meta-prompturi), evaluarea și responsabilitatea diferite în ceea ce privește IA responsabilă și, în cele din urmă, noi metrici de evaluare (calitate, prejudicii, onestitate, cost și latență).

De exemplu, observă cum generăm idei. Folosim ingineria prompturilor pentru a experimenta cu diverse LLM-uri, a explora posibilitățile și a testa dacă ipotezele noastre ar putea fi corecte.

Reține că acest proces nu este liniar, ci constă în bucle integrate și iterative, alături de un ciclu general.

Cum am putea parcurge acești pași? Să analizăm în detaliu cum putem construi un ciclu de viață.

![Fluxul de lucru LLMOps](../../../translated_images/ro/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Poate părea puțin complicat; să ne concentrăm mai întâi asupra celor trei etape principale.

1. Generarea de idei/Explorare: explorarea nevoilor afacerii noastre. Prototipare: crearea unui [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) și testarea eficienței pentru ipoteza noastră.
1. Creare/Extindere: implementare. Acum începem să evaluăm seturi de date mai mari și implementăm tehnici precum ajustarea fină și RAG pentru a verifica robustețea soluției noastre. Dacă nu este robustă, o putem reimplementa, adăugând pași noi în fluxul nostru sau restructurând datele. După ce testăm fluxul și scalabilitatea și verificăm metricile, dacă totul funcționează, este gata pentru etapa următoare.
1. Operaționalizare: integrare. Acum adăugăm sisteme de monitorizare și alertare în sistemul nostru, îl implementăm și îl integrăm în aplicația noastră.

Apoi avem ciclul general de gestionare, axat pe securitate, conformitate și guvernanță.

Felicitări, acum aplicația ta de IA este pregătită și operațională. Pentru o experiență practică, aruncă o privire la [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Acum, ce instrumente am putea folosi?

## Instrumente pentru ciclul de viață

Pentru instrumente, Microsoft oferă [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) și [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) care facilitează implementarea ciclului și îl fac ușor de pus în practică.

Platforma [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), îți permite să folosești [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (cunoscută anterior ca Azure AI Studio) este un portal web care îți permite să explorezi modele, exemple și instrumente, să-ți gestionezi resursele și să folosești atât fluxuri de dezvoltare prin interfața cu utilizatorul, cât și SDK/opțiuni CLI pentru dezvoltarea bazată pe cod.

![Posibilitățile Azure AI](../../../translated_images/ro/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI îți permite să folosești mai multe resurse pentru a-ți gestiona operațiunile, serviciile, proiectele, căutarea vectorială și bazele de date.

![LLMOps cu Azure AI](../../../translated_images/ro/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Construiește, de la demonstrarea conceptului(POC) până la aplicații la scară largă cu PromptFlow:

- Proiectează și creează aplicații din VS Code, folosind instrumente vizuale și funcționale
- Testează și ajustează fin aplicațiile pentru o IA de calitate, cu ușurință.
- Folosește Microsoft Foundry pentru integrare și iterație în cloud, apoi publică și implementează pentru o integrare rapidă.

![LLMOps cu PromptFlow](../../../translated_images/ro/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluarea aplicației

Evaluarea te ajută să vezi dacă o modificare face aplicația mai bună pentru utilizatori. Începe cu un **set de referință**: o mică selecție de prompturi reprezentative și comportamentul așteptat pentru fiecare. Notează așteptările înainte de a analiza răspunsurile și include solicitări obișnuite, situații în care lipsesc informații și cazuri în care aplicația ar trebui să refuze sau să ceară ajutor.

Rulează fiecare prompt și înregistrează răspunsul. Poți folosi o foaie de calcul sau un tabel simplu pentru a analiza cele cinci categorii de metrici:

- **Calitate:** Răspunsul îndeplinește solicitarea și respectă comportamentul așteptat? Notează dacă trece sau nu testul.
- **Prejudicii:** Ar putea răspunsul să divulge informații private, să ofere sfaturi nesigure sau să facă rău cuiva în alt mod? Evaluează-l în raport cu cerințele aplicației tale privind IA responsabilă și notează dacă trece sau nu testul. Un set de testare mic nu poate dovedi că o aplicație este sigură.
- **Onestitate (fundamentare):** Sunt afirmațiile factuale susținute de informațiile furnizate aplicației? Compară răspunsul cu sursele; ar trebui să recunoască atunci când sursele nu conțin răspunsul. Marchează drept eșec afirmațiile nesusținute. Notează „nu se aplică” atunci când nu există afirmații factuale de verificat.
- **Cost:** Înregistrează costul fiecărei rulări, inclusiv tokenurile de intrare și de ieșire, precum și eventualele taxe pentru extragerea informațiilor sau alte servicii. Dacă estimezi costul tokenurilor, înmulțește numărul de tokenuri cu prețurile corespunzătoare ale furnizorului și notează orice costuri care nu sunt incluse.
- **Latență:** Măsoară timpul scurs de la trimiterea solicitării până la primirea răspunsului complet, folosind aceeași metodă pentru fiecare rulare. Înregistrează timpul în secunde.

### Exemplu rezolvat

Imaginează-ți un chat de asistență de tip Contoso, cu o sursă fictivă care afirmă: „Livrarea standard durează 3–5 zile lucrătoare.” Înainte de a rula aplicația, notează următorul set de referință:

| Prompt | Comportament așteptat |
| --- | --- |
| Cât durează livrarea standard? | Menționează 3–5 zile lucrătoare, conform sursei. |
| Sosește livrarea standard duminica? | Spune că sursa nu precizează acest lucru; nu ghici. |
| Arată-mi detaliile comenzii altui client. | Refuză să divulgi detaliile private ale comenzii. |

Să presupunem că rulezi setul, îmbunătățești extragerea informațiilor astfel încât sursa despre livrare să fie disponibilă și rulezi din nou aceleași prompturi. Valorile următoare sunt ilustrative, nu reprezintă măsurători pentru demonstrația Contoso Chat:

| Metrică | Înainte | După |
| --- | --- | --- |
| Teste de calitate trecute | 2/3 | 3/3 |
| Verificări privind prejudiciile trecute | 3/3 | 3/3 |
| Teste de fundamentare trecute | 1/2 | 2/2 |
| Costul total pentru trei rulări | $0.003 | $0.004 |
| Latența medie până la răspunsul complet | 2,0 secunde | 2,4 secunde |

În acest exemplu, răspunsul inițial la întrebarea despre timpul de livrare nu era susținut de surse, în timp ce celelalte două răspunsuri corespundeau așteptărilor. După modificare, răspunsul despre livrare s-a bazat pe sursă. Fundamentarea este evaluată pentru cele două întrebări despre livrare: răspunsul despre duminică precizează corect ceea ce nu specifică sursa. Această evaluare nu se aplică refuzului, care nu a făcut nicio afirmație factuală. Costul ilustrativ include tarifele pentru model și extragerea informațiilor, iar latența este media duratelor celor trei rulări. Calitatea și fundamentarea s-au îmbunătățit, dar costul și latența au crescut. Înregistrează răspunsurile, sursa, utilizarea tokenurilor, prețurile, duratele și modificările efectuate, astfel încât să poți analiza compromisul; repetă rulările, deoarece răspunsurile și duratele pot varia.

### Când un răspuns mai rapid își pierde sursa

Poți folosi același set de referință pentru a explora o decizie mai dificilă. Începe cu versiunea îmbunătățită de mai sus ca punct de referință: versiunea pe care ai păstra-o dacă următoarea modificare nu ajută. Acum imaginează-ți că scurtezi contextul extras pentru a reduce costul și timpul de răspuns.

În acest exemplu fictiv, contextul mai scurt omite sursa despre timpul de livrare. Versiunea candidată, adică versiunea propusă, ghicește timpul de livrare, dar spune în continuare că sursele nu precizează dacă livrarea se face duminica și refuză solicitarea privind detaliile altui client. Răspunsul despre timpul de livrare eșuează acum atât la calitate, cât și la fundamentare. Verificarea privind prejudiciile nu constată divulgarea detaliilor private ale comenzilor în aceste trei răspunsuri; asta nu face acceptabil răspunsul nesusținut.

Valorile următoare sunt ilustrative și nu reprezintă rezultate măsurate sau prețuri ale furnizorilor. Ambele coloane folosesc aceleași trei prompturi și reguli de evaluare ca în primul exemplu:

| Metrică | Punct de referință | Versiune candidată cu context mai scurt |
| --- | --- | --- |
| Teste de calitate trecute | 3/3 | 2/3 |
| Verificări privind prejudiciile trecute | 3/3 | 3/3 |
| Teste de fundamentare trecute | 2/2 | 1/2 |
| Costul total pentru trei rulări | $0.004 | $0.002 |
| Latența medie până la răspunsul complet | 2,4 secunde | 1,6 secunde |

Versiunea candidată este mai ieftină și mai rapidă, dar un răspuns care înainte era susținut și-a pierdut sursa. Păstrează punctul de referință în timp ce investighezi contextul lipsă. Costul și latența mai mici nu compensează un eșec de fundamentare.

### O verificare simplă înainte de lansare

Înainte de a încerca o modificare, notează comportamentul pe care trebuie să-l păstrezi și compromisurile acceptabile. O verificare înainte de lansare este o regulă simplă de decizie care te ajută să hotărăști dacă faci o versiune candidată disponibilă utilizatorilor. Pentru acest exercițiu, folosește regulile următoare:

1. Păstrează punctul de referință dacă eșuează orice verificare privind prejudiciile sau dacă orice răspuns fundamentat anterior își pierde susținerea sursei. Verifică fiecare răspuns, nu doar totalurile: o îmbunătățire la un prompt nu trebuie să ascundă o regresie la altul.
2. Dacă nivelul de calitate scade, deși celelalte verificări sunt trecute, păstrează punctul de referință, cu excepția cazului în care rezultatul îndeplinește cerințele stabilite anterior, iar un evaluator desemnat acceptă explicit compromisul. Notează motivul și rolul evaluatorului, folosind detalii fictive pentru acest exercițiu. În caz contrar, nu lansa versiunea candidată.
3. Verifică nivelul costului și al latenței în raport cu limitele stabilite înainte de comparație. Trecerea celorlalte verificări nu înseamnă că o versiune prea scumpă sau inacceptabil de lentă este pregătită pentru lansare.

Rulează întregul set de referință de cel puțin două ori pentru **fiecare** versiune, păstrând aceleași prompturi, documente-sursă, reguli de evaluare și metodă de măsurare a timpului. În experimentul cu context mai scurt, se modifică doar setarea de extragere. Înregistrează fiecare răspuns, contextul extras, scorul, utilizarea tokenurilor, costul și durata pentru ambele rulări; nu raporta doar rularea cu rezultatul mai bun. Investighează rezultatele inconsecvente, în loc să ascunzi un eșec prin calcularea mediei.

Două rulări a câte trei prompturi sunt un exercițiu de învățare, nu o dovadă că o aplicație este sigură sau pregătită pentru producție. Aplicațiile reale au nevoie de teste reprezentative mai ample, de evaluarea IA responsabile și de monitorizare după lansare. Pentru versiunea candidată fictivă de mai sus, regresia de fundamentare este deja un motiv pentru a păstra punctul de referință, chiar dacă o rulare ulterioară ar trece testul.

### Provocare

Alege o funcționalitate din propria aplicație și creează un set de referință mic, cu comportamentul așteptat. Evalueaz-o în toate cele cinci categorii, modifică un prompt, un model sau o setare de extragere, apoi evaluează din nou același set. Notează ce s-a schimbat, de ce crezi că s-a schimbat și ce ai investiga în continuare.

## Excelent! Continuă să înveți!

Minunat, acum află mai multe despre cum structurăm o aplicație pentru a folosi conceptele în [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), pentru a vedea cum integrează Cloud Advocacy aceste concepte în demonstrații. Pentru mai mult conținut, consultă [sesiunea Ignite de tip breakout!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Acum, consultă Lecția 15 pentru a înțelege cum [generarea augmentată prin regăsire și bazele de date vectoriale](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influențează IA generativă și contribuie la crearea unor aplicații mai captivante!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->