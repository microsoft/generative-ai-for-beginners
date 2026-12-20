# Metin Oluşturma Uygulamaları Geliştirme

[![Metin Oluşturma Uygulamaları Geliştirme](../../../translated_images/tr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Bu derse ait videoyu izlemek için yukarıdaki görsele tıklayın)_

Bu müfredat boyunca istemler gibi temel kavramları ve hatta "istem mühendisliği" adı verilen bütün bir disiplini gördünüz. ChatGPT, Office 365, Microsoft Power Platform gibi etkileşim kurabileceğiniz pek çok araç, bir işi gerçekleştirmek için istemleri kullanmanızı destekler.

Böyle bir deneyimi bir uygulamaya eklemek için istemler ve tamamlamalar gibi kavramları anlamanız ve kullanacağınız bir kitaplık seçmeniz gerekir. Bu bölümde tam olarak bunları öğreneceksiniz.

## Giriş

Bu bölümde:

- openai kitaplığını ve temel kavramlarını öğreneceksiniz.
- openai kullanarak bir metin oluşturma uygulaması geliştireceksiniz.
- Metin oluşturma uygulaması geliştirmek için istem, temperature ve token gibi kavramları nasıl kullanacağınızı anlayacaksınız.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Metin oluşturma uygulamasının ne olduğunu açıklamak.
- openai kullanarak bir metin oluşturma uygulaması geliştirmek.
- Farklı çıktılar elde etmek için uygulamanızı daha az veya daha fazla token kullanacak ve temperature değerini değiştirecek şekilde yapılandırmak.

## Metin oluşturma uygulaması nedir?

Normalde bir uygulama geliştirdiğinizde aşağıdakine benzer bir tür arayüzü olur:

- Komut tabanlı. Konsol uygulamaları, komut yazdığınız ve bir görevi yerine getiren tipik uygulamalardır. Örneğin, `git` komut tabanlı bir uygulamadır.
- Kullanıcı arayüzü (UI). Bazı uygulamalarda grafik kullanıcı arayüzleri (GUI'ler) bulunur; bu arayüzlerde düğmelere tıklar, metin girer, seçenekleri belirlersiniz ve daha fazlasını yaparsınız.

### Konsol ve kullanıcı arayüzü uygulamaları sınırlıdır

Bunu komut yazdığınız komut tabanlı bir uygulamayla karşılaştırın:

- **Sınırlıdır**. İstediğiniz herhangi bir komutu yazamazsınız; yalnızca uygulamanın desteklediği komutları kullanabilirsiniz.
- **Belirli bir dile bağlıdır**. Bazı uygulamalar pek çok dili destekler; ancak daha fazla dil desteği ekleyebilseniz bile uygulama varsayılan olarak belirli bir dil için geliştirilmiştir.

### Metin oluşturma uygulamalarının avantajları

Peki metin oluşturma uygulamasının farkı nedir?

Bir metin oluşturma uygulamasında daha fazla esnekliğe sahip olursunuz; belirli bir komut kümesiyle veya belirli bir giriş diliyle sınırlı değilsiniz. Bunun yerine uygulamayla doğal dil kullanarak etkileşim kurabilirsiniz. Bir diğer avantajı da çok büyük bir bilgi külliyatıyla eğitilmiş bir veri kaynağıyla etkileşim kuruyor olmanızdır; geleneksel bir uygulama ise veritabanındaki bilgilerle sınırlı olabilir.

### Metin oluşturma uygulamasıyla neler geliştirebilirim?

Geliştirebileceğiniz pek çok şey var. Örneğin:

- **Sohbet robotu**. Şirketiniz ve ürünleri gibi konularla ilgili soruları yanıtlayan bir sohbet robotu iyi bir seçenek olabilir.
- **Yardımcı**. LLM'ler metni özetleme, metinden içgörü elde etme, özgeçmiş gibi metinler oluşturma ve daha pek çok konuda harikadır.
- **Kod asistanı**. Kullandığınız dil modeline bağlı olarak kod yazmanıza yardımcı olan bir kod asistanı geliştirebilirsiniz. Örneğin, kod yazmanıza yardımcı olması için GitHub Copilot gibi bir ürünün yanı sıra ChatGPT'yi de kullanabilirsiniz.

## Nasıl başlayabilirim?

Öncelikle genellikle aşağıdaki iki yaklaşımdan birini içeren bir LLM tümleştirme yöntemi bulmanız gerekir:

- API kullanın. Burada isteminizi içeren web istekleri oluşturur ve oluşturulan metni alırsınız.
- Kitaplık kullanın. Kitaplıklar API çağrılarını kapsülleyerek kullanımlarını kolaylaştırır.

Microsoft Foundry için dağıtımdan önce [sağlayıcı ve yaşam döngüsü kurulumunu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
uygulayın. Bağımsız [Python tarif örneği](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
izin verilen bir kaynak anahtarını veya [anahtarsız Microsoft Entra ID kimlik doğrulamasını](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
destekler. Bu kimlik doğrulama seçeneği yalnızca bu betik için geçerlidir; not defterleri ve
TypeScript örnekleri belgelerinde açıklanan anahtar tabanlı kurulumu kullanmaya devam eder.

## Kitaplıklar/SDK'ler

LLM'lerle çalışmak için aşağıdakiler gibi bilinen birkaç kitaplık vardır:

- **openai**, bu kitaplık modelinize kolayca bağlanmanızı ve istem göndermenizi sağlar.

Daha üst düzeyde çalışan kitaplıklar da vardır; örneğin:

- **Langchain**. Langchain iyi bilinir ve Python'ı destekler.
- **Semantic Kernel**. Semantic Kernel, Microsoft'un C##, Python ve Java dillerini destekleyen bir kitaplığıdır.

## openai ile ilk uygulama

İlk uygulamamızı nasıl geliştirebileceğimizi, hangi kitaplıklara ihtiyacımız olduğunu ve daha fazlasını görelim.

### openai'ı yükleme

OpenAI veya Azure OpenAI ile etkileşim kurmak için pek çok kitaplık vardır. C##, Python, JavaScript, Java ve daha fazlası gibi çok sayıda programlama dili de kullanılabilir. Biz `openai` Python kitaplığını kullanmayı seçtik; bu nedenle yüklemek için `pip` komutunu kullanacağız.

```bash
pip install openai
```

### Kaynak oluşturma

Aşağıdaki adımları uygulamanız gerekir:

- Azure'da bir hesap oluşturun [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI erişimi edinin. Şuraya gidin: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ve erişim isteyin.

  > [!NOTE]
  > Bu içerik yazıldığı sırada Azure OpenAI erişimi için başvurmanız gerekiyordu.

- Python'ı yükleyin <https://www.python.org/>
- Bir Azure OpenAI Service kaynağı oluşturmuş olun. Kaynak oluşturma hakkında bilgi için bu kılavuza bakın: [kaynak oluşturma](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API anahtarını ve uç noktayı bulma

Bu aşamada `openai` kitaplığınıza hangi API anahtarını kullanacağını belirtmeniz gerekir. API anahtarınızı bulmak için Azure OpenAI kaynağınızın "Keys and Endpoint" bölümüne gidin ve "Key 1" değerini kopyalayın.

![Azure Portal'daki Keys and Endpoint kaynak bölmesi](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Bu bilgileri kopyaladığınıza göre, kitaplıklara bunları kullanmalarını söyleyelim.

> [!NOTE]
> API anahtarınızı kodunuzdan ayrı tutmanız önerilir. Bunu ortam değişkenlerini kullanarak yapabilirsiniz.
>
> - Ortam değişkenini ayarlayın `OPENAI_API_KEY` ve API anahtarınızı değer olarak girin.
>   `export OPENAI_API_KEY='sk-...'`

### Azure yapılandırmasını ayarlama

Azure OpenAI kullanıyorsanız (artık Microsoft Foundry'nin bir parçası), yapılandırmayı şu şekilde ayarlayabilirsiniz. Standart `OpenAI` istemcisini Azure OpenAI `/openai/v1/` uç noktasına yöneltiyoruz; bu istemci Responses API ile çalışır ve `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Yukarıda şu değerleri ayarlıyoruz:

- `api_key`, Azure Portal'da veya Microsoft Foundry portalında bulabileceğiniz API anahtarınızdır.
- `base_url`, Foundry kaynak uç noktanızdır; sonuna `/openai/v1/` eklenir. Kararlı v1 uç noktası, OpenAI ve Azure OpenAI genelinde `api_version` yönetimi olmadan çalışır.

> [!NOTE] > `os.environ` ortam değişkenlerini okur. Bunu `AZURE_OPENAI_API_KEY` ve `AZURE_OPENAI_ENDPOINT`gibi ortam değişkenlerini okumak için kullanabilirsiniz. Bu ortam değişkenlerini terminalinizde veya `dotenv`.

## gibi bir kitaplık kullanarak ayarlayın.

Metin oluşturma `responses.create` Metin oluşturmak için

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

yöntemi aracılığıyla Responses API'yi kullanın. İşte bir örnek: `response.output_text`.

### Yukarıdaki kodda bir yanıt oluşturup kullanmak istediğimiz modeli ve istemi iletiyoruz. Ardından oluşturulan metni şu yöntemle yazdırıyoruz:

Çok turlu konuşmalar `input` Responses API, tek turlu metin oluşturmanın yanı sıra çok turlu sohbet robotları için de uygundur; konuşmayı oluşturmak için

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

içine bir mesaj listesi verirsiniz:

## Bu işlevsellik hakkında daha fazlasını ilerleyen bir bölümde ele alacağız.

Alıştırma - ilk metin oluşturma uygulamanız

1. openai'ı nasıl kurup yapılandıracağımızı öğrendiğimize göre ilk metin oluşturma uygulamanızı geliştirme zamanı. Uygulamanızı geliştirmek için şu adımları izleyin:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Sanal ortam oluşturun ve openai'ı yükleyin: `venv\Scripts\activate` Windows kullanıyorsanız şunu yazın: `source venv/bin/activate`.

   > [!NOTE]
   > yerine [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) Azure OpenAI anahtarınızı bulmak için şu adrese gidin: `Open AI` ve `Open AI resource` öğesini arayıp `Keys and Endpoint` öğesini seçin; ardından `Key 1` öğesini seçin ve

1. değerini kopyalayın. _Bir_ uygulaması oluşturun

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > app.py (dosyasına aşağıdaki kodu ekleyin:)Azure yerine düz OpenAI kullanıyorsanız `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (, `base_url`) kullanın `gpt-6-luna` ve dağıtım adı yerine [gibi bir model adı iletin. Azure ve doğrudan OpenAI'nin zamanlamaları farklı olduğundan](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)sağlayıcıya özgü yaşam döngüsü incelemesini

   kontrol edin.

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Aşağıdakine benzer bir çıktı görmeniz gerekir:

Farklı amaçlar için farklı türde istemler

Artık bir istem kullanarak nasıl metin oluşturacağınızı gördünüz. Hatta farklı türlerde metinler oluşturmak için değiştirebileceğiniz çalışan bir programınız da var.

- **İstemler her türlü görev için kullanılabilir. Örneğin:**. Bir metin türü oluşturma
- **Örneğin bir şiir, sınav soruları vb. oluşturabilirsiniz.**. Bilgi arama
- **İstemleri aşağıdaki örnekteki gibi bilgi aramak için kullanabilirsiniz: 'Web geliştirmede CORS ne anlama gelir?'.**. Kod oluşturma

## İstemleri kod oluşturmak için kullanabilirsiniz; örneğin e-posta adreslerini doğrulamak için kullanılan bir normal ifade geliştirebilir veya neden bir web uygulaması gibi bütün bir program oluşturmayasınız?

Daha pratik bir kullanım örneği: tarif oluşturucu

Evinizde malzemeler olduğunu ve bir şeyler pişirmek istediğinizi düşünün. Bunun için bir tarife ihtiyacınız var. Tarif bulmanın bir yolu arama motoru kullanmaktır; bunu yapmak için bir LLM de kullanabilirsiniz.

> Şöyle bir istem yazabilirsiniz:

"Aşağıdaki malzemelerle yapılan bir yemek için 5 tarif göster: tavuk, patates ve havuç. Her tarifte kullanılan tüm malzemeleri listele"

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Yukarıdaki isteme benzer bir yanıt alabilirsiniz:

- Bu sonuç harika; ne pişireceğimi biliyorum. Bu aşamada işe yarayabilecek iyileştirmeler şunlardır:
- Sevmediğim veya alerjim olan malzemeleri çıkarma.

Evde tüm malzemeler yoksa alışveriş listesi oluşturma.

> Yukarıdaki durumlar için ek bir istem ekleyelim:

"Sarımsağa alerjim olduğu için sarımsak içeren tarifleri lütfen çıkarıp yerine başka bir şey koyun. Ayrıca evde zaten tavuk, patates ve havuç olduğunu dikkate alarak tarifler için bir alışveriş listesi oluşturun."

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Şimdi sarımsak içermeyen yeni bir sonuç ve evinizde zaten bulunanları dikkate alan bir alışveriş listeniz var:

## Bunlar sizin beş tarifiniz; sarımsaktan hiç söz edilmiyor ve evde zaten sahip olduklarınızı dikkate alan bir alışveriş listeniz de var.

Alıştırma - tarif oluşturucu geliştirme

1. Şimdi bir senaryoyu uyguladığımıza göre gösterilen senaryoya uygun kod yazalım. Bunun için şu adımları izleyin: _Mevcut_ dosyasını başlangıç noktası olarak kullanın
1. app.py `prompt` değişkenini bulun

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ve kodunu aşağıdakiyle değiştirin:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > Kodu şimdi çalıştırırsanız aşağıdakine benzer bir çıktı görmeniz gerekir:

   NOT: LLM'niz deterministik değildir; bu nedenle programı her çalıştırdığınızda farklı sonuçlar alabilirsiniz.

1. Harika, işleri nasıl iyileştirebileceğimize bakalım. İyileştirme için kodun esnek olmasını; malzemelerin ve tarif sayısının değiştirilebilmesini istiyoruz.

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Kodu şu şekilde değiştirelim:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Bir deneme çalıştırması için kod şöyle görünebilir:

Filtre ve alışveriş listesi ekleyerek iyileştirme

Artık tarif oluşturabilen çalışan bir uygulamamız var. Uygulama kullanıcı girdilerine, yani hem tarif sayısına hem de kullanılan malzemelere bağlı olduğu için esnek.

- **Daha da iyileştirmek için şunları eklemek istiyoruz:**. Malzemeleri filtreleme

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Sevmediğimiz veya alerjimiz olan malzemeleri filtreleyebilmek istiyoruz. Bu değişikliği yapmak için mevcut istemimizi düzenleyip sonuna aşağıdaki gibi bir filtre koşulu ekleyebiliriz: `{filter}` İstemin sonuna

  ekliyoruz ve filtre değerini de kullanıcıdan alıyoruz.

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Programın çalıştırılmasına ilişkin bir örnek girdi artık şöyle görünebilir:

- **Süt içeren tariflerin filtrelendiğini görebilirsiniz. Ancak laktoz intoleransınız varsa peynir içeren tarifleri de filtrelemek isteyebilirsiniz; bu nedenle açık olmak gerekir.**. Alışveriş listesi oluşturma

  Evde zaten sahip olduklarımızı dikkate alarak bir alışveriş listesi oluşturmak istiyoruz.

  Bu işlev için her şeyi tek bir istemde çözmeye çalışabilir veya bunu iki isteme bölebiliriz. İkinci yaklaşımı deneyelim. Burada ek bir istem eklemeyi öneriyoruz; ancak bunun işe yaraması için önceki istemin sonucunu sonraki isteme bağlam olarak eklememiz gerekir.

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  İlk istemin sonucunu yazdıran kod bölümünü bulun ve aşağıdaki kodu altına ekleyin:

  1. İlk istemden elde edilen sonucu yeni isteme ekleyerek yeni bir istem oluşturuyoruz&#58;

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Yeni bir istek oluşturuyoruz; ancak ilk istemde istediğimiz belirteç sayısını da hesaba katarak bu kez şöyle diyoruz `max_output_tokens` 1200&#39;dür&#46;

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Bu kodu çalıştırdığımızda artık şu çıktıyı elde ediyoruz&#58;

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Kurulumunuzu iyileştirin

Şu ana kadar elimizde çalışan bir kod var, ancak işleri daha da iyileştirmek için yapmamız gereken bazı düzenlemeler var&#46; Yapmamız gerekenlerden bazıları&#58;

- **Gizli bilgileri koddan ayırın**, örneğin API anahtarını&#46; Gizli bilgiler kodda bulunmamalı, güvenli bir konumda saklanmalıdır&#46; Gizli bilgileri koddan ayırmak için ortam değişkenlerini ve bunları bir dosyadan yüklemek üzere `python-dotenv` gibi kütüphaneleri kullanabiliriz&#46; Kodda bunun görünümü şöyle olur&#58;

  1. Bir `.env` dosyasını aşağıdaki içerikle oluşturun&#58;

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Microsoft Foundry&#39;deki Azure OpenAI için bunun yerine aşağıdaki ortam değişkenlerini ayarlamanız gerektiğini unutmayın&#58;

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Kodda ortam değişkenlerini şöyle yüklersiniz&#58;

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Belirteç uzunluğu hakkında**. İstediğimiz metni oluşturmak için kaç belirtece ihtiyacımız olduğunu göz önünde bulundurmalıyız&#46; Belirteçlerin maliyeti vardır; bu nedenle mümkün olduğunda kullandığımız belirteç sayısını ekonomik tutmaya çalışmalıyız&#46; Örneğin, daha az belirteç kullanmak için istemi farklı şekilde ifade edebilir miyiz?

  Kullanılan belirteç sayısını değiştirmek için `max_output_tokens` parametresini kullanabilirsiniz&#46; Örneğin, 100 belirteç kullanmak istiyorsanız şöyle yapabilirsiniz&#58;

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Sıcaklık değerini deneme**. Şimdiye kadar söz etmediğimiz sıcaklık değeri, programımızın performansını etkileyen önemli bir unsurdur&#46; Sıcaklık değeri ne kadar yüksek olursa çıktı da o kadar rastgele olur&#46; Buna karşılık, sıcaklık değeri ne kadar düşük olursa çıktı da o kadar öngörülebilir olur&#46; Çıktınızda çeşitlilik isteyip istemediğinizi değerlendirin&#46;

  Sıcaklığı değiştirmek için `temperature` parametresini kullanabilirsiniz&#46; Örneğin, sıcaklığın 0,5 olmasını istiyorsanız şöyle yapabilirsiniz&#58;

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Değer 1,0&#39;a ne kadar yakın olursa çıktının o kadar çeşitli olacağını unutmayın&#46;

- **Örnekleme, modele ve akıl yürütme ayarına bağlıdır**. Bu örneklerde `gpt-6-luna` akıl yürütme devre dışıyken kullanılıyor&#46; Sıcaklık not defterleri ve JavaScript örneği Chat Completions kullandığından, bunun yerine `githubmodels-*` ve `reasoning_effort="none"` ayarlarını yaparlar&#46; Sıcaklık değerlerini karşılaştırırken bu ayarı koruyun&#46; Eski `max_completion_tokens` örnekler bu örnekleme denetimlerini desteklemiyordu ve önceki barındırılan Llama seçeneğinin kullanım süresi inceleme kesim tarihimizden önce sona eriyor&#46; Akıl yürütme etkin bir model kullanırken şunları kullanın&#58; `gpt-5-mini` İstem mühendisliği
  - **&#45; açık talimatlar, örnekler ve yapılandırılmış çıktı** &#45; açık talimatlar, örnekler ve yapılandırılmış çıktı (dersine bakın [04 &#45; İstem Mühendisliği](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) eskiden örnekleme ayarlarının yaptığı işi görür&#46;
  - **Akıl yürütme denetimleri** &#45; akıl yürütme çabası gibi parametreler/akıcılık düzeyi, akıl yürütme derinliğini gecikme ve maliyetle dengeler&#46;

  Şu kaynaklara göz atın&#58; [GPT&#45;6 parametre kılavuzu](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) ve [Azure akıl yürütme desteği](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) modelleri değiştirmeden önce&#46; Akıl yürütme özellikli bir model, örnekleme denetimlerini otomatik olarak desteklemez&#46; Düşük belirteç sınırına akıl yürütme belirteçleri de dahildir; bu nedenle bu kısa alıştırmalarda görünür çıktıya yer açmak için akıl yürütme devre dışı bırakılır&#46;

## Ödev

Bu ödev için ne geliştireceğinizi seçebilirsiniz&#46;

İşte bazı öneriler&#58;

- Tarif oluşturucu uygulamasını daha da geliştirmek için üzerinde değişiklikler yapın&#46; Sıcaklık değerleriyle ve istemlerle oynayarak neler ortaya çıkarabileceğinizi görün&#46;
- Bir &#34;çalışma arkadaşı&#34; oluşturun&#46; Bu uygulama, örneğin Python gibi bir konu hakkındaki soruları yanıtlayabilmeli&#46; &#34;Python&#39;da belirli bir konu nedir?&#34; gibi istemler kullanabilir veya belirli bir konuyla ilgili kod göstermesini isteyen bir istem yazabilirsiniz&#46;
- Tarih botu&#58; Belirli bir tarihî karakteri canlandırmasını söyleyerek tarihi canlandırın ve karaktere yaşamı ve dönemi hakkında sorular sorun&#46;

## Çözüm

### Çalışma arkadaşı

Aşağıda başlangıç için bir istem var; bunu nasıl kullanabileceğinizi ve istediğiniz gibi nasıl uyarlayabileceğinizi görün&#46;

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Tarih botu

Kullanabileceğiniz bazı istemler şunlardır&#58;

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Bilgi kontrolü

Sıcaklık kavramı ne işe yarar?

1. Çıktının ne kadar rastgele olacağını kontrol eder&#46;
1. Yanıtın ne kadar uzun olacağını kontrol eder&#46;
1. Kaç belirteç kullanılacağını kontrol eder&#46;

## 🚀 Meydan okuma

Ödev üzerinde çalışırken sıcaklık değerini değiştirmeyi deneyin; 0, 0,5 ve 1 olarak ayarlayın&#46; 0&#39;ın en az, 1&#39;in ise en çok çeşitlilik sunduğunu unutmayın&#46; Uygulamanız için hangi değer en iyi sonucu veriyor?

## Harika iş! Öğrenmeye devam edin

Bu dersi tamamladıktan sonra Generative AI bilginizi geliştirmeye devam etmek için [Üretken Yapay Z zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın&#33;!

7&#46; Derse geçin; burada [sohbet uygulamaları geliştirmeyi](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->