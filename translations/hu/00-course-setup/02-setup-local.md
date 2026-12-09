# Helyi beállítás 🖥️

**Használd ezt az útmutatót, ha inkább mindent a saját laptopodon futtatnál.**   
Két lehetőséged van: **(A) natív Python + virtuális környezet** vagy **(B) VS Code Dev Container Dockerrel**.  
Válaszd azt, amelyik egyszerűbbnek tűnik—mindkettő ugyanazokhoz a leckékhez vezet.

## 1.  Előfeltételek

| Eszköz             | Verzió / Megjegyzések                                                                |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (szerezd be innen: <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) a 6–9. és 11. leckék TypeScript-példáihoz |
| **Git**            | Legújabb (az Xcode / Git for Windows / Linux csomagkezelő része)                   |
| **VS Code**        | Opcionális, de ajánlott <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Csak* a B lehetőséghez. Ingyenesen telepíthető: <https://docs.docker.com/desktop/>                |

> 💡 **Tipp** – Ellenőrizd az eszközöket egy terminálban:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

A TypeScript-példák esetében a függőségek telepítése előtt ellenőrizd a `node --version` értékét. Minden példakönyvtárban futtasd a következőt: `npm ci`, `npm run build` és `npm start`. Tartsd meg a mellékelt TypeScript 5 fordítót: a példák a `ts-node` elemet használják, amelyhez olyan fordító-API szükséges, amelyet a TypeScript 7 nem biztosít.

## 2.  A lehetőség – Natív Python (leggyorsabb)

### 1. lépés  A tároló klónozása

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. lépés Virtuális környezet létrehozása és aktiválása

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ A parancssornak most a (.venv) résszel kell kezdődnie—ez azt jelenti, hogy a környezeten belül vagy.

### 3. lépés Függőségek telepítése

```bash
pip install -r requirements.txt
```

Ugrás a 3. szakaszhoz: [API-kulcsok](#3-add-your-api-keys)

## 2. B lehetőség – VS Code Dev Container (Docker)

Ezt a tárolót és kurzust egy [fejlesztői konténerrel](https://containers.dev?WT.mc_id=academic-105485-koreyst) állítottuk be, amely univerzális futtatókörnyezetet biztosít a Python-, .NET-, Node.js- és Java-fejlesztéshez. A kapcsolódó konfigurációt a `devcontainer.json` fájl határozza meg, amely a tároló gyökérkönyvtárában lévő `.devcontainer/` mappában található.

>**Miért ezt válaszd?**
>A Codespacesével azonos környezet; nincsenek függőségek közötti eltérések.

### 0. lépés A kiegészítők telepítése

Docker Desktop – ellenőrizd, hogy a ```docker --version``` működik.
VS Code Remote – Containers bővítmény (ID: ms-vscode-remote.remote-containers).

### 1. lépés A tároló megnyitása a VS Code-ban

Fájl ▸ Mappa megnyitása…  → generative-ai-for-beginners

A VS Code felismeri a .devcontainer/ mappát, és megjelenít egy kérdést.

### 2. lépés Újranyitás a konténerben

Kattints az „Újranyitás a konténerben” lehetőségre. A Docker elkészíti a lemezképet (első alkalommal ≈ 3 perc).
Amikor megjelenik a terminál parancssora, már a konténeren belül vagy.

## 2.  C lehetőség – Miniconda

A [Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy könnyű telepítő a [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), a Python és néhány csomag telepítéséhez.
Maga a Conda egy csomagkezelő, amellyel egyszerűen beállíthatók és válthatók a különböző Python-[**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok. Olyan csomagok telepítéséhez is hasznos, amelyek nem érhetők el a `pip` használatával.

### 0. lépés  A Miniconda telepítése

A beállításhoz kövesd a [MiniConda telepítési útmutatót](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

```bash
conda --version
```

### 1. lépés Virtuális környezet létrehozása

Hozz létre egy új környezetfájlt (*environment.yml*). Ha a Codespacesben követed az útmutatót, ezt a `.devcontainer` könyvtáron belül hozd létre, tehát `.devcontainer/environment.yml`.

### 2. lépés  A környezetfájl feltöltése

Add hozzá a következő részletet a `environment.yml` fájlhoz

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### 3. lépés A Conda-környezet létrehozása

Futtasd az alábbi parancsokat a parancssorban/terminálban

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ha problémába ütközöl, olvasd el a [Conda-környezetek útmutatóját](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  D lehetőség – Klasszikus Jupyter / Jupyter Lab (a böngésződben)

> **Kinek szól?**  
> Bárkinek, aki szereti a klasszikus Jupyter felületet, vagy VS Code nélkül szeretné futtatni a notebookokat.  

### 1. lépés  Ellenőrizd, hogy a Jupyter telepítve van-e

A Jupyter helyi indításához nyisd meg a terminált/parancssort, navigálj a kurzus könyvtárába, majd futtasd a következőt:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ez elindít egy Jupyter-példányt, és a hozzáférési URL megjelenik a parancssori ablakban.

Az URL megnyitása után látnod kell a kurzus vázlatát, és bármelyik `*.ipynb` fájlhoz el kell tudnod navigálni. Például: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API-kulcsok hozzáadása

Fontos, hogy API-kulcsaidat biztonságban tartsd bármilyen alkalmazás fejlesztésekor. Azt javasoljuk, hogy ne tárold közvetlenül a kódban az API-kulcsokat. Ha ezeket az adatokat nyilvános tárolóba véglegesíted, az biztonsági problémákat okozhat, sőt, nem kívánt költségekkel is járhat, ha rosszindulatú szereplő használja fel őket.
Íme egy lépésenkénti útmutató arról, hogyan hozhatsz létre egy `.env` fájlt a Pythonhoz, és hogyan adhatod hozzá a Microsoft Foundry Models hitelesítő adatait:

> **Megjegyzés:** Ez az útmutató a [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) szolgáltatást használja. A [17. leckéhez](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) Python 3.11+ szükséges, és modell-API-kulcsok helyett Microsoft Entra ID-hitelesítést használ; kövesd a leckében található beállítási útmutatót. Inkább teljesen offline dolgoznál? Lásd a [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) oldalt.

1. **Navigálj a projektkönyvtáradba**: Nyisd meg a terminált vagy a parancssort, és navigálj a projekt gyökérkönyvtárába, ahol létre szeretnéd hozni a `.env` fájlt.

   ```bash
   cd path/to/your/project
   ```

2. **A `.env` fájl létrehozása**: Hozz létre egy új, `.env` nevű fájlt a választott szövegszerkesztővel. Ha parancssort használsz, a következőt használhatod: `touch` (Unix-alapú rendszereken) vagy `echo` (Windowson):

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **A `.env` fájl szerkesztése**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például VS Code-ban, Notepad++-ban vagy más szerkesztőben). Add hozzá a következő sorokat a fájlhoz, a helyőrzőket a saját Microsoft Foundry-projekted végpontjára és API-kulcsára cserélve:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **A fájl mentése**: Mentsd a módosításokat, majd zárd be a szövegszerkesztőt.

5. **A `python-dotenv` telepítése**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, hogy a környezeti változókat betölthesd a `.env` fájlból a Python-alkalmazásodba. A telepítéshez használd a következőt: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók `.env` fájlból való betöltéséhez:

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

Ennyi! Sikeresen létrehoztál egy `.env` fájlt, hozzáadtad a Microsoft Foundry Models hitelesítő adatait, és betöltötted azokat a Python-alkalmazásodba.

🔐 Soha ne véglegesítsd a .env fájlt—már szerepel a .gitignore fájlban.
A szolgáltatókra vonatkozó teljes útmutatót itt találod: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mi következik?

| Ezt szeretném…       | Ide menj…                                                               |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke elkezdése | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Ismerkedés más tanulókkal | [Csatlakozz a Discordunkhoz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Hibaelhárítás

| Tünet                                     | Megoldás                                                        |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Add hozzá a Pythont a PATH-hoz, vagy telepítés után nyisd meg újra a terminált            |
| `pip` nem tud wheel-csomagokat készíteni (Windows)       | `pip install --upgrade pip setuptools wheel`, majd próbáld újra.        |
| `ModuleNotFoundError: dotenv`             | Futtasd a következőt: `pip install -r requirements.txt` (a környezet nem lett telepítve).   |
| A Docker build meghiúsul: *Nincs több szabad hely*        | Docker Desktop ▸ *Beállítások* ▸ *Erőforrások* → növeld a lemez méretét. |
| A VS Code folyamatosan az újranyitást kéri         | Lehet, hogy mindkét lehetőség aktív; válassz egyet (venv **vagy** konténer)|
| OpenAI 401 / 429 hibák                   | Ellenőrizd a `OPENAI_API_KEY` értékét / a kérések gyakorisági korlátait.             |
| Hibák a Conda használatakor                        | Telepítsd a Microsoft AI-könyvtárakat a következővel: `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->