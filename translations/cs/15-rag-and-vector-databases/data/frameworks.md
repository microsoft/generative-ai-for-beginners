# Frameworky neuronových sítí

Jak už jsme se dozvěděli, abychom mohli efektivně trénovat neuronové sítě, musíme dělat dvě věci:

* Provádět operace s tenzory, např. násobit, sčítat a počítat některé funkce, jako je sigmoid nebo softmax
* Počítat gradienty všech výrazů, abychom mohli provádět optimalizaci sestupem gradientu



Zatímco `numpy` knihovna dokáže provádět první část, k výpočtu gradientů potřebujeme nějaký mechanismus. V našem frameworku, který jsme vyvinuli v předchozí části, jsme museli ručně naprogramovat všechny derivační funkce uvnitř `backward` metody, která provádí zpětnou propagaci. Ideálně by nám framework měl umožnit počítat gradienty *libovolného výrazu* , který dokážeme definovat.

Další důležitou věcí je možnost provádět výpočty na GPU nebo na jiných specializovaných výpočetních jednotkách, jako je TPU. Trénování hlubokých neuronových sítí vyžaduje *velké množství* výpočtů a možnost paralelizovat je na GPU je velmi důležitá.

> ✅ Termín „paralelizovat“ znamená rozdělit výpočty mezi více zařízení.

V současnosti jsou dvěma nejoblíbenějšími frameworky pro neuronové sítě TensorFlow a PyTorch. Oba poskytují nízkoúrovňové API pro práci s tenzory na CPU i GPU. Kromě nízkoúrovňového API mají také vysokoúrovňové API, která se nazývají Keras, respektive PyTorch Lightning.

Nízkoúrovňové API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Vysokoúrovňové API| Keras| PyTorch

**Nízkoúrovňová API** v obou frameworcích umožňují vytvářet takzvané **výpočetní grafy**. Tento graf určuje, jak vypočítat výstup (obvykle ztrátovou funkci) pro zadané vstupní parametry; pokud je k dispozici GPU, lze výpočet provést na něm. Existují funkce pro derivování tohoto výpočetního grafu a výpočet gradientů, které lze následně použít k optimalizaci parametrů modelu.

**Vysokoúrovňová API** pohlížejí na neuronové sítě v podstatě jako na **posloupnost vrstev**, a výrazně usnadňují sestavování většiny neuronových sítí. Trénování modelu obvykle vyžaduje přípravu dat a následné zavolání `fit` funkce, která úlohu provede.

Vysokoúrovňové API umožňuje velmi rychle sestavit běžné neuronové sítě, aniž byste se museli zabývat spoustou detailů. Nízkoúrovňové API zároveň nabízí mnohem větší kontrolu nad procesem trénování, a proto se hojně používá ve výzkumu při práci s novými architekturami neuronových sítí.

Je také důležité vědět, že obě API můžete používat společně. Například můžete pomocí nízkoúrovňového API vyvinout vlastní architekturu vrstvy neuronové sítě a pak ji použít ve větší síti sestavené a natrénované pomocí vysokoúrovňového API. Nebo můžete definovat síť pomocí vysokoúrovňového API jako posloupnost vrstev a poté k optimalizaci použít vlastní nízkoúrovňovou trénovací smyčku. Obě API používají stejné základní koncepty a jsou navržena tak, aby spolu dobře fungovala.

## Studium

V tomto kurzu nabízíme většinu obsahu pro PyTorch i TensorFlow. Můžete si zvolit framework, který vám vyhovuje, a projít si pouze odpovídající zápisníky. Pokud si nejste jistí, který framework zvolit, přečtěte si na internetu diskuse o tématu **PyTorch vs. TensorFlow**. Pro lepší porozumění se můžete podívat na oba frameworky.

Kde je to možné, budeme kvůli jednoduchosti používat vysokoúrovňová API. Domníváme se však, že je důležité pochopit, jak neuronové sítě fungují od základů, a proto začneme prací s nízkoúrovňovým API a tenzory. Pokud se ale chcete rychle pustit do práce a nechcete věnovat mnoho času studiu těchto podrobností, můžete tuto část přeskočit a přejít rovnou k zápisníkům s vysokoúrovňovým API.

## ✍️ Cvičení: Frameworky

Pokračujte ve studiu v následujících zápisnících:

Nízkoúrovňové API | Zápisník TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
Vysokoúrovňové API| Keras | *PyTorch Lightning*

Po zvládnutí frameworků si zopakujme pojem přeučení.

# Přeučení

Přeučení je v oblasti strojového učení mimořádně důležitý pojem a je velmi důležité mu správně porozumět!

Uvažujme následující úlohu: aproximovat 5 bodů (znázorněných pomocí `x` na grafech níže):

!lineární | přeučený
-------------------------|--------------------------
**Lineární model, 2 parametry** | **Nelineární model, 7 parametrů**
Chyba na trénovacích datech = 5,3 | Chyba na trénovacích datech = 0
Chyba na validačních datech = 5,1 | Chyba na validačních datech = 20

* Vlevo vidíme dobrou aproximaci přímkou. Počet parametrů je přiměřený, takže model správně zachycuje podstatu rozložení bodů.
* Vpravo je model příliš výkonný. Protože máme pouze 5 bodů a model má 7 parametrů, může se přizpůsobit tak, aby procházel všemi body, a chyba na trénovacích datech tak bude 0. Modelu to však brání pochopit správný vzor v datech, takže chyba na validačních datech je velmi vysoká.

Je velmi důležité najít správnou rovnováhu mezi složitostí modelu (počtem parametrů) a počtem trénovacích vzorků.

## Proč dochází k přeučení

  * Nedostatek trénovacích dat
  * Příliš výkonný model
  * Příliš mnoho šumu ve vstupních datech

## Jak odhalit přeučení

Jak je vidět na výše uvedeném grafu, přeučení lze odhalit podle velmi nízké chyby na trénovacích datech a vysoké chyby na validačních datech. Během trénování obvykle pozorujeme, že chyba na trénovacích i validačních datech nejprve klesá, ale pak může v určitém okamžiku chyba na validačních datech přestat klesat a začít růst. To bude známkou přeučení a ukazatelem toho, že bychom v tomto okamžiku měli trénování nejspíš zastavit (nebo alespoň uložit snímek modelu).

přeučení

## Jak předcházet přeučení

Pokud vidíte, že dochází k přeučení, můžete udělat jednu z následujících věcí:

 * Zvětšit množství trénovacích dat
 * Snížit složitost modelu
 * Použít některou z metod regularizace, například Dropout, kterému se budeme věnovat později.

## Přeučení a kompromis mezi vychýlením a rozptylem

Přeučení je vlastně případ obecnějšího statistického problému, kterému se říká kompromis mezi vychýlením a rozptylem. Pokud zvážíme možné zdroje chyby v našem modelu, můžeme rozlišit dva typy chyb:

* **Chyby způsobené vychýlením** vznikají tehdy, když náš algoritmus nedokáže správně zachytit vztah mezi trénovacími daty. Příčinou může být, že náš model není dostatečně výkonný (**nedostatečné přizpůsobení**).
* **Chyby způsobené rozptylem**, vznikají, když model aproximuje šum ve vstupních datech místo smysluplného vztahu (**přeučení**).

Během trénování se chyba způsobená vychýlením snižuje (jak se náš model učí aproximovat data), zatímco chyba způsobená rozptylem roste. Je důležité trénování zastavit, ať už ručně (když zjistíme přeučení) nebo automaticky (zavedením regularizace) – abychom přeučení zabránili.

## Závěr

V této lekci jste se dozvěděli o rozdílech mezi různými API dvou nejoblíbenějších frameworků pro umělou inteligenci, TensorFlow a PyTorch. Kromě toho jste se seznámili s velmi důležitým tématem: přeučením.

## 🚀 Výzva

V přiložených zápisnících najdete na konci „úlohy“; projděte si zápisníky a úlohy vypracujte.

## Opakování a samostatné studium

Proveďte průzkum následujících témat:

- TensorFlow
- PyTorch
- Přeučení

Položte si následující otázky:

- Jaký je rozdíl mezi TensorFlow a PyTorch?
- Jaký je rozdíl mezi přeučením a nedostatečným přizpůsobením?

## Zadání

V tomto laboratorním cvičení máte vyřešit dvě klasifikační úlohy pomocí plně propojených sítí s jednou a více vrstvami v PyTorchi nebo TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->