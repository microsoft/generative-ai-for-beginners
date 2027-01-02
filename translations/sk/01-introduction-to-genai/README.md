# Úvod do generatívnej AI a veľkých jazykových modelov

[![Úvod do generatívnej AI a veľkých jazykových modelov](../../../translated_images/sk/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

Generatívna AI je umelá inteligencia schopná vytvárať text, obrázky a ďalšie typy obsahu. Jej fantastickou vlastnosťou je, že sprístupňuje AI každému: môže ju používať ktokoľvek, stačí zadať textový prompt, teda vetu napísanú v prirodzenom jazyku. Na to, aby ste dosiahli niečo užitočné, sa nemusíte učiť jazyk ako Java alebo SQL. Stačí použiť vlastný jazyk, opísať, čo chcete, a model AI vám navrhne riešenie. Možnosti využitia a dosah sú obrovské: za pár sekúnd môžete písať alebo porozumieť správam, vytvárať aplikácie a robiť oveľa viac.

V tomto učebnom programe preskúmame, ako náš startup využíva generatívnu AI na otváranie nových možností vo vzdelávaní a ako riešime nevyhnutné výzvy spojené so spoločenskými dôsledkami jej využívania a s obmedzeniami tejto technológie.

## Úvod

V tejto lekcii sa budeme venovať:

- Úvodu do obchodného scenára: nášmu nápadu na startup a jeho poslaniu.
- Generatívnej AI a tomu, ako sme sa dostali k súčasnému stavu technológií.
- Vnútornému fungovaniu veľkého jazykového modelu.
- Hlavným schopnostiam a praktickým možnostiam využitia veľkých jazykových modelov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete rozumieť:

- Čo je generatívna AI a ako fungujú veľké jazykové modely.
- Ako môžete využívať veľké jazykové modely na rôzne účely so zameraním na scenáre vo vzdelávaní.

## Scenár: náš vzdelávací startup

Generatívna umelá inteligencia (AI) predstavuje vrchol technológie AI a posúva hranice toho, čo sa kedysi považovalo za nemožné. Modely generatívnej AI majú rozličné schopnosti a možnosti využitia, no v tomto učebnom programe sa zameriame na to, ako prostredníctvom fiktívneho startupu menia vzdelávanie. Tento startup budeme nazývať _náš startup_. Náš startup pôsobí v oblasti vzdelávania a jeho ambiciózne poslanie znie:

> _zlepšiť dostupnosť vzdelávania na celom svete, zabezpečiť rovnaký prístup k nemu a poskytovať každému študentovi personalizované vzdelávacie skúsenosti podľa jeho potrieb_.

Tím nášho startupu si uvedomuje, že tento cieľ nedokážeme dosiahnuť bez využitia jedného z najmocnejších nástrojov modernej doby – veľkých jazykových modelov (LLM).

Očakáva sa, že generatívna AI zmení spôsob, akým sa dnes učíme a vyučujeme. Študenti budú mať k dispozícii virtuálnych učiteľov 24 hodín denne, ktorí im poskytnú množstvo informácií a príkladov, a učitelia budú môcť využívať inovatívne nástroje na hodnotenie študentov a poskytovanie spätnej väzby.

![Päť mladých študentov pozerajúcich sa na monitor – obrázok vytvorený pomocou DALLE2](../../../translated_images/sk/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Na úvod si definujme niekoľko základných pojmov a termínov, ktoré budeme používať v celom učebnom programe.

## Ako sme sa dostali ku generatívnej AI?

Napriek mimoriadnemu _nadšeniu_ vyvolanému nedávnymi oznámeniami o modeloch generatívnej AI sa táto technológia vyvíja už desaťročia a prvé výskumné snahy siahajú až do 60. rokov. Dnes už AI disponuje ľudskými kognitívnymi schopnosťami, napríklad schopnosťou viesť rozhovor, ako ukazujú napríklad [OpenAI ChatGPT](https://openai.com/chatgpt) alebo [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), ktorý pri konverzačnom vyhľadávaní na webe tiež používa model GPT.

Vráťme sa o krok späť. Prvé prototypy AI tvorili písané chatboty, ktoré sa opierali o znalostnú bázu zostavenú zo znalostí skupiny odborníkov a zaznamenanú v počítači. Odpovede zo znalostnej bázy sa vyhľadávali podľa kľúčových slov v zadanom texte.
Čoskoro sa však ukázalo, že takýto prístup založený na písaných chatbotoch sa nedá dobre rozširovať.

### Štatistický prístup k AI: strojové učenie

Zlom nastal v 90. rokoch, keď sa pri analýze textu začal uplatňovať štatistický prístup. Viedlo to k vývoju nových algoritmov – známych ako strojové učenie –, ktoré sa dokážu učiť vzory z údajov bez toho, aby boli výslovne naprogramované. Tento prístup umožňuje strojom simulovať porozumenie ľudskej reči: štatistický model sa trénuje na dvojiciach textov a označení, vďaka čomu dokáže klasifikovať neznámy vstupný text pomocou vopred definovaného označenia, ktoré vyjadruje zámer správy.

### Neurónové siete a moderní virtuálni asistenti

V posledných rokoch technologický pokrok v oblasti hardvéru, ktorý dokáže spracúvať väčšie množstvá údajov a zložitejšie výpočty, podporil výskum AI. Výsledkom bol vývoj pokročilých algoritmov strojového učenia známych ako neurónové siete alebo algoritmy hlbokého učenia.

Neurónové siete (a najmä rekurentné neurónové siete – RNN) výrazne zdokonalili spracovanie prirodzeného jazyka a umožnili zmysluplnejšie reprezentovať význam textu tým, že zohľadňujú kontext slova vo vete.

Práve táto technológia poháňala virtuálnych asistentov, ktorí sa objavili v prvom desaťročí nového storočia. Veľmi dobre rozumeli ľudskej reči, vedeli rozpoznať potrebu a vykonať príslušnú akciu – napríklad odpovedať pomocou vopred pripraveného scenára alebo využiť službu tretej strany.

### Generatívna AI v súčasnosti

Takto sme sa dostali k dnešnej generatívnej AI, ktorú možno považovať za podmnožinu hlbokého učenia.

![AI, ML, DL a generatívna AI](../../../translated_images/sk/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Po desaťročiach výskumu v oblasti AI prekonala obmedzenia RNN nová architektúra modelov s názvom _Transformer_ – dokáže spracovať oveľa dlhšie sekvencie textu. Transformery využívajú mechanizmus pozornosti, ktorý modelu umožňuje priradiť rôznu váhu vstupným údajom, teda „venovať viac pozornosti“ miestam s najdôležitejšími informáciami bez ohľadu na ich poradie v textovej sekvencii.

Väčšina nedávnych modelov generatívnej AI – známych aj ako veľké jazykové modely (LLM), keďže pracujú s textovými vstupmi a výstupmi – je založená práve na tejto architektúre. Zaujímavé na týchto modeloch, trénovaných na obrovskom množstve neoznačených údajov z rôznych zdrojov, ako sú knihy, články a webové stránky, je, že sa dajú prispôsobiť širokej škále úloh a dokážu vytvárať gramaticky správny text s náznakom tvorivosti. Nielenže výrazne zlepšili schopnosť strojov „porozumieť“ vstupnému textu, ale umožnili im aj vytvárať originálne odpovede v ľudskom jazyku.

## Ako fungujú veľké jazykové modely?

V nasledujúcej kapitole preskúmame rôzne typy modelov generatívnej AI. Zatiaľ sa však pozrime na to, ako fungujú veľké jazykové modely, so zameraním na modely OpenAI GPT (Generative Pre-trained Transformer) .

- **Tokenizér: prevod textu na čísla**: Veľké jazykové modely prijímajú text ako vstup a vytvárajú textový výstup. Keďže však ide o štatistické modely, pracujú oveľa lepšie s číslami než s textovými sekvenciami. Preto sa každý vstup pred spracovaním v jadre modelu najskôr upraví pomocou tokenizéra. Token je časť textu pozostávajúca z premenlivého počtu znakov, takže hlavnou úlohou tokenizéra je rozdeliť vstup na pole tokenov. Každému tokenu sa potom priradí index tokenu, teda celé číslo, ktoré kóduje pôvodnú časť textu.

![Príklad tokenizácie](../../../translated_images/sk/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Predpovedanie výstupných tokenov**: Model dokáže na základe n vstupných tokenov (pričom maximálna hodnota n sa líši podľa modelu)predpovedať jeden výstupný token. Tento token sa potom pridá na vstup v ďalšom kroku a okno sa rozšíri, čo zlepšuje používateľskú skúsenosť tým, že postupne vzniká (jedna alebo viac) viet ako odpoveď. Preto ste si možno pri práci s ChatGPT všimli, že sa niekedy zastaví uprostred vety.

- **Výber tokenu: rozdelenie pravdepodobnosti**: Model vyberá výstupný token podľa pravdepodobnosti, že sa objaví po aktuálnej textovej sekvencii. Model totiž na základe trénovania predpovedá rozdelenie pravdepodobnosti všetkých možných „nasledujúcich tokenov“. Z výsledného rozdelenia sa však vždy nevyberie token s najvyššou pravdepodobnosťou. Do výberu sa pridáva určitá miera náhodnosti, takže model sa správa nedeterministicky – pri rovnakom vstupe nedostaneme vždy úplne rovnaký výstup. Táto náhodnosť simuluje tvorivé myslenie a dá sa upraviť pomocou parametra modelu nazývaného teplota.

## Ako môže náš startup využívať veľké jazykové modely?

Keď už lepšie rozumieme vnútornému fungovaniu veľkého jazykového modelu, pozrime sa na praktické príklady najbežnejších úloh, ktoré dokáže dobre vykonávať, a na to, ako súvisia s naším obchodným scenárom.
Povedali sme, že hlavnou schopnosťou veľkého jazykového modelu je _vytvárať text od začiatku na základe textového vstupu napísaného v prirodzenom jazyku_.

Aký textový vstup a výstup máme na mysli?
Vstup veľkého jazykového modelu sa nazýva prompt a jeho výstup dokončenie. Tento pojem označuje mechanizmus, ktorým model vytvára ďalší token na doplnenie aktuálneho vstupu. Podrobne sa pozrieme na to, čo je prompt a ako ho navrhnúť tak, aby sme z modelu získali čo najviac. Zatiaľ si však povedzme, že prompt môže obsahovať:

- P **okyn** určujúci typ výstupu, ktorý od modelu očakávame. Niekedy môže tento pokyn obsahovať príklady alebo dodatočné údaje.

  1. Zhrnutie článku, knihy, recenzií produktov a ďalších textov, ako aj získavanie poznatkov z neštruktúrovaných údajov.
    
    ![Príklad sumarizácie](../../../translated_images/sk/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Tvorivé vymýšľanie nápadov a navrhovanie článku, eseje, zadania a ďalších textov.
      
     ![Príklad tvorivého písania](../../../translated_images/sk/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- O **tázku**, položenú formou rozhovoru s agentom.
  
  ![Príklad konverzácie](../../../translated_images/sk/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Časť **textu na doplnenie**, ktorá implicitne predstavuje žiadosť o pomoc s písaním.
  
  ![Príklad dopĺňania textu](../../../translated_images/sk/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Časť **kódu** spolu so žiadosťou o jeho vysvetlenie a zdokumentovanie alebo komentár so žiadosťou o vytvorenie kódu na vykonanie konkrétnej úlohy.
  
  ![Príklad programovania](../../../translated_images/sk/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Uvedené príklady sú pomerne jednoduché a nemajú predstavovať vyčerpávajúci prehľad schopností veľkých jazykových modelov. Majú ukázať možnosti využitia generatívnej AI, najmä, no nielen, vo vzdelávaní.

Výstup modelu generatívnej AI nie je dokonalý a niekedy sa jeho tvorivosť môže obrátiť proti nemu. Výsledkom môže byť kombinácia slov, ktorú človek vyhodnotí ako skreslenie reality, alebo urážlivý obsah. Generatívna AI nie je inteligentná – aspoň nie v širšom zmysle slova, ktorý zahŕňa kritické a tvorivé uvažovanie či emočnú inteligenciu. Nie je deterministická ani dôveryhodná, pretože nesprávne odkazy, obsah či tvrdenia môže skombinovať so správnymi informáciami a podať ich presvedčivo a sebavedomo. V nasledujúcich lekciách sa budeme venovať všetkým týmto obmedzeniam a pozrieme sa na možnosti, ako ich zmierniť.

## Zadanie

Vašou úlohou je zistiť viac o [generatívnej AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) a nájsť oblasť, v ktorej by ste ju dnes využili, hoci sa tam zatiaľ nepoužíva. V čom by sa jej dosah líšil od tradičného prístupu? Umožnila by vám robiť niečo, čo ste predtým nemohli, alebo by ste pracovali rýchlejšie? Napíšte 300-slovné zhrnutie o tom, ako by podľa vás vyzeral ideálny startup zameraný na AI. Zahrňte nadpisy ako „Problém“, „Ako by som využil AI“, „Dosah“ a prípadne aj podnikateľský plán.

Ak ste túto úlohu splnili, možno ste pripravení uchádzať sa o miesto v inkubátore spoločnosti Microsoft, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) ktorý ponúka kredity na Azure a OpenAI, mentoring a oveľa viac. Pozrite sa naň!

## Overenie znalostí

Ktoré tvrdenie o veľkých jazykových modeloch je pravdivé?

1. Zakaždým dostanete úplne rovnakú odpoveď.
1. Všetko robia dokonale: skvelo sčítavajú čísla, vytvárajú funkčný kód a podobne.
1. Odpoveď sa môže líšiť aj pri použití rovnakého promptu. Model je tiež výborný na vytvorenie prvého návrhu textu alebo kódu, ktorý však treba ďalej vylepšiť.

A: 3. LLM je nedeterministický, takže odpoveď sa mení. Jej variabilitu však môžete ovplyvniť nastavením teploty. Nemali by ste ani očakávať, že všetko urobí dokonale. Má vám uľahčiť náročnú prácu, čo často znamená, že vytvorí dobrý prvý návrh, ktorý môžete postupne vylepšovať.

## Výborne! Pokračujte ďalej

Po absolvovaní tejto lekcie si pozrite našu kolekciu [výučbových materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozvíjajte svoje znalosti o generatívnej AI!

Prejdite na lekciu 2, v ktorej sa pozrieme na to, ako [preskúmať a porovnať rôzne typy LLM](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->