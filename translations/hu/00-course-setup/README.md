# Első lépések a tanfolyamon

Nagyon örülünk, hogy elkezded ezt a tanfolyamot, és kíváncsian várjuk, milyen ötleteket ad majd a Generatív MI ahhoz, hogy mit építs!

A sikered érdekében ezen az oldalon megtalálod a beállítás lépéseit, a technikai követelményeket és azt, hol kérhetsz segítséget, ha szükséged van rá.

## Beállítási lépések

A tanfolyam elkezdéséhez el kell végezned a következő lépéseket.

Először válaszd ki, hol fog futni a **modell** ed. Ha a Python a laptopodon fut, attól még
nem lesz automatikusan offline egy lecke: a felhőalapú példák továbbra is kéréseket küldenek a
beállított szolgáltatónak. A modell kiválasztása vagy egy üzembe helyezés kifizetése előtt tekintsd meg a [szolgáltatók és életciklusok útmutatóját](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Célod | Kiindulási pont |
| --- | --- |
| Microsoft Foundry felhőmodellek használata | Kövesd a [felhőszolgáltató beállítási útmutatóját](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Minden modellhez szükség van egy üzembe helyezésre, egy engedélyezett hitelesítési módra és az életciklus ellenőrzésére. |
| API-kulcsok nélküli Foundry-erőforrás használata | Használd a [kulcs nélküli Lesson 06 Python-példát](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) vagy végezd el a Lesson 17 saját beállítását. A többi, kulcsot használó példát át kell alakítani; önmagában a CLI-be való bejelentkezés nem változtatja meg a hitelesítést. |
| Letöltött modell megvizsgálása a saját eszközödön | Kövesd a [Foundry Local szöveges diagnosztikát](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Ez egy opcionális előzetes ellenőrzés, nem pedig a felhőalapú laborok hat hónapra jóváhagyott helyettesítője. Futtasd natív módon, a Codespaces környezeten kívül. |

### 1. Forkold ezt a repót

[Forkold a teljes repót](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) a saját GitHub-fiókodba, hogy módosíthasd a kódot, és teljesíthesd a kihívásokat. Emellett [csillagozhatod (🌟) ezt a repót](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) is, így könnyebben megtalálod majd ezt és a kapcsolódó repókat.

### 2. Hozz létre egy codespace-et

A kód futtatása közbeni függőségi problémák elkerülése érdekében azt javasoljuk, hogy ezt a tanfolyamot a [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

A forkodban: **Code –> Codespaces –> New on main**

![Párbeszédpanel, amely gombokat jelenít meg egy codespace létrehozásához](../../../translated_images/hu/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adj hozzá egy titkos kulcsot az OpenAI-példákhoz

1. ⚙️ Fogaskerék ikon –> Command Palette –> Codespaces : Manage user secret –> Add a new secret.
2. Név OPENAI_API_KEY, illeszd be a kulcsodat, majd válaszd a Save lehetőséget.

A [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)esetében hagyd ki ezt az API-kulcsos lépést. A Python- és .NET-példák Microsoft Entra ID-bejelentkezést használnak egy Foundry-projekttel. Kövesd a lecke saját függőségi és környezeti beállításait, beleértve a Python 3.12 vagy újabb verzióját is (a 3.14.11 ajánlott) vagy a .NET 8 SDK-t, illetve annak újabb verzióját.

### 3. Mi következik?

| Ezt szeretném…          | Ugrás ide…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke elkezdése      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline munka        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Ismerkedés más tanulókkal | [Csatlakozz a Discordhoz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Hibaelhárítás


| Jelenség                                   | Megoldás                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Elakadt a konténer összeállítása > 10 perc            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | A terminál nem csatlakozott; kattints a **+** ➜ *bash*                    |
| `401 Unauthorized` lehetőségre az OpenAI-tól            | Hibás / lejárt `OPENAI_API_KEY`                                |
| A VS Code ezt mutatja: „Dev container mounting…”   | Frissítsd a böngészőlapot – a Codespaces időnként elveszíti a kapcsolatot   |
| Hiányzik a notebook kernelje                   | Notebook menü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Szerkeszd a `.env` fájlt**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például a VS Code-ban, a Notepad++-ban vagy bármely más szerkesztőben). Add hozzá a következő sorokat a fájlhoz, és cseréld le a helyőrzőket a Microsoft Foundry Models tényleges végpontjára és kulcsára (lásd [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) az útmutatót ezek megszerzéséhez):

   > **Megjegyzés:** Használd a [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) szolgáltatást a hosztolt modellekhez. [A Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) a modell API-kulcsai helyett Microsoft Entra ID-t használ; kövesd a leckéhez tartozó beállítási útmutatót.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Mentsd a fájlt**: Mentsd a módosításokat, majd zárd be a szövegszerkesztőt.

5. **Telepítés `python-dotenv`**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, hogy a környezeti változókat betöltsd a `.env` fájlból a Python-alkalmazásodba. A telepítéshez használd a következőt: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók betöltéséhez a `.env` fájlból:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Ennyi az egész! Sikeresen létrehoztál egy `.env` fájlt, hozzáadtad a Microsoft Foundry Models hitelesítő adatait, és betöltötted őket a Python-alkalmazásodba.

## Futtatás helyben a számítógépeden

A Python-példák helyi futtatásához [telepítsd a Python 3.14.11-et](https://www.python.org/downloads/release/python-31411/) és kövesd a [helyi beállítási útmutatót](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). A tanfolyamhoz legalább Python 3.12 szükséges. A Lesson 17 saját függőségeket használ; a .NET-es alternatívához a .NET 8 SDK vagy újabb verziója szükséges.

A repó használatához klónoznod kell:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Miután mindent letöltöttél, elkezdheted!

## Opcionális lépések

### A Miniconda telepítése

[A Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy könnyű telepítő, amellyel telepíthető a [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), a Python és néhány csomag.
Maga a Conda egy csomagkezelő, amely megkönnyíti a különböző Python- [**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok beállítását, illetve a köztük való váltást. Olyan csomagok telepítésénél is hasznos, amelyek nem érhetők el a `pip`.

Kövesd a [MiniConda telepítési útmutatót](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a beállításhoz.

A Miniconda telepítése után klónoznod kell a [repót](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ha ezt még nem tetted meg)

Használd a mellékelt `.devcontainer/environment.yml` fájlt. Ez a Conda
csatornáján elérhető legújabb Python `defaults` 3.14-es javítóverziót választja ki:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

A Conda kiadásai késhetnek a Python.org-hoz képest. A pontos Python 3.14.11-es kiadás használatához
kövesd a natív Pythonra vonatkozó lehetőséget a [helyi beállítási útmutatóban](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Ha egy leckének saját követelményfájlja van, hozz létre külön környezetet, és
az SDK-csomagok keverése helyett telepítsd az abban felsorolt követelményeket.

Ha mindezzel megvagy, létrehozhatod a Conda-környezetedet az alábbi parancsok parancssorban történő futtatásával/terminálban

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Probléma esetén tekintsd meg a [Conda-környezetek útmutatóját](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### A Visual Studio Code használata a Python-támogató bővítménnyel

Azt javasoljuk, hogy a tanfolyamhoz használd a [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) szerkesztőt, és telepítsd hozzá a [Python-támogató bővítményt](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Ez azonban csak ajánlás, nem kötelező feltétel.

> **Megjegyzés**: Ha a tanfolyam repóját a VS Code-ban nyitod meg, lehetőséged van konténerben beállítani a projektet. Erre a repóban található [speciális `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) könyvtár ad lehetőséget. Erről később bővebben.

> **Megjegyzés**: Miután klónozod és megnyitod a könyvtárat a VS Code-ban, a program automatikusan felajánlja egy Python-támogató bővítmény telepítését.

> **Megjegyzés**: Ha a VS Code felajánlja, hogy nyisd meg újra a repót egy konténerben, utasítsd ezt el, ha a helyben telepített Python-verziót szeretnéd használni.

### Jupyter használata böngészőben

A projekten a [Jupyter-környezetben](https://jupyter.org?WT.mc_id=academic-105485-koreyst) is dolgozhatsz, közvetlenül a böngésződben. A klasszikus Jupyter és a [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) egyaránt kellemes fejlesztői környezetet kínál olyan funkciókkal, mint az automatikus kiegészítés, a kódkiemelés stb.

A Jupyter helyi indításához nyisd meg a terminált/a parancssorban, lépj a tanfolyam könyvtárába, majd futtasd a következőt:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ezzel elindul egy Jupyter-példány, a hozzáférési URL pedig megjelenik a parancssori ablakban.

Az URL megnyitása után megjelenik a tanfolyam vázlata, és bármelyik `*.ipynb` fájlra navigálhatsz. Például: `08-building-search-applications/python/oai-solution.ipynb`.

### Futtatás konténerben

A számítógépen vagy Codespace-ben történő teljes beállítás alternatívájaként használhatsz egy [konténert](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). A tanfolyam repójában található speciális `.devcontainer` mappa lehetővé teszi, hogy a VS Code konténerben állítsa be a projektet. A Codespaces környezeten kívül ehhez telepíteni kell a Dockert, és őszintén szólva némi munkával jár, ezért ezt csak azoknak ajánljuk, akiknek van tapasztalatuk a konténerekkel.

A GitHub Codespaces használatakor az API-kulcsok biztonságos megőrzésének egyik legjobb módja a Codespace Secrets használata. További információért kövesd a [Codespaces-titkok kezeléséről szóló](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) útmutatót.


## Leckék és technikai követelmények

A tanfolyam „Learn” leckéi a Generatív MI fogalmait ismertetik, a „Build” leckék pedig gyakorlati kódpéldákat kínálnak **Python** és **TypeScript** nyelven, ahol ez lehetséges.

Számos programozási lecke az Azure OpenAI szolgáltatást használja a Microsoft Foundryban. Szükséged van Azure-
előfizetésre, egy jogosult modell üzembe helyezésére, valamint az adott példa által támogatott hitelesítési módra
. A modellhozzáférés, a régió, a kvóta és az életciklus változó lehet. Kövesd a
[szolgáltató beállítási útmutatóját](./03-providers.md?WT.mc_id=academic-105485-koreyst) , és ne
feltételezd, hogy minden erőforrás engedélyezi az API-kulcsokat, vagy hogy a katalógusban szereplő minden modell üzembe helyezhető.

Minden programozási leckéhez tartozik egy `README.md` fájl is, amelyben futtatás nélkül megtekintheted a kódot és a kimeneteket.

## Az Azure OpenAI Service első használata

Ha most használod először az Azure OpenAI szolgáltatást, kövesd ezt az útmutatót, amely bemutatja, hogyan kell [létrehozni és üzembe helyezni egy Azure OpenAI Service-erőforrást.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Az OpenAI API első használata

Ha most használod először az OpenAI API-t, kövesd az útmutatót, amely bemutatja, hogyan kell [létrehozni és használni az interfészt.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Ismerkedés más tanulókkal

Hivatalos [AI Community Discord-szerverünkön](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) csatornákat hoztunk létre, ahol megismerkedhetsz más tanulókkal. Ez remek lehetőség a kapcsolatépítésre más, hasonló gondolkodású vállalkozókkal, fejlesztőkkel, diákokkal és mindazokkal, akik szeretnének előrelépni a Generatív MI területén.

[![Csatlakozás a Discord-csatornához](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A projektcsapat is jelen lesz ezen a Discord-szerveren, hogy segítsen a tanulóknak.

## Közreműködés

Ez a tanfolyam nyílt forráskódú kezdeményezés. Ha fejlesztendő területet vagy problémát találsz, hozz létre egy [Pull Requestet](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) vagy jelents be egy [GitHub-problémát](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

. A projektcsapat nyomon követi az összes közreműködést. A nyílt forráskódú projektekhez való hozzájárulás nagyszerű módja annak, hogy építsd a karrieredet a Generatív MI területén.

A legtöbb közreműködéshez el kell fogadnod egy Közreműködői Licencszerződést ((CLA),) amelyben kijelented, hogy jogosult vagy az általad beküldött közreműködés felhasználási jogait megadni nekünk, és ezt ténylegesen meg is teszed. Részletekért látogass el a következő webhelyre: [CLA, a Közreműködői Licencszerződés webhelye](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Fontos: a repó szövegének fordításakor ne használj gépi fordítást. A közösség ellenőrzi majd a fordításokat, ezért csak olyan nyelvre vállalj fordítást, amelyet jól ismersz.

Pull Request beküldésekor egy CLA-bot automatikusan megállapítja, hogy szükséges-e CLA-t megadnod, és ennek megfelelően jelöli meg a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesd a bot utasításait. Ezt csak egyszer kell megtenned az összes olyan repóban, amely a CLA-nkat használja.

Ez a projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). További információért olvasd el a magatartási kódex GYIK-jét, vagy vedd fel a kapcsolatot a következővel: [E-mail az opencode címére](mailto:opencode@microsoft.com) ha további kérdésed vagy megjegyzésed van.

## Kezdjünk hozzá

Most, hogy megtette a kurzus elvégzéséhez szükséges lépéseket, kezdjük egy [bevezetéssel a generatív MI és az LLM-ek világába](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->