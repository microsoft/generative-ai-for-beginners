# Helyi beállítás 🖥️

**Ezt az útmutatót kövesd, ha inkább mindent a saját laptopodon futtatnál.**   
Két lehetőség közül választhatsz: **(A) natív Python + virtuális környezet** vagy **(B) VS Code fejlesztői konténer Dockerrel**.  
Válaszd azt, amelyik egyszerűbbnek tűnik – mindkettő ugyanazokhoz a leckékhez vezet.

## 1. Előfeltételek

| Eszköz               | Verzió / Megjegyzések                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ajánlott; legalább Python 3.12 szükséges |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) a 6–9. és a 11. lecke TypeScript-példáihoz |
| **Git**            | Legújabb (az Xcode része / Git for Windows / Linux csomagkezelője)                   |
| **VS Code**        | Nem kötelező, de ajánlott <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Kizárólag* a B lehetőséghez. Ingyenesen telepíthető: <https://docs.docker.com/desktop/>                |

> 💡 **Tipp** – Ellenőrizd az eszközöket egy terminálban:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

A TypeScript-példákhoz ellenőrizd a `node --version` függőségek telepítése előtt. Minden mintakönyvtárban futtasd a következőt `npm ci`, `npm run build`, majd a következőt `npm start`. Használd a mellékelt TypeScript 5 fordítót: a példák a `ts-node`használják, amelyhez olyan fordító-API szükséges, amelyet a TypeScript 7 nem biztosít.

A Python-projekt hibajavításokat és biztonsági frissítéseket biztosít a Python 3.14-hez. A Python
3.12 és 3.13 továbbra is kap biztonsági frissítéseket, de új környezethez
nem ezeket ajánljuk kiindulásként. A megfelelő értelmező kiválasztásakor nézd meg a [Python-verziók támogatási állapotát](https://devguide.python.org/versions/)
.

A javasolt verzióval kezdj, és ne feltételezd, hogy egy újabb Python-kiadáshoz már
minden leckéhez rendelkezésre állnak a csomagok. A 20. leckében használt FAISS-könyvtárhoz
külön, a Python-verziódhoz és az operációs rendszeredhez készült verzió szükséges.

## 2. A lehetőség – Natív Python (leggyorsabb)

### 1. lépés: A tárház klónozása

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. lépés: Virtuális környezet létrehozása és aktiválása

Először futtasd a következőt `python --version` hogy ellenőrizd, melyik értelmezőt használja a terminálod.
Ha egy meglévő környezetet frissítesz, hozz létre újat az újabb
Python-telepítéssel a régi környezet másolása helyett. A virtuális környezet
elkülöníti ennek a kurzusnak a csomagjait más projektekétől.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ A parancssor elején most ennek kell megjelennie: (.venv)– ez azt jelenti, hogy a környezetben vagy.

### 3. lépés: Függőségek telepítése

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ha egy leckének saját `requirements.txt`fájlja van, hozz létre külön virtuális környezetet
ahhoz a leckéhez, és inkább ezt a fájlt telepítsd. Így az SDK-verziók együtt maradnak;
például a 17. lecke külön rögzített Agent Framework-veremcsomagot használ.

Ugorj a 3. szakaszhoz: [API-kulcsok](#3-add-your-api-keys)

## 2. B lehetőség – VS Code fejlesztői konténer (Docker)

Ezt a tárházat és kurzust egy [fejlesztői konténerrel](https://containers.dev?WT.mc_id=academic-105485-koreyst) állítottuk be, amely tartalmazza az Universal-lemezkép .NET-, Node.js- és Java-eszközeit, és a Python 3.14.11-et választja. A konfiguráció itt található: `.devcontainer/devcontainer.json`. Jegyzetfüzet megnyitásakor válaszd ki a **Python (GenAI-kurzus)** kernelét.

>**Miért ezt válaszd?**
>A Codespaces-szel azonos környezet; nincsenek eltérő függőségverziók.

### 0. lépés: Kiegészítők telepítése

Docker Desktop – ellenőrizd, hogy ```docker --version``` működik-e.
VS Code Remote – Containers bővítmény (Azonosító: ms-vscode-remote.remote-containers).

### 1. lépés: A tárház megnyitása a VS Code-ban

Fájl ▸ Mappa megnyitása… → generative-ai-for-beginners

A VS Code felismeri a .devcontainer mappát,/ és megjeleníti a felugró kérdést.

### 2. lépés: Újranyitás a konténerben

Kattints az „Újranyitás a konténerben” lehetőségre. Az első összeállítás több percig is eltarthat, amíg települ a Python és a kurzus csomagjai.
Amikor megjelenik a terminál parancssora, már a konténerben vagy.

## 2. C lehetőség – Miniconda

[A Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy kis méretű telepítő, amellyel telepíthető a [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), a Python, valamint néhány csomag.
Maga a Conda egy csomagkezelő, amellyel egyszerűen beállíthatók és válthatók a különböző Python- [**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok. Olyan csomagok telepítéséhez is hasznos, amelyek nem érhetők el a következőn keresztül: `pip`.

### 0. lépés: A Miniconda telepítése

Kövesd a [MiniConda telepítési útmutatót](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a beállításhoz.

```bash
conda --version
```

### 1. lépés: Virtuális környezet létrehozása

Használd a tárház gyökérkönyvtárában található `.devcontainer/environment.yml` fájlt.

### 2. lépés: A környezetfájl kitöltése

A fájl a Conda `defaults`
csatornáján elérhető legújabb Python 3.14-es javítóverziót választja. A Conda-csomagok később jelenhetnek meg, mint a Python.org kiadása; használd az A lehetőséget,
ha azonnal a pontos Python 3.14.11-es értelmezőre van szükséged.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. lépés: Conda-környezet létrehozása

Futtasd az alábbi parancsokat a parancssori/terminálban

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ha problémába ütközöl, tekintsd meg a [Conda-környezetek útmutatóját](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. D lehetőség – Hagyományos Jupyter / Jupyter Lab (a böngésződben)

> **Kinek szól??**  
> Bárkinek, aki szereti a klasszikus Jupyter felületet, vagy VS Code nélkül szeretne jegyzetfüzeteket futtatni.  

### 1. lépés: Ellenőrizd, hogy telepítve van-e a Jupyter

A Jupyter helyi indításához nyisd meg a/parancssort, lépj a kurzus könyvtárába, majd futtasd a következőt:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ez elindít egy Jupyter-példányt, és a hozzáférési URL megjelenik a parancssori ablakban.

Az URL megnyitása után meg kell jelennie a kurzus áttekintésének, ahonnan bármelyik `*.ipynb` fájlhoz elnavigálhatsz. Például: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API-kulcsok hozzáadása

Bármilyen alkalmazás készítésekor fontos az API-kulcsok biztonságos tárolása. Javasoljuk, hogy ne tárolj API-kulcsokat közvetlenül a kódban. Ezeknek az adatoknak egy nyilvános tárházba történő feltöltése biztonsági problémákhoz, sőt akár nem kívánt költségekhez is vezethet, ha illetéktelenek használják fel őket.
Az alábbiakban lépésről lépésre bemutatjuk, hogyan hozhatsz létre egy `.env` fájlt Pythonhoz, és hogyan adhatod hozzá a Microsoft Foundry Models hitelesítő adatait:

> **Megjegyzés:** Ez az útmutató a következőt használja: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [A 17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ugyanazt a minimális Python-verziót használja, de modell-API-kulcsok helyett Microsoft Entra ID-hitelesítést; kövesd a lecke saját beállítási útmutatóját. Teljesen offline szeretnél dolgozni? Lásd: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Lépj a projekt könyvtárába**: Nyisd meg a terminált vagy a parancssort, és lépj a projekt gyökérkönyvtárába, ahol létre szeretnéd hozni a `.env` fájlt.

   ```bash
   cd path/to/your/project
   ```

2. **Hozd létre a `.env` fájlt**: A választott szövegszerkesztővel hozz létre egy új, ilyen nevű fájlt: `.env`. Parancssor használata esetén az alábbi paranccsal hozhatod létre `touch` (Unix-alapú rendszereken) vagy a következővel `echo` (Windowson):

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Szerkeszd a `.env` fájlt**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például VS Code-ban, Notepad++-ban vagy bármely más szerkesztőben). Add hozzá az alábbi sorokat, és cseréld le a helyőrzőket a Microsoft Foundry-projekted tényleges végpontjára és API-kulcsára:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **A fájl mentése**: Mentsd a módosításokat, majd zárd be a szövegszerkesztőt.

5. **Telepítsd a `python-dotenv`**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, hogy a környezeti változókat betölthesd a `.env` fájlból a Python-alkalmazásodba. A következő paranccsal telepítheted: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók `.env` fájlból történő betöltéséhez:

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

🔐 Soha ne töltsd fel a .env fájlt – már szerepel a .gitignore fájlban.
A szolgáltatók teljes útmutatói itt találhatók: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mi következik?

| Ezt szeretném…          | Ugrás ide…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke elkezdése      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Találkozás más tanulókkal | [Csatlakozz a Discordhoz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Hibaelhárítás

| Jelenség                                   | Megoldás                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Add hozzá a Pythont a PATH-hoz, vagy a telepítés után nyisd meg újra a terminált            |
| `pip` nem sikerül a wheel-fájlok összeállítása (Windows)       | `pip install --upgrade pip setuptools wheel` majd próbáld újra.        |
| `ModuleNotFoundError: dotenv`             | Futtasd a következőt `pip install -r requirements.txt` (a környezet nincs telepítve).   |
| A Docker-összeállítás nem sikerül *Nincs több szabad hely*        | Docker Desktop ▸ *Beállítások* ▸ *Erőforrások* → növeld a lemez méretét. |
| A VS Code folyton az újranyitást kéri         | Lehet, hogy mindkét lehetőség aktív; válaszd az egyiket: (virtuális környezet **vagy** konténer)|
| OpenAI 401-es / 429-es hibák                   | Ellenőrizd az `OPENAI_API_KEY` értékét és a / kérések sebességkorlátait.             |
| A Conda nem találja a kért Python-verziót    | Ellenőrizd, hogy a kiválasztott csatornán mely verziók érhetők el, vagy használd az A lehetőséget a Python.org-kiadáshoz. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->