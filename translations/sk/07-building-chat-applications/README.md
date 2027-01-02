# Tvorba chatovacích aplikácií s generatívnou AI

[![Tvorba chatovacích aplikácií s generatívnou AI](../../../translated_images/sk/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

Teraz, keď sme videli, ako vytvárať aplikácie na generovanie textu, pozrime sa na chatovacie aplikácie.

Chatovacie aplikácie sa stali súčasťou nášho každodenného života a ponúkajú viac než len možnosť nezáväznej konverzácie. Sú neoddeliteľnou súčasťou zákazníckeho servisu, technickej podpory a dokonca aj sofistikovaných poradenských systémov. Je pravdepodobné, že vám nedávno pomohla nejaká chatovacia aplikácia. Keď do týchto platforiem začleňujeme pokročilejšie technológie, ako je generatívna AI, zvyšuje sa ich zložitosť a pribúdajú aj výzvy.

Musíme si zodpovedať niekoľko otázok:

- **Tvorba aplikácie**. Ako môžeme efektívne vytvárať a bezproblémovo integrovať tieto aplikácie využívajúce AI pre konkrétne prípady použitia?
- **Monitorovanie**. Ako môžeme po nasadení monitorovať aplikácie a zabezpečiť, aby fungovali na najvyššej úrovni kvality, a to z hľadiska funkčnosti aj dodržiavania [šiestich zásad zodpovednej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

S postupným vstupom do éry, ktorú definujú automatizácia a bezproblémové interakcie medzi človekom a strojom, je nevyhnutné porozumieť tomu, ako generatívna AI mení rozsah, hĺbku a prispôsobivosť chatovacích aplikácií. V tejto lekcii preskúmame aspekty architektúry, ktoré podporujú tieto komplexné systémy, oboznámime sa s metódami ich dolaďovania pre úlohy špecifické pre danú doménu a zhodnotíme metriky a hľadiská dôležité na zabezpečenie zodpovedného nasadenia AI.

## Úvod

V tejto lekcii sa budeme venovať:

- Technikám efektívnej tvorby a integrácie chatovacích aplikácií.
- Spôsobom prispôsobovania a dolaďovania aplikácií.
- Stratégiám a hľadiskám na efektívne monitorovanie chatovacích aplikácií.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Opísať, čo treba zvážiť pri tvorbe chatovacích aplikácií a ich integrácii do existujúcich systémov.
- Prispôsobovať chatovacie aplikácie konkrétnym prípadom použitia.
- Určiť kľúčové metriky a hľadiská na efektívne monitorovanie a udržiavanie kvality chatovacích aplikácií využívajúcich AI.
- Zabezpečiť, aby chatovacie aplikácie využívali AI zodpovedne.

## Integrácia generatívnej AI do chatovacích aplikácií

Vylepšovanie chatovacích aplikácií pomocou generatívnej AI nespočíva len v tom, aby boli inteligentnejšie. Ide aj o optimalizáciu ich architektúry, výkonu a používateľského rozhrania, aby prinášali kvalitný používateľský zážitok. Zahŕňa to skúmanie architektonických základov, integrácií API a hľadísk používateľského rozhrania. Cieľom tejto časti je poskytnúť vám komplexného sprievodcu, ktorý vám pomôže zorientovať sa v týchto zložitých oblastiach, či už aplikácie pripájate k existujúcim systémom, alebo ich vytvárate ako samostatné platformy.

Na konci tejto časti budete mať potrebné znalosti na efektívnu tvorbu a integráciu chatovacích aplikácií.

### Chatbot alebo chatovacia aplikácia?

Skôr než sa pustíme do tvorby chatovacích aplikácií, porovnajme „chatboty“ s „chatovacími aplikáciami využívajúcimi AI“, ktoré plnia odlišné úlohy a funkcie. Hlavným účelom chatbota je automatizovať konkrétne konverzačné úlohy, napríklad odpovedať na často kladené otázky alebo sledovať zásielku. Zvyčajne sa riadi logikou založenou na pravidlách alebo zložitými algoritmami AI. Chatovacia aplikácia využívajúca AI je naproti tomu oveľa rozsiahlejšie prostredie určené na podporu rôznych foriem digitálnej komunikácie, napríklad textových, hlasových a videochatov medzi používateľmi. Jej charakteristickým znakom je integrácia modelu generatívnej AI, ktorý simuluje jemné nuansy ľudskej konverzácie a vytvára odpovede na základe širokej škály vstupov a kontextových signálov. Chatovacia aplikácia využívajúca generatívnu AI dokáže viesť diskusie na ľubovoľné témy, prispôsobovať sa meniacemu sa kontextu konverzácie a dokonca vytvárať kreatívne či zložité dialógy.

Nasledujúca tabuľka uvádza hlavné rozdiely a podobnosti, ktoré nám pomôžu pochopiť ich jedinečné úlohy v digitálnej komunikácii.

| Chatbot                               | Chatovacia aplikácia využívajúca generatívnu AI |
| ------------------------------------- | -------------------------------------- |
| Zameraný na úlohy a založený na pravidlách           | Vníma kontext                          |
| Často integrovaný do väčších systémov  | Môže obsahovať jedného alebo viac chatbotov      |
| Obmedzený na naprogramované funkcie       | Využíva modely generatívnej AI      |
| Špecializované a štruktúrované interakcie | Schopný diskutovať na ľubovoľné témy     |

### Využitie vopred vytvorených funkcií pomocou SDK a API

Pri tvorbe chatovacej aplikácie je dobrým prvým krokom zhodnotiť, čo už existuje. Používanie SDK a API na tvorbu chatovacích aplikácií je výhodnou stratégiou z viacerých dôvodov. Integráciou dobre zdokumentovaných SDK a API vytvárate predpoklady na dlhodobý úspech aplikácie a riešite otázky škálovateľnosti a údržby.

- **Urýchľuje vývoj a znižuje režijné náklady**: Využívanie vopred vytvorených funkcií namiesto nákladného vývoja vlastných vám umožní sústrediť sa na ďalšie, podľa vás dôležitejšie aspekty aplikácie, napríklad obchodnú logiku.
- **Lepší výkon**: Pri vytváraní funkcií od základov si skôr či neskôr položíte otázky: „Ako sa bude dať škálovať? Dokáže táto aplikácia zvládnuť náhly prílev používateľov?“ Dobre udržiavané SDK a API často obsahujú vstavané riešenia týchto problémov.
- **Jednoduchšia údržba**: Aktualizácie a vylepšenia sa spravujú jednoduchšie, pretože pri väčšine API a SDK stačí po vydaní novšej verzie aktualizovať knižnicu.
- **Prístup k najmodernejším technológiám**: Využívanie modelov doladených a trénovaných na rozsiahlych súboroch údajov poskytuje aplikácii možnosti spracovania prirodzeného jazyka.

Prístup k funkciám SDK alebo API zvyčajne vyžaduje získanie povolenia na používanie poskytovaných služieb, často prostredníctvom jedinečného kľúča alebo overovacieho tokenu. Pozrime sa, ako to funguje, pomocou knižnice OpenAI Python Library. Môžete si to vyskúšať aj sami v nasledujúcom [notebooku pre OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) alebo [notebooku pre Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) k tejto lekcii.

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

Vyššie uvedený príklad používa model GPT-5 mini s rozhraním Responses API na dokončenie zadania. Všimnite si však, že kľúč API sa nastavuje ešte predtým. Ak by ste ho nenastavili, zobrazila by sa chyba.

## Používateľský zážitok (UX)

Na chatovacie aplikácie sa vzťahujú všeobecné zásady UX, no vzhľadom na zapojené komponenty strojového učenia treba zohľadniť aj niekoľko ďalších vecí.

- **Možnosť riešiť nejednoznačnosti**: Modely generatívnej AI občas vytvárajú nejednoznačné odpovede. Užitočná môže byť funkcia, ktorá používateľom umožní požiadať o vysvetlenie, ak sa s takýmto problémom stretnú.
- **Udržiavanie kontextu**: Pokročilé modely generatívnej AI si dokážu v rámci konverzácie pamätať kontext, čo môže byť pre používateľský zážitok veľmi dôležité. Možnosť ovládať a spravovať kontext používateľský zážitok zlepšuje, prináša však riziko uchovávania citlivých informácií o používateľoch. Zváženie toho, ako dlho sa tieto informácie uchovávajú, napríklad zavedením pravidiel uchovávania údajov, môže pomôcť vyvážiť potrebu kontextu a ochranu súkromia.
- **Personalizácia**: Vďaka schopnosti učiť sa a prispôsobovať ponúkajú modely AI používateľom individuálny zážitok. Prispôsobenie používateľského zážitku pomocou funkcií, ako sú používateľské profily, nielenže používateľovi dáva pocit, že mu rozumieme, ale pomáha mu aj nájsť konkrétne odpovede, čím sa interakcia stáva efektívnejšou a príjemnejšou.

Príkladom personalizácie sú nastavenia „Vlastné pokyny“ v ChatGPT od OpenAI. Umožňujú poskytnúť informácie o sebe, ktoré môžu byť dôležitým kontextom pre vaše zadania. Tu je príklad vlastného pokynu.

![Nastavenia vlastných pokynov v ChatGPT](../../../translated_images/sk/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Tento „profil“ podnecuje ChatGPT, aby vytvoril plán lekcie o spájaných zoznamoch. Všimnite si, že ChatGPT zohľadňuje, že používateľka môže na základe svojich skúseností chcieť podrobnejší plán lekcie.

![Zadanie v ChatGPT na vytvorenie plánu lekcie o spájaných zoznamoch](../../../translated_images/sk/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Rámec systémových správ spoločnosti Microsoft pre veľké jazykové modely

[Spoločnosť Microsoft poskytla usmernenia](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) na písanie účinných systémových správ pri generovaní odpovedí z LLM, rozdelené do štyroch oblastí:

1. Určenie toho, pre koho je model určený, ako aj jeho schopností a obmedzení.
2. Určenie formátu výstupu modelu.
3. Uvedenie konkrétnych príkladov, ktoré demonštrujú zamýšľané správanie modelu.
4. Doplnenie ďalších ochranných opatrení pre správanie modelu.

### Prístupnosť

Dobre navrhnutá chatovacia aplikácia by mala byť použiteľná pre každého bez ohľadu na zrakové, sluchové, pohybové či kognitívne znevýhodnenie. Nasledujúci zoznam uvádza konkrétne funkcie na zlepšenie prístupnosti pre používateľov s rôznymi znevýhodneniami.

- **Funkcie pre používateľov so zrakovým znevýhodnením**: Vysokokontrastné motívy a možnosť meniť veľkosť textu, kompatibilita s čítačkami obrazovky.
- **Funkcie pre používateľov so sluchovým znevýhodnením**: Funkcie prevodu textu na reč a reči na text, vizuálne upozornenia na zvukové oznámenia.
- **Funkcie pre používateľov s pohybovým znevýhodnením**: Podpora ovládania klávesnicou, hlasové príkazy.
- **Funkcie pre používateľov s kognitívnym znevýhodnením**: Možnosť zvoliť si zjednodušený jazyk.

## Prispôsobovanie a dolaďovanie jazykových modelov pre konkrétne domény

Predstavte si chatovaciu aplikáciu, ktorá rozumie odbornému žargónu vašej spoločnosti a dokáže predvídať otázky, ktoré jej používatelia často kladú. Za zmienku stoja dva prístupy:

- **Využívanie modelov DSL**. DSL je skratka pre jazyk špecifický pre danú doménu. Môžete využiť takzvaný model DSL, trénovaný pre konkrétnu doménu, aby rozumel jej pojmom a situáciám.
- **Použitie dolaďovania**. Dolaďovanie je proces ďalšieho trénovania modelu pomocou konkrétnych údajov.

## Prispôsobenie: použitie DSL

Využívanie modelov jazyka špecifického pre danú doménu (Modely DSL) môže zvýšiť zapojenie používateľov tým, že poskytuje špecializované interakcie relevantné z hľadiska kontextu. Ide o model trénovaný alebo doladený tak, aby rozumel textu z konkrétneho odboru, odvetvia alebo predmetnej oblasti a dokázal ho generovať. Možnosti využitia modelu DSL siahajú od jeho trénovania od základov až po použitie už existujúcich modelov prostredníctvom SDK a API. Ďalšou možnosťou je dolaďovanie, pri ktorom sa existujúci predtrénovaný model prispôsobí konkrétnej doméne.

## Prispôsobenie: použitie dolaďovania

O dolaďovaní sa často uvažuje vtedy, keď predtrénovaný model nedosahuje požadované výsledky v špecializovanej doméne alebo pri konkrétnej úlohe.

Zdravotnícke otázky sú napríklad zložité a vyžadujú si veľa kontextu. Keď zdravotnícky pracovník stanovuje diagnózu, vychádza z rôznych faktorov, ako sú životný štýl alebo už existujúce ochorenia, a na jej overenie sa môže opierať aj o najnovšie odborné lekárske časopisy. V takýchto zložitých situáciách nemožno všeobecnú chatovaciu aplikáciu využívajúcu AI považovať za spoľahlivý zdroj.

### Scenár: zdravotnícka aplikácia

Predstavte si chatovaciu aplikáciu navrhnutú na pomoc zdravotníckym pracovníkom, ktorá poskytuje rýchly prístup k liečebným postupom, informáciám o liekových interakciách alebo najnovším výsledkom výskumu.

Všeobecný model môže postačovať na zodpovedanie základných zdravotníckych otázok alebo poskytnutie všeobecných rád, no môže mať problémy s týmito úlohami:

- **Veľmi špecifické alebo zložité prípady**. Neurológ sa môže aplikácie napríklad opýtať: „Aké sú v súčasnosti najlepšie postupy pri liečbe farmakorezistentnej epilepsie u detských pacientov?“
- **Nedostatočné zohľadnenie najnovšieho vývoja**. Všeobecný model môže mať problém poskytnúť aktuálnu odpoveď, ktorá zahŕňa najnovšie pokroky v neurológii a farmakológii.

V takýchto prípadoch môže dolaďovanie modelu pomocou špecializovaného zdravotníckeho súboru údajov výrazne zlepšiť jeho schopnosť riešiť tieto zložité zdravotnícke otázky presnejšie a spoľahlivejšie. Vyžaduje si to prístup k rozsiahlemu a relevantnému súboru údajov, ktorý odráža výzvy a otázky špecifické pre danú doménu.

## Hľadiská kvalitného chatovacieho zážitku využívajúceho AI

V tejto časti sú uvedené kritériá „kvalitných“ chatovacích aplikácií. Patria medzi ne zhromažďovanie využiteľných metrík a dodržiavanie rámca zodpovedného využívania technológie AI.

### Kľúčové metriky

Na udržanie vysokej kvality fungovania aplikácie je nevyhnutné sledovať kľúčové metriky a hľadiská. Tieto merania pomáhajú zabezpečiť funkčnosť aplikácie a zároveň posudzovať kvalitu modelu AI aj používateľský zážitok. Nižšie je uvedený zoznam základných metrík, metrík AI a metrík používateľského zážitku, ktoré treba zvážiť.

| Metrika                        | Definícia                                                                                                             | Hľadiská pre vývojára chatovacej aplikácie                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Dostupnosť**                    | Meria čas, počas ktorého je aplikácia v prevádzke a prístupná používateľom.                                              | Ako minimalizujete prestoje?                                           |
| **Čas odozvy**             | Čas, za ktorý aplikácia odpovie na otázku používateľa.                                                          | Ako môžete optimalizovať spracovanie otázok a skrátiť čas odozvy?           |
| **Presnosť**                 | Pomer skutočne pozitívnych predikcií k celkovému počtu pozitívnych predikcií                                     | Ako overíte presnosť svojho modelu?                        |
| **Úplnosť (Citlivosť)**      | Pomer skutočne pozitívnych predikcií k skutočnému počtu pozitívnych prípadov                                               | Ako budete merať a zlepšovať úplnosť?                                  |
| **Skóre F1**                  | Harmonický priemer presnosti a úplnosti, ktorý vyvažuje kompromis medzi týmito dvoma metrikami.                                   | Aké je vaše cieľové skóre F1? Ako vyvážite presnosť a úplnosť?  |
| **Perplexita**                | Meria, do akej miery sa rozdelenie pravdepodobností predikované modelom zhoduje so skutočným rozdelením údajov. | Ako minimalizujete perplexitu?                                         |
| **Metriky spokojnosti používateľov** | Merajú, ako používatelia vnímajú aplikáciu. Často sa získavajú prostredníctvom prieskumov.                                     | Ako často budete zhromažďovať spätnú väzbu od používateľov? Ako sa na jej základe prispôsobíte? |
| **Miera chybovosti**                | Miera, akou model nesprávne porozumie vstupu alebo vytvorí nesprávny výstup.                                                 | Aké stratégie používate na zníženie chybovosti?               |
| **Cyklus opätovného trénovania**         | Frekvencia aktualizácie modelu s cieľom začleniť nové údaje a poznatky.                                    | Ako často budete model znova trénovať? Čo spustí cyklus opätovného trénovania?   |
| **Detekcia anomálií**         | Nástroje a techniky na identifikáciu nezvyčajných vzorcov, ktoré nezodpovedajú očakávanému správaniu.                        | Ako budete reagovať na anomálie?                                        |

### Zavádzanie postupov zodpovednej AI do chatovacích aplikácií

Prístup spoločnosti Microsoft k zodpovednej AI vymedzuje šesť zásad, ktorými by sa mal riadiť vývoj a používanie AI. Nižšie sú uvedené tieto zásady, ich definície a hľadiská, ktoré by mal zvážiť vývojár chatovacej aplikácie, spolu s dôvodmi, prečo ich treba brať vážne.

| Zásady             | Definícia spoločnosti Microsoft                                | Hľadiská pre vývojára chatovacej aplikácie                                      | Prečo je to dôležité                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Spravodlivosť               | Systémy umelej inteligencie by mali zaobchádzať so všetkými ľuďmi spravodlivo.            | Zabezpečte, aby chatovacia aplikácia nediskriminovala na základe údajov o používateľoch.  | Pomáha budovať dôveru a inkluzívnosť medzi používateľmi a predchádza právnym dôsledkom.                |
| Spoľahlivosť a bezpečnosť | Systémy umelej inteligencie by mali fungovať spoľahlivo a bezpečne.        | Zaveďte testovanie a bezpečnostné mechanizmy na minimalizovanie chýb a rizík.         | Zabezpečuje spokojnosť používateľov a predchádza možnej ujme.                                 |
| Ochrana súkromia a bezpečnosť   | Systémy umelej inteligencie by mali byť bezpečné a rešpektovať súkromie.      | Zaveďte dôkladné šifrovanie a opatrenia na ochranu údajov.              | Na ochranu citlivých údajov používateľov a zabezpečenie súladu so zákonmi o ochrane súkromia.                         |
| Inkluzívnosť          | Systémy umelej inteligencie by mali umožňovať zapojenie všetkých ľudí. | Navrhnite používateľské rozhranie/a používateľský zážitok, ktoré sú prístupné a ľahko použiteľné pre rôznorodé publikum. | Zabezpečuje, že aplikáciu dokáže efektívne používať širší okruh ľudí.                   |
| Transparentnosť           | Systémy umelej inteligencie by mali byť zrozumiteľné.                  | Poskytnite jasnú dokumentáciu a vysvetlenie odpovedí umelej inteligencie.            | Používatelia budú systému s väčšou pravdepodobnosťou dôverovať, ak dokážu pochopiť, ako sa prijímajú rozhodnutia. |
| Zodpovednosť         | Za systémy umelej inteligencie by mali niesť zodpovednosť ľudia.          | Stanovte jasný postup na kontrolu a zlepšovanie rozhodnutí umelej inteligencie.     | Umožňuje priebežné zlepšovanie a nápravné opatrenia v prípade chýb.               |

## Zadanie

Pozrite si [zadanie](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Prevedie vás sériou cvičení – od zadania prvých pokynov do chatu až po klasifikáciu a sumarizáciu textu a ďalšie úlohy. Všimnite si, že zadania sú dostupné v rôznych programovacích jazykoch!

## Skvelá práca! Pokračujte v objavovaní

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej umelej inteligencii](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej si prehlbujte svoje znalosti generatívnej umelej inteligencie!

Prejdite na lekciu 8 a zistite, ako môžete začať [vytvárať vyhľadávacie aplikácie](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->