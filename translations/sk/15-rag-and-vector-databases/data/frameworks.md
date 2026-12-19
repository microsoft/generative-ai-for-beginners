# Rámce neurónových sietí

Ako sme sa už naučili, aby sme mohli neurónové siete efektívne trénovať, musíme robiť dve veci:

* Pracovať s tenzormi, napríklad ich násobiť, sčítavať a počítať funkcie, ako sú sigmoid alebo softmax
* Vypočítať gradienty všetkých výrazov, aby sme mohli vykonávať optimalizáciu pomocou gradientného zostupu



Hoci `numpy` knižnica dokáže vykonať prvú časť, na výpočet gradientov potrebujeme nejaký mechanizmus. V rámci, ktorý sme vytvorili v predchádzajúcej časti, sme museli všetky derivačné funkcie programovať ručne vnútri metódy `backward` metóda, ktorá vykonáva spätné šírenie. V ideálnom prípade by nám rámec mal umožniť vypočítať gradienty *ľubovoľného výrazu* ktorý dokážeme definovať.

Ďalšou dôležitou vecou je možnosť vykonávať výpočty na GPU alebo iných špecializovaných výpočtových jednotkách, ako je TPU. Tréning hlbokých neurónových sietí si vyžaduje *veľa* výpočtov a možnosť paralelizovať ich na GPU je veľmi dôležitá.

> ✅ Pojem „paralelizovať“ znamená rozdeliť výpočty medzi viacero zariadení.

V súčasnosti sú dva najpopulárnejšie rámce pre neurónové siete TensorFlow a PyTorch. Oba poskytujú nízkoúrovňové API na prácu s tenzormi na CPU aj GPU. Okrem nízkoúrovňového API je k dispozícii aj vyššieúrovňové API, ktoré sa nazývajú Keras, respektíve PyTorch Lightning.

Nízkoúrovňové API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Vysokoúrovňové API| Keras| PyTorch

**Nízkoúrovňové API** v oboch rámcoch umožňujú vytvárať takzvané **výpočtové grafy**. Tento graf určuje, ako vypočítať výstup (zvyčajne stratovú funkciu) pre dané vstupné parametre. Ak je k dispozícii GPU, graf možno odoslať na výpočet na ňom. Existujú funkcie na derivovanie tohto výpočtového grafu a výpočet gradientov, ktoré potom možno použiť na optimalizáciu parametrov modelu.

**Vysokoúrovňové API** v podstate chápu neurónové siete ako **postupnosť vrstiev**, a výrazne uľahčujú zostavovanie väčšiny neurónových sietí. Tréning modelu zvyčajne vyžaduje prípravu dát a následné zavolanie funkcie `fit` na vykonanie tejto úlohy.

Vysokoúrovňové API umožňuje veľmi rýchlo zostaviť typické neurónové siete bez toho, aby ste sa museli zaoberať množstvom detailov. Nízkoúrovňové API zároveň poskytuje oveľa väčšiu kontrolu nad procesom trénovania, preto sa často používa vo výskume pri práci s novými architektúrami neurónových sietí.

Je tiež dôležité uvedomiť si, že obe API môžete používať súčasne. Môžete napríklad vytvoriť vlastnú architektúru vrstvy siete pomocou nízkoúrovňového API a potom ju použiť vo väčšej sieti zostavenej a trénovanej pomocou vysokoúrovňového API. Alebo môžete definovať sieť pomocou vysokoúrovňového API ako postupnosť vrstiev a potom na optimalizáciu použiť vlastnú nízkoúrovňovú tréningovú slučku. Obe API využívajú rovnaké základné koncepty a sú navrhnuté tak, aby spolu dobre fungovali.

## Výučba

V tomto kurze ponúkame väčšinu obsahu pre PyTorch aj TensorFlow. Môžete si vybrať preferovaný rámec a prejsť si iba príslušné notebooky. Ak si nie ste istí, ktorý rámec si vybrať, prečítajte si na internete diskusie o **PyTorch verzus TensorFlow**. Oba rámce si môžete aj sami vyskúšať, aby ste im lepšie porozumeli.

Všade, kde je to možné, budeme kvôli jednoduchosti používať vysokoúrovňové API. Myslíme si však, že je dôležité pochopiť fungovanie neurónových sietí od základov, preto na začiatku začneme pracovať s nízkoúrovňovým API a tenzormi. Ak však chcete rýchlo začať a nechcete venovať veľa času učeniu sa týchto detailov, môžete túto časť preskočiť a prejsť priamo k notebookom s vysokoúrovňovým API.

## ✍️ Cvičenia: rámce

Pokračujte v štúdiu v nasledujúcich notebookoch:

Nízkoúrovňové API | Notebook TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
Vysokoúrovňové API| Keras | *PyTorch Lightning*

Keď si osvojíme prácu s rámcami, zopakujme si pojem preučenie.

# Preučenie

Preučenie je mimoriadne dôležitý koncept v strojovom učení a je veľmi dôležité správne mu porozumieť!

Uvažujme nasledujúcu úlohu: aproximovať 5 bodov (znázornených pomocou `x` na grafoch nižšie):

!lineárny | preučený
-------------------------|--------------------------
**Lineárny model, 2 parametre** | **Nelineárny model, 7 parametrov**
Chyba na trénovacej množine = 5,3 | Chyba na trénovacej množine = 0
Chyba na validačnej množine = 5,1 | Chyba na validačnej množine = 20

* Vľavo vidíme dobrú aproximáciu pomocou priamky. Keďže počet parametrov je primeraný, model správne zachytí rozloženie bodov.
* Vpravo je model príliš výkonný. Keďže máme iba 5 bodov a model má 7 parametrov, dokáže sa prispôsobiť tak, aby prechádzal všetkými bodmi, a dosiahnuť tak nulovú chybu na trénovacej množine. Modelu to však bráni v pochopení správneho vzoru v dátach, takže chyba na validačnej množine je veľmi vysoká.

Je veľmi dôležité nájsť správnu rovnováhu medzi zložitosťou modelu (počtom parametrov) a počtom trénovacích vzoriek.

## Prečo dochádza k preučeniu

  * Nedostatok trénovacích dát
  * Príliš výkonný model
  * Príliš veľa šumu vo vstupných dátach

## Ako rozpoznať preučenie

Ako vidno z grafu vyššie, preučenie možno rozpoznať podľa veľmi nízkej chyby na trénovacej množine a vysokej chyby na validačnej množine. Počas trénovania zvyčajne pozorujeme, že chyby na trénovacej aj validačnej množine začínajú klesať. V určitom okamihu však chyba na validačnej množine môže prestať klesať a začať stúpať. To je známka preučenia a signál, že by sme v tomto bode mali pravdepodobne tréning zastaviť (alebo aspoň vytvoriť snímku modelu).

preučenie

## Ako predchádzať preučeniu

Ak zistíte, že dochádza k preučeniu, môžete urobiť jednu z nasledujúcich vecí:

 * Zvýšiť množstvo trénovacích dát
 * Znížiť zložitosť modelu
 * Použiť nejakú regularizačnú techniku, napríklad Dropout, ktorej sa budeme venovať neskôr.

## Preučenie a kompromis medzi vychýlením a rozptylom

Preučenie je v skutočnosti prípad všeobecnejšieho štatistického problému, ktorý sa nazýva kompromis medzi vychýlením a rozptylom. Ak zvážime možné zdroje chyby v našom modeli, môžeme rozlíšiť dva typy chýb:

* **Chyby spôsobené vychýlením** vznikajú, keď náš algoritmus nedokáže správne zachytiť vzťah medzi trénovacími dátami. Môže to byť dôsledkom toho, že náš model nie je dostatočne výkonný (**nedostatočné prispôsobenie**).
* **Chyby spôsobené rozptylom**, vznikajú, keď model namiesto zmysluplného vzťahu aproximuje šum vo vstupných dátach (**preučenie**).

Počas trénovania sa chyba spôsobená vychýlením znižuje (keď sa náš model učí aproximovať dáta), zatiaľ čo chyba spôsobená rozptylom rastie. Je dôležité tréning zastaviť, a to buď ručne (keď zistíme preučenie) alebo automaticky (zavedením regularizácie) – aby sme preučeniu predišli.

## Záver

V tejto lekcii ste sa dozvedeli o rozdieloch medzi rôznymi API dvoch najpopulárnejších rámcov umelej inteligencie, TensorFlow a PyTorch. Okrem toho ste sa oboznámili s veľmi dôležitou témou: preučením.

## 🚀 Výzva

V sprievodných notebookoch nájdete naspodku „úlohy“. Prejdite si notebooky a úlohy vypracujte.

## Opakovanie a samostatné štúdium

Preskúmajte nasledujúce témy:

- TensorFlow
- PyTorch
- Preučenie

Položte si nasledujúce otázky:

- Aký je rozdiel medzi TensorFlow a PyTorch?
- Aký je rozdiel medzi preučením a nedostatočným prispôsobením?

## Zadanie

V tomto laboratórnom cvičení máte vyriešiť dve klasifikačné úlohy pomocou plne prepojených sietí s jednou alebo viacerými vrstvami, a to s použitím PyTorch alebo TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->