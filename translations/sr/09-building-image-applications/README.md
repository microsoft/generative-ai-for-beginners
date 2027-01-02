# Израда апликација за генерисање слика

[![Израда апликација за генерисање слика](../../../translated_images/sr/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM модели могу више од генерисања текста. Могу да генеришу и слике на основу текстуалних описа. Слике као модалитет корисне су у медицинској технологији, архитектури, туризму, развоју игара, маркетингу и другим областима. У овој лекцији разматрамо данашње **GPT Image** моделе и правимо апликацију за генерисање слика.

## Увод

Генерисање слика омогућава да упит на природном језику претворите у слику. У овој лекцији радићемо са породицом модела **`gpt-image`** компаније OpenAI — тренутном генерацијом модела за слике доступном на платформи **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** и платформи OpenAI. Ови модели замењују старије моделе DALL·E (DALL·E 2/и 3 су застарели).

У целој лекцији користимо измишљени стартап **Edu4All**, који прави алате за учење. Тим жели да генерише илустрације за задатке и наставне материјале.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Објасните шта је генерисање слика и где је корисно.
- Разумете породицу модела `gpt-image` и по чему се разликује од застарелих модела DALL·E.
- Направите апликацију за генерисање слика у језику Python (и TypeScript / .NET).
- Уређујете слике и примените заштитне мере помоћу метаупита.

## Шта је генерисање слика?

Модели за генерисање слика праве слике на основу текстуалног упита. Савремени модели, попут модела `gpt-image` засновани су на трансформерима и дифузионим техникама: током обучавања модел учи везу између текста и слика, а затим, на основу упита, постепено „уклања шум“ из случајног шума и претвара га у слику која одговара опису.

Две познате породице модела за слике су:

- **`gpt-image` (OpenAI)** — тренутна генерација, коју користимо у овој лекцији. Подржава генерисање слика из текста и уређивање слика (попуњавањем области означене маском).
- **Midjourney** — популаран модел треће стране са сопственом услугом и радним процесом заснованим на Discord-у.

> Старији модели за слике компаније OpenAI — **DALL·E 2** и **DALL·E 3** — застарели су. DALL·E 3 више није доступан за нове имплементације, а функције попут `create_variation` постојале су само у моделу DALL·E 2. За нове апликације користите моделе `gpt-image` .

### Који модел `gpt-image` да користим?

**Преглед животног циклуса, 11. децембар 2026.:** Примери за Python и TypeScript сада користе **`gpt-image-2.5-flare`**, са форматима захтева за генерисање и уређивање описаним у наставку. Flare је брза, свакодневна опција за слике; користимо средњи ниво квалитета уместо скупљег максималног нивоа. Ова миграција уклања непосредно гашење услуге OpenAI `gpt-image-2` гашење, али не **гарантује да неће бити застарео до 11. јуна 2027.**. Azure и OpenAI директно имају различите распореде.

| Модел | Напомене |
| --- | --- |
| **`gpt-image-2.5-flare`** | Нови избор за примере. Општи распоред услуге Azure наводи верзију `2026-09-09`, са општом доступношћу и датумом повлачења 9. септембра 2027; референца за Images API наводи снимак верзије `2026-09-08`. Проверите тачну верзију и SKU имплементације уместо да ове датуме сматрате истоветним. OpenAI директно користи снимак верзије `gpt-image-2.5-flare-2026-09-08`, чије гашење није најављено у провереном распореду; то не представља гаранцију од шест месеци. |
| `gpt-image-2` | Претходни избор за примере. Azure верзија `2026-04-21` повлачи се 21. октобра 2027. OpenAI је директно прогласио ту верзију застарелом и гаси је 10. фебруара 2027. |
| `gpt-image-2.5-sunburst` | Још једна Azure опција са општом доступношћу наведена у распореду. Није потребна за ову вежбу; пре преласка на њу процените цену и квалитет. |
| `gpt-image-1.5` | Повлачење услуге Azure 16. јуна 2027. оставља само пет дана до граничног датума, што није гаранција да неће бити застаревања. OpenAI ју је директно угасио 1. децембра 2026. |
| `gpt-image-1-mini` | Azure је повлачи 7. априла 2027; OpenAI ју је директно угасио 1. децембра 2026. Није замена за овај временски период. |
| `gpt-image-1` | Azure понуда у фази прегледа повучена је 28. октобра 2026. Немојте је имплементирати. |

Azure документује Flare на крајњој тачки v1 за [генерисање](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) и [уређивање](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Обе прихватају `1024x1024`, `quality="medium"` и `output_format="png"` враћају податке слике у формату base64. Немојте слати застарели параметар `response_format` . Картица модела [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) потврђује да снимак верзије доступан директно од OpenAI подржава генерисање, уређивање и попуњавање области.

Пре обезбеђивања ресурса, обавите [преглед животног циклуса добављача](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), укључујући датуме застаревања за нове кориснике, регионалну доступност и цену. Формати API-ја проверени су на основу документације и тестова ван мреже, а не на имплементацији активног модела за слике.

**Лабораторијска вежба са активним моделом и даље је блокирана током овог периода прегледа.** У провереном регионалном каталогу тестног ресурса није пронађен ниједан Flare модел
и није имплементиран ниједан модел за слике. Политика за слике услуге OpenAI налаже најмање тромесечно обавештење о повлачењу
услуге, а не шест месеци. Упутства у наставку чувају вежбу генерисања и
уређивања за засебно одобрену имплементацију; ни лажни PNG бајтови
ни генерисање текста у Foundry Local-у не потврђују ову лабораторијску вежбу са сликама.
Ни лажни PNG бајтови ни генерисање текста у Foundry Local-у не потврђују ову лабораторијску вежбу са сликама.

> **Важно:** `gpt-image` Модели враћају генерисану слику у формату **base64** (`b64_json`), а не као URL. Ваш кôд декодира ниску base64 у бајтове и чува је — не постоји URL слике за преузимање.

## Подешавање

Примере можете да покренете помоћу услуге **Azure OpenAI у Microsoft Foundry-ју** (и `aoai-*` примера) или помоћу платформе **OpenAI** (и `oai-*` примера).

### 1. Направите и имплементирајте модел

За Azure изаберите имплементацију модела `gpt-image-2.5-flare` након што проверите тачну верзију, регион и животни циклус наведен изнад. Користите упутство [за креирање ресурса](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ако већ немате компатибилан ресурс. За OpenAI директно проверите да ли имате приступ услузи `gpt-image-2.5-flare-2026-09-08`. Захтеви за слике се наплаћују; скрипта за OpenAI директно упућује један захтев за генерисање и један за уређивање.

### 2. Конфигуришите променљиву `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Ове вредности пронађите на страници **Deployments** свог ресурса на порталу [Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Држите имплементацију модела за слике одвојено од променљиве `AZURE_OPENAI_DEPLOYMENT`, коју друге лекције користе за текст. Самосталне Azure скрипте и TypeScript апликација и даље прихватају стару променљиву као резервну опцију за постојеће конфигурације које користе само слике.

За OpenAI директно подесите `OPENAI_API_KEY`. Скрипта подразумевано користи временски означен снимак верзије Flare; подесите `OPENAI_IMAGE_MODEL` само ако намерно изаберете други компатибилан модел за слике чији сте животни циклус проверили.

### 3. Инсталирајте библиотеке

Направите датотеку `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Затим направите и активирајте виртуелно окружење и инсталирајте:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Направите апликацију

Направите датотеку `app.py` са следећим кôдом. Он генерише слику и чува је као PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Покрените је помоћу `python app.py`. Добићете PNG сачуван у `images/`.

> Сваки позив функције `images.generate` генерише другачију слику за исти упит — модели за слике не прихватају параметар `temperature` за контролу температуре (који служи за контролу генерисања текста). Да бисте добили разноврсне резултате, само поново позовите API; да бисте смањили разноврсност, прецизније формулишите упит.

## Уређивање слика

`gpt-image` Модели **могу да уређују** постојећу слику: наведите слику, опциону **маску** (која означава област коју треба изменити), као и упит који описује измену. Као и код генерисања, измене се враћају у формату base64. Маска мора бити PNG мањи од 4 MB, истих димензија као улазна слика, а пиксели у области коју треба изменити морају бити провидни.

Покрените овај пример из директоријума лекције да бисте користили слику дневне собе и одговарајућу маску у `images/`. Користи исти клијент и имплементацију као пример за генерисање. Користите `images.edit`, а не застарелу DALL-E `images.create_variation` операцију.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/sr/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sr/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sr/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Постављање ограничења помоћу метаупита

Када научите да генеришете слике, потребне су вам заштитне мере како ваша апликација не би производила небезбедан садржај или садржај који није у складу са вашим брендом. **Метаупит** је текст који додајете испред корисниковог упита да бисте ограничили излаз модела.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Свака слика се сада генерише у оквирима које поставља метаупит. За вишеслојну заштиту комбинујте ово са филтерима садржаја уграђеним у Microsoft Foundry.

## Задатак — омогућимо ученицима

Ученицима платформе Edu4All потребне су слике за њихове пројекте. Направите апликацију која генерише слике **споменика** (сами изаберите споменике) смештених у различите, креативне контексте — на пример, познато обележје у залазак сунца док га дете посматра.

Покушајте сами, а затим упоредите свој рад са референтним решењима:

- **Python (Azure) решење:** Упоредите свој рад са датотеком [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) апликација:** Погледајте цео пример генерисања у датотеци [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) апликација:** Погледајте пример за OpenAI директно у датотеци [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) апликација:** Истражите [пројекат за генерисање слика](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) бележница:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) задржава старији пут преко SDK-а. Његов уговор захтева за Flare и окружење извршавања још треба проверити; за ову миграцију користите пример за v1 у Python-у или TypeScript-у.

За вођену вежбу прођите кроз бележнице у фасцикли [Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` за Azure или `oai-assignment.ipynb` за OpenAI.

## Одлично урађено! Наставите са учењем

Када завршите ову лекцију, погледајте нашу колекцију [материјала за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!!

Пређите на лекцију 10 и наставите са учењем.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->