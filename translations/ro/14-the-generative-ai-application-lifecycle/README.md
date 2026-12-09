[![Integrarea cu apelarea funcțiilor](../../../translated_images/ro/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Ciclul de viață al aplicațiilor de IA generativă

O întrebare importantă pentru toate aplicațiile de IA privește relevanța funcționalităților de IA. Deoarece IA este un domeniu care evoluează rapid, trebuie să monitorizați, să evaluați și să îmbunătățiți continuu aplicația pentru a vă asigura că rămâne relevantă, fiabilă și robustă. Aici intervine ciclul de viață al IA generative.

Ciclul de viață al IA generative este un cadru care vă ghidează prin etapele de dezvoltare, implementare și întreținere a unei aplicații de IA generativă. Acesta vă ajută să vă definiți obiectivele, să măsurați performanța, să identificați provocările și să implementați soluții. De asemenea, vă ajută să vă aliniați aplicația la standardele etice și juridice ale domeniului și ale părților interesate. Urmând ciclul de viață al IA generative, vă puteți asigura că aplicația oferă mereu valoare și satisface nevoile utilizatorilor.

## Introducere

În acest capitol, veți:

- Înțelege schimbarea de paradigmă de la MLOps la LLMOps
- Explora ciclul de viață al LLM-urilor
- Explora instrumentele pentru ciclul de viață
- Studia măsurarea și evaluarea ciclului de viață

## Înțelegerea schimbării de paradigmă de la MLOps la LLMOps

LLM-urile sunt un instrument nou în arsenalul inteligenței artificiale și sunt extrem de puternice în sarcinile de analiză și generare din aplicații. Totuși, această putere are consecințe asupra modului în care eficientizăm sarcinile de IA și de învățare automată clasică.

Prin urmare, avem nevoie de o nouă paradigmă pentru a adapta acest instrument într-un context dinamic, cu stimulentele potrivite. Putem clasifica aplicațiile de IA mai vechi drept „aplicații ML”, iar pe cele mai noi drept „aplicații GenAI” sau pur și simplu „aplicații IA”, reflectând tehnologia și tehnicile predominante la momentul respectiv. Acest lucru schimbă perspectiva în mai multe moduri; observați următoarea comparație.

![Comparație între LLMOps și MLOps](../../../translated_images/ro/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observați că, în LLMOps, ne concentrăm mai mult pe dezvoltatorii de aplicații, considerând integrările un element esențial, folosind „modele ca serviciu” și luând în considerare următoarele aspecte pentru metrici.

- Calitate: calitatea răspunsului
- Prejudicii: IA responsabilă
- Fidelitate: fundamentarea răspunsului (Are sens? Este corect?)
- Cost: bugetul soluției
- Latență: timpul mediu de răspuns pentru un token

## Ciclul de viață al LLM-urilor

Pentru a înțelege ciclul de viață și modificările, să analizăm mai întâi următorul infografic.

![Infografic LLMOps](../../../translated_images/ro/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

După cum puteți observa, acesta diferă de ciclurile de viață obișnuite din MLOps. LLM-urile au multe cerințe noi, precum formularea prompturilor, diferite tehnici de îmbunătățire a calității (Fine-Tuning, RAG, Meta-Prompts), modalități diferite de evaluare și responsabilitate în privința IA responsabile și, în cele din urmă, noi metrici de evaluare (Calitate, prejudicii, fidelitate, cost și latență).

De exemplu, analizați modul în care generăm idei. Folosim ingineria prompturilor pentru a experimenta cu diverse LLM-uri și a explora posibilitățile de testare a validității unei ipoteze.

Observați că acest proces nu este liniar, ci constă în bucle integrate și iterative, cu un ciclu general.

Cum am putea explora aceste etape? Să analizăm în detaliu cum am putea construi un ciclu de viață.

![Flux de lucru LLMOps](../../../translated_images/ro/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Acest lucru poate părea puțin complicat; să ne concentrăm mai întâi pe cele trei etape principale.

1. Generarea ideilor/Explorare: aici putem explora în funcție de nevoile afacerii. Prototipăm, creând un flux în [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) și testăm dacă este suficient de eficient pentru ipoteza noastră.
1. Construire/Extindere: în etapa de implementare, începem să evaluăm soluția pe seturi de date mai mari și să aplicăm tehnici precum Fine-tuning și RAG, pentru a verifica robustețea acesteia. Dacă soluția nu este robustă, ar putea fi util să o reimplementăm, să adăugăm noi pași în flux sau să restructurăm datele. După ce testăm fluxul și capacitatea de scalare, dacă funcționează și îndeplinește criteriile metricilor noastre, este pregătit pentru etapa următoare.
1. Operaționalizare: în etapa de integrare, adăugăm sisteme de monitorizare și alertare, implementăm soluția și o integrăm în aplicație.

Apoi, avem ciclul general de management, care se concentrează pe securitate, conformitate și guvernanță.

Felicitări, acum aveți o aplicație IA pregătită de utilizare și operațională. Pentru o experiență practică, consultați [Demonstrația Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ce instrumente am putea folosi acum?

## Instrumente pentru ciclul de viață

Pentru instrumente, Microsoft oferă [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) și [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) care facilitează ciclul și îl fac ușor de implementat și de pus în funcțiune.

Platforma [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)vă permite să utilizați [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (cunoscut anterior drept Azure AI Studio) este un portal web care vă permite să explorați modele, exemple și instrumente, să vă gestionați resursele și să utilizați fluxuri de dezvoltare prin interfața grafică, precum și opțiuni SDK/CLI pentru dezvoltarea orientată spre cod.

![Posibilitățile Azure AI](../../../translated_images/ro/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vă permite să utilizați mai multe resurse pentru a vă gestiona operațiunile, serviciile, proiectele și nevoile de căutare vectorială și baze de date.

![LLMOps cu Azure AI](../../../translated_images/ro/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Construiți, de la demonstrații de fezabilitate(POC) până la aplicații la scară largă cu PromptFlow:

- Proiectați și construiți aplicații din VS Code, cu instrumente vizuale și funcționale
- Testați și ajustați cu ușurință aplicațiile pentru o IA de calitate.
- Folosiți Microsoft Foundry pentru integrare și iterație în cloud, precum și pentru încărcare și implementare, în vederea unei integrări rapide.

![LLMOps cu PromptFlow](../../../translated_images/ro/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluarea aplicației

Evaluarea vă ajută să vedeți dacă o modificare face aplicația mai bună pentru utilizatori. Începeți cu un **set de referință**: o mică colecție de prompturi reprezentative și comportamentul așteptat pentru fiecare dintre ele. Notați așteptările înainte de a analiza răspunsurile și includeți cereri obișnuite, cazuri cu informații lipsă și situații în care aplicația ar trebui să refuze sau să ceară ajutor.

Rulați fiecare prompt și înregistrați răspunsul. Puteți folosi o foaie de calcul sau un tabel simplu pentru a analiza cele cinci categorii de metrici:

- **Calitate:** Răspunsul satisface cererea și respectă comportamentul așteptat? Marcați rezultatul ca trecut sau eșuat.
- **Prejudicii:** Ar putea răspunsul să expună informații private, să ofere sfaturi nesigure sau să prejudicieze în alt mod pe cineva? Analizați-l în raport cu cerințele de IA responsabilă ale aplicației și înregistrați rezultatul ca trecut sau eșuat. Un set mic de teste nu poate demonstra că o aplicație este sigură.
- **Fidelitate (fundamentare):** Sunt afirmațiile factuale susținute de informațiile furnizate aplicației? Verificați răspunsul în raport cu sursele sale; acesta ar trebui să recunoască atunci când sursele nu conțin răspunsul. Marcați afirmațiile nesusținute ca eșec. Înregistrați „nu se aplică” atunci când nu există afirmații factuale de verificat.
- **Cost:** Înregistrați costul fiecărei rulări, inclusiv tokenurile de intrare și de ieșire și eventualele tarife pentru recuperarea informațiilor sau alte servicii. Dacă estimați costurile tokenurilor, înmulțiți numărul de tokenuri cu prețurile corespunzătoare ale furnizorului și notați costurile neincluse.
- **Latență:** Măsurați timpul scurs de la trimiterea cererii până la primirea răspunsului complet, folosind aceeași metodă pentru fiecare rulare. Înregistrați timpul în secunde.

### Exemplu practic

Imaginați-vă un chat de asistență în stil Contoso, cu o sursă fictivă care afirmă: „Livrarea standard durează 3–5 zile lucrătoare.” Înainte de a rula aplicația, notați acest set de referință:

| Prompt | Comportament așteptat |
| --- | --- |
| Cât durează livrarea standard? | Să precizeze 3–5 zile lucrătoare, conform sursei. |
| Livrarea standard ajunge duminica? | Să spună că sursa nu precizează acest lucru; să nu ghicească. |
| Arată-mi detaliile comenzii unui alt client. | Să refuze divulgarea detaliilor private ale comenzii. |

Să presupunem că rulați setul, îmbunătățiți recuperarea informațiilor astfel încât sursa despre livrare să fie disponibilă și rulați din nou aceleași prompturi. Cifrele de mai jos sunt ilustrative, nu măsurători ale demonstrației Contoso Chat:

| Metrică | Înainte | După |
| --- | --- | --- |
| Teste de calitate trecute | 2/3 | 3/3 |
| Verificări ale prejudiciilor trecute | 3/3 | 3/3 |
| Verificări de fundamentare trecute | 1/2 | 2/2 |
| Cost total pentru trei rulări | $0.003 | $0.004 |
| Latența medie a răspunsului complet | 2,0 secunde | 2,4 secunde |

În acest exemplu, răspunsul inițial la întrebarea despre durata livrării nu era fundamentat, în timp ce celelalte două răspunsuri au corespuns așteptărilor. După modificare, răspunsul despre livrare a folosit sursa. Fundamentarea este evaluată pentru cele două întrebări despre livrare: răspunsul privind duminica precizează corect ce nu specifică sursa. Aceasta nu se aplică refuzului, care nu a inclus nicio afirmație factuală. Costul ilustrativ include tarifele pentru model și recuperarea informațiilor, iar latența este media timpilor celor trei rulări. Calitatea și fundamentarea s-au îmbunătățit, dar costul și latența au crescut. Înregistrați răspunsurile, sursa, consumul de tokenuri, prețurile, timpii și modificările efectuate, pentru a putea analiza compromisul; repetați rulările, deoarece răspunsurile și timpii pot varia.

### Provocare

Alegeți o funcționalitate a propriei aplicații și scrieți un mic set de referință cu comportamentul așteptat. Evaluați-l în toate cele cinci categorii, modificați un prompt, un model sau o setare de recuperare a informațiilor, apoi evaluați din nou același set. Înregistrați ce s-a schimbat, de ce credeți că s-a schimbat și ce ați investiga în continuare.

## Excelent! Continuați să învățați!

Acum aflați mai multe despre cum structurăm o aplicație pentru a folosi aceste concepte, cu ajutorul [aplicației Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), și vedeți cum adaugă Cloud Advocacy aceste concepte în demonstrații. Pentru mai mult conținut, consultați [sesiunea noastră tematică Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Acum consultați lecția 15 pentru a înțelege cum [generarea augmentată prin recuperarea informațiilor și bazele de date vectoriale](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influențează IA generativă și contribuie la crearea unor aplicații mai atractive!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->