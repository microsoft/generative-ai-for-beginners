# Metin Üretimi Uygulamaları Geliştirme

[![Metin Üretimi Uygulamaları Geliştirme](../../../translated_images/tr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

Bu müfredat boyunca istemler gibi temel kavramların ve hatta "istem mühendisliği" adlı bir disiplinin olduğunu gördünüz. ChatGPT, Office 365, Microsoft Power Platform ve etkileşim kurabileceğiniz diğer birçok araç, bir işi gerçekleştirmek için istemleri kullanmanızı destekler.

Bir uygulamaya böyle bir deneyim eklemek için istemler ve tamamlamalar gibi kavramları anlamanız ve kullanacağınız bir kütüphane seçmeniz gerekir. Bu bölümde tam olarak bunları öğreneceksiniz.

## Giriş

Bu bölümde şunları yapacaksınız:

- openai kütüphanesini ve temel kavramlarını öğreneceksiniz.
- openai kullanarak bir metin üretimi uygulaması geliştireceksiniz.
- Metin üretimi uygulaması geliştirmek için istem, sıcaklık ve belirteç gibi kavramların nasıl kullanılacağını anlayacaksınız.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Metin üretimi uygulamasının ne olduğunu açıklamak.
- openai kullanarak bir metin üretimi uygulaması geliştirmek.
- Farklı çıktılar elde etmek için uygulamanızı daha fazla veya daha az belirteç kullanacak şekilde yapılandırmak ve sıcaklığı değiştirmek.

## Metin üretimi uygulaması nedir?

Normalde bir uygulama geliştirdiğinizde, uygulamanın aşağıdakiler gibi bir arayüzü vardır:

- Komut tabanlı. Konsol uygulamaları, bir komut yazdığınız ve bu komutun bir görevi yerine getirdiği tipik uygulamalardır. Örneğin, `git` komut tabanlı bir uygulamadır.
- Kullanıcı arayüzü (UI). Bazı uygulamaların grafiksel kullanıcı arayüzleri (GUI) vardır; bunlarda düğmelere tıklayabilir, metin girebilir, seçenekleri belirleyebilir ve daha fazlasını yapabilirsiniz.

### Konsol ve kullanıcı arayüzü uygulamaları sınırlıdır

Bunu komut yazdığınız komut tabanlı bir uygulamayla karşılaştıralım:

- **Sınırlıdır**. İstediğiniz herhangi bir komutu değil, yalnızca uygulamanın desteklediği komutları yazabilirsiniz.
- **Dile özgüdür**. Bazı uygulamalar birçok dili destekler, ancak daha fazla dil desteği ekleyebilseniz bile uygulama varsayılan olarak belirli bir dil için geliştirilir.

### Metin üretimi uygulamalarının avantajları

Peki metin üretimi uygulaması nasıl farklılaşır?

Bir metin üretimi uygulamasında daha fazla esnekliğe sahipsinizdir; belirli komutlarla veya belirli bir giriş diliyle sınırlı değilsinizdir. Bunun yerine, uygulamayla etkileşim kurmak için doğal dili kullanabilirsiniz. Bir başka avantaj da çok geniş bir bilgi bütünüyle eğitilmiş bir veri kaynağıyla etkileşim kurmanızdır; geleneksel bir uygulama ise bir veritabanındaki bilgilerle sınırlı olabilir.

### Metin üretimi uygulamasıyla neler geliştirebilirim?

Geliştirebileceğiniz birçok şey var. Örneğin:

- **Sohbet botu**. Şirketiniz ve ürünleri gibi konulardaki soruları yanıtlayan bir sohbet botu iyi bir seçenek olabilir.
- **Yardımcı**. LLM'ler metin özetleme, metinden içgörü çıkarma ve özgeçmiş gibi metinler üretme gibi işlerde çok başarılıdır.
- **Kod asistanı**. Kullandığınız dil modeline bağlı olarak kod yazmanıza yardımcı olan bir kod asistanı geliştirebilirsiniz. Örneğin, kod yazarken size yardımcı olması için GitHub Copilot gibi bir ürünün yanı sıra ChatGPT'yi de kullanabilirsiniz.

## Nasıl başlayabilirim?

Bir LLM ile entegrasyon kurmanın bir yolunu bulmanız gerekir. Bunun için genellikle şu iki yaklaşımdan biri kullanılır:

- API kullanmak. Bu yaklaşımda isteminizi içeren web istekleri oluşturur ve karşılığında üretilen metni alırsınız.
- Kütüphane kullanmak. Kütüphaneler, API çağrılarını kapsülleyerek kullanımlarını kolaylaştırır.

## Kütüphaneler/SDK'lar

LLM'lerle çalışmak için kullanılan birkaç iyi bilinen kütüphane vardır:

- **openai**, bu kütüphane modelinize bağlanmayı ve istem göndermeyi kolaylaştırır.

Daha üst düzeyde çalışan kütüphaneler de vardır:

- **Langchain**. Langchain iyi bilinir ve Python'ı destekler.
- **Semantic Kernel**. Semantic Kernel, Microsoft tarafından geliştirilen ve C#, Python ve Java dillerini destekleyen bir kütüphanedir.

## openai kullanan ilk uygulama

İlk uygulamamızı nasıl geliştirebileceğimize, hangi kütüphanelere ihtiyacımız olduğuna ve ne kadar çalışma gerektiğine bakalım.

### openai kurulumu

OpenAI veya Azure OpenAI ile etkileşim kurmak için birçok kütüphane vardır. C#, Python, JavaScript, Java ve daha birçok programlama dilini kullanmak da mümkündür. Biz `openai` Python kütüphanesini kullanmayı seçtik, bu yüzden kurulum için `pip` kullanacağız.

```bash
pip install openai
```

### Kaynak oluşturma

Aşağıdaki adımları gerçekleştirmeniz gerekir:

- Azure üzerinde bir hesap oluşturun [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI'a erişim sağlayın. Şu adrese gidin: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ve erişim talep edin.

  > [!NOTE]
  > Bu yazının hazırlandığı sırada Azure OpenAI'a erişim için başvurmanız gerekiyor.

- Python'ı kurun <https://www.python.org/>
- Bir Azure OpenAI Service kaynağı oluşturmuş olun. Nasıl yapılacağını öğrenmek için şu kılavuza bakın: [kaynak oluşturma](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API anahtarını ve uç noktayı bulma

Bu noktada `openai` kütüphanesine hangi API anahtarını kullanacağını söylemeniz gerekir. API anahtarınızı bulmak için Azure OpenAI kaynağınızın "Keys and Endpoint" bölümüne gidin ve "Key 1" değerini kopyalayın.

![Azure Portal'daki Keys and Endpoint kaynak bölmesi](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Bu bilgiyi kopyaladığınıza göre şimdi kütüphaneleri bu bilgiyi kullanacak şekilde ayarlayalım.

> [!NOTE]
> API anahtarınızı kodunuzdan ayrı tutmanız önemlidir. Bunu ortam değişkenlerini kullanarak yapabilirsiniz.
>
> - Şu ortam değişkenini `OPENAI_API_KEY` API anahtarınıza ayarlayın.
>   `export OPENAI_API_KEY='sk-...'`

### Azure yapılandırmasını ayarlama

Azure OpenAI kullanıyorsanız (artık Microsoft Foundry'nin bir parçası), yapılandırmayı şu şekilde yapabilirsiniz. Azure OpenAI `OpenAI` uç noktasına yönlendirilmiş standart `/openai/v1/` istemcisini kullanıyoruz; bu istemci Responses API ile çalışır ve şuna ihtiyaç duymaz: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Yukarıda şunları ayarlıyoruz:

- `api_key`, Azure Portal'da veya Microsoft Foundry portalında bulabileceğiniz API anahtarınızdır.
- `base_url`, Foundry kaynak uç noktanızdır; sonuna `/openai/v1/` eklenmiştir. Kararlı v1 uç noktası OpenAI ve Azure OpenAI genelinde çalışır ve şu tür bir yönetim gerektirmez: `api_version` yönetimi.

> [!NOTE] > `os.environ` ortam değişkenlerini okur. Bunu, şu ortam değişkenlerini okumak için kullanabilirsiniz: `AZURE_OPENAI_API_KEY` ve `AZURE_OPENAI_ENDPOINT`. Bu ortam değişkenlerini terminalinizde veya şu tür bir kütüphane kullanarak ayarlayın: `dotenv`.

## Metin üretme

Metin üretmek için Responses API, `responses.create` yöntemi aracılığıyla kullanılır. İşte bir örnek:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Yukarıdaki kodda bir yanıt oluşturuyor ve kullanmak istediğimiz modeli ve istemi iletiyoruz. Ardından üretilen metni şu şekilde yazdırıyoruz: `response.output_text`.

### Çok turlu konuşmalar

Responses API hem tek turlu metin üretimi hem de çok turlu sohbet botları için uygundur. Konuşmayı oluşturmak üzere `input` içinde bir mesaj listesi sağlarsınız:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Bu işlev hakkında gelecek bir bölümde daha fazla bilgi verilecek.

## Alıştırma - ilk metin üretimi uygulamanız

Artık openai kurulumunu ve yapılandırmasını öğrendiğimize göre ilk metin üretimi uygulamanızı geliştirme zamanı. Uygulamanızı geliştirmek için şu adımları izleyin:

1. Bir sanal ortam oluşturun ve openai kütüphanesini kurun:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windows kullanıyorsanız `venv\Scripts\activate` yerine şunu yazın: `source venv/bin/activate`.

   > [!NOTE]
   > Azure OpenAI anahtarınızı bulmak için şu adrese gidin: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ve şunu arayın: `Open AI` ardından şunu seçin: `Open AI resource` ve sonra şunu seçin: `Keys and Endpoint` ve şu değeri kopyalayın: `Key 1` değeri.

1. Bir _app.py_ dosyası oluşturun ve içine aşağıdaki kodu yazın:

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
   > Doğrudan OpenAI kullanıyorsanız (Azure değil), şunu kullanın: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (şu olmadan: `base_url`) ve dağıtım adı yerine şu tür bir model adı iletin: `gpt-5-mini` .

   Aşağıdakine benzer bir çıktı görmelisiniz:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Farklı işler için farklı istem türleri

Artık bir istem kullanarak nasıl metin üreteceğinizi gördünüz. Hatta farklı türlerde metinler üretmek için değiştirebileceğiniz ve düzenleyebileceğiniz çalışan bir programınız bile var.

İstemler her türlü görev için kullanılabilir. Örneğin:

- **Bir tür metin üretme**. Örneğin bir şiir, bir kısa sınav için sorular ve benzeri içerikler üretebilirsiniz.
- **Bilgi arama**. İstemleri, 'Web geliştirmede CORS ne anlama gelir?' örneğinde olduğu gibi bilgi aramak için kullanabilirsiniz.
- **Kod üretme**. İstemleri kod üretmek için kullanabilirsiniz. Örneğin, e-postaları doğrulamak için kullanılan bir düzenli ifade geliştirebilir veya neden bir web uygulaması gibi eksiksiz bir program üretmeyesiniz?

## Daha pratik bir kullanım örneği: yemek tarifi üreticisi

Evde malzemeleriniz olduğunu ve bir şeyler pişirmek istediğinizi düşünün. Bunun için bir tarife ihtiyacınız var. Tarif bulmanın bir yolu arama motoru kullanmaktır; bunun için bir LLM de kullanabilirsiniz.

Şöyle bir istem yazabilirsiniz:

> "Bana şu malzemeleri içeren 5 yemek tarifi göster: tavuk, patates ve havuç. Her tarif için kullanılan tüm malzemeleri listele"

Yukarıdaki isteme karşılık şuna benzer bir yanıt alabilirsiniz:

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

Bu sonuç harika, artık ne pişireceğimi biliyorum. Bu noktada şu iyileştirmeler faydalı olabilir:

- Sevmediğim veya alerjim olan malzemeleri filtrelemek.
- Tüm malzemelerin evde bulunmaması ihtimaline karşı bir alışveriş listesi oluşturmak.

Yukarıdaki durumlar için ek bir istem yazalım:

> "Alerjim olduğu için lütfen sarımsak içeren tarifleri çıkar ve onların yerine başka tarifler koy. Ayrıca, evde zaten tavuk, patates ve havuç bulunduğunu dikkate alarak tarifler için bir alışveriş listesi hazırla."

Artık yeni bir sonuç elde ettiniz:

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

İşte içinde sarımsak geçmeyen beş tarifiniz ve evde zaten bulunanları dikkate alan bir alışveriş listeniz var.

## Alıştırma - yemek tarifi üreticisi geliştirme

Artık bir senaryoyu canlandırdığımıza göre gösterilen senaryoya uygun kodu yazalım. Bunun için şu adımları izleyin:

1. Mevcut _app.py_ dosyasını başlangıç noktası olarak kullanın
1. Şu değişkeni bulun: `prompt` ve kodunu aşağıdaki gibi değiştirin:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Kodu şimdi çalıştırırsanız şuna benzer bir çıktı görmelisiniz:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOT: LLM'niz deterministik değildir; bu nedenle programı her çalıştırdığınızda farklı sonuçlar alabilirsiniz.

   Harika, şimdi neleri iyileştirebileceğimize bakalım. İyileştirme için kodun esnek olmasını sağlamalıyız; böylece malzemeler ve tarif sayısı düzenlenip değiştirilebilir.

1. Kodu şu şekilde değiştirelim:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Kodu deneme amaçlı çalıştırdığınızda şöyle bir sonuç alabilirsiniz:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Filtre ve alışveriş listesi ekleyerek iyileştirme

Artık tarif üretebilen çalışan bir uygulamamız var. Uygulamamız hem tarif sayısı hem de kullanılan malzemeler için kullanıcı girdilerine dayandığından esnek.

Uygulamayı daha da iyileştirmek için şunları eklemek istiyoruz:

- **Malzemeleri filtreleme**. Sevmediğimiz veya alerjimiz olan malzemeleri filtreleyebilmek istiyoruz. Bu değişikliği yapmak için mevcut istemimizi düzenleyebilir ve sonuna şöyle bir filtre koşulu ekleyebiliriz:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Yukarıda istemin sonuna şunu ekliyoruz: `{filter}` ve filtre değerini kullanıcıdan alıyoruz.

  Programı çalıştırırken artık şöyle bir örnek girdi kullanılabilir:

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

  Gördüğünüz gibi süt içeren tüm tarifler filtrelendi. Ancak laktoz intoleransınız varsa peynir içeren tarifleri de filtrelemek isteyebilirsiniz; bu nedenle açık olmak gerekir.

- **Alışveriş listesi oluşturma**. Evde zaten bulunanları dikkate alarak bir alışveriş listesi oluşturmak istiyoruz.

  Bu işlev için her şeyi tek bir istemde çözmeyi deneyebilir veya işi iki isteme bölebiliriz. İkinci yaklaşımı deneyelim. Burada ek bir istem öneriyoruz, ancak bunun işe yaraması için ilk istemin sonucunu ikinci isteme bağlam olarak eklememiz gerekiyor.

  Kodda ilk istemin sonucunu yazdıran bölümü bulun ve altına şu kodu ekleyin:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Şunlara dikkat edin:

  1. İlk istemin sonucunu yeni isteme ekleyerek yeni bir istem oluşturuyoruz:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Yeni bir istek yapıyoruz ancak ilk istemde istediğimiz belirteç sayısını da dikkate alıyoruz; bu yüzden bu kez `max_output_tokens` değerini 1200 olarak belirliyoruz.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Bu kodu denediğimizde aşağıdaki çıktıyı elde ediyoruz:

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

Şimdiye kadar elimizde çalışan bir kod var, ancak işleri daha da iyileştirmek için yapmamız gereken bazı düzenlemeler var. Yapmamız gerekenlerden bazıları şunlar:

- **Gizli bilgileri koddan ayırın**, API anahtarı gibi. Gizli bilgiler kodda bulunmamalı, güvenli bir konumda saklanmalıdır. Gizli bilgileri koddan ayırmak için ortam değişkenlerini ve `python-dotenv` bunları bir dosyadan yüklemek için kullanılan kütüphaneleri kullanabiliriz. Kodda bunun görünümü şöyle olur:

  1. Aşağıdaki içeriğe sahip bir `.env` dosyası oluşturun:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Microsoft Foundry'deki Azure OpenAI için bunun yerine aşağıdaki ortam değişkenlerini ayarlamanız gerektiğini unutmayın:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Kodda ortam değişkenlerini şöyle yüklersiniz:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Token uzunluğu hakkında**. İstediğimiz metni oluşturmak için kaç token gerektiğini göz önünde bulundurmalıyız. Token'lar ücretlidir; bu nedenle mümkün olduğunda kullandığımız token sayısını ekonomik tutmaya çalışmalıyız. Örneğin, daha az token kullanmak için istemi farklı şekilde ifade edebilir miyiz?

  Kullanılan token sayısını değiştirmek için `max_output_tokens` parametresini kullanabilirsiniz. Örneğin, 100 token kullanmak istiyorsanız şöyle yaparsınız:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Sıcaklık değerini deneme**. Şimdiye kadar bahsetmediğimiz sıcaklık, programımızın performansını etkileyen önemli bir unsurdur. Sıcaklık değeri ne kadar yüksekse çıktı o kadar rastgele olur. Buna karşılık, sıcaklık değeri ne kadar düşükse çıktı o kadar öngörülebilir olur. Çıktınızda çeşitlilik isteyip istemediğinizi değerlendirin.

  Sıcaklık değerini değiştirmek için `temperature` parametresini kullanabilirsiniz. Örneğin, sıcaklığı 0,5 yapmak istiyorsanız şöyle yaparsınız:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Değer 1,0'a ne kadar yakınsa çıktının o kadar çeşitli olacağını unutmayın.

- **Akıl yürütme modelleri `temperature`**. kullanmaz. Bu, 2026'daki önemli bir değişikliktir. Microsoft Foundry'de kullanımdan kaldırılmamış mevcut modeller **akıl yürütme modelleridir** (GPT-5 ailesi ve o serisi) - ve bunlar **desteklemez `temperature` veya `top_p`** (ya da `max_tokens`; şunu kullanın: `max_output_tokens`)Gönderirseniz `temperature` modeline `gpt-5-mini` "parametre desteklenmiyor" hatası alırsınız. Dolayısıyla yukarıdaki sıcaklık örneğini denemek için, bunu örnekleme denetimlerini hâlâ destekleyen bir modele yönlendirin; örneğin açık bir **Llama** modeli; örneğin `Llama-3.3-70B-Instruct` şuradaki [Microsoft Foundry model kataloğundan](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), Foundry Models / Azure AI Inference uç noktası üzerinden (ile aynı şekilde `githubmodels-*` örnekleri). GPT-5 gibi akıl yürütme modellerinde çıktıyı farklı şekilde yönlendirirsiniz:
  - **İstem mühendisliği** - açık talimatlar, örnekler ve yapılandırılmış çıktı (derse bakın: [04 - İstem Mühendisliği](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) önceden örnekleme ayarlarının yaptığı işi görür.
  - **Akıl yürütme denetimleri** - akıl yürütme çabası gibi parametreler/ve ayrıntı düzeyi, akıl yürütme derinliğini gecikme ve maliyetle dengeler.

  Kısacası: `temperature`/`top_p` birçok modelde hâlâ geçerlidir (Llama, Mistral, Phi ve GPT-4.x ailesi (ancak GPT-4.x'in kullanımdan kaldırılma süreci devam ediyor))ancak gidişat, GPT-5 gibi akıl yürütme modellerinde istem mühendisliği ve akıl yürütme denetimlerinin birlikte kullanılması yönündedir.

## Ödev

Bu ödev için ne geliştireceğinizi seçebilirsiniz.

İşte birkaç öneri:

- Tarif oluşturucu uygulamasını daha da geliştirmek için üzerinde değişiklikler yapın. Farklı sıcaklık değerleri ve istemlerle denemeler yaparak neler ortaya çıkarabileceğinizi görün.
- Bir "çalışma arkadaşı" oluşturun. Bu uygulama, örneğin Python gibi bir konu hakkındaki soruları yanıtlayabilmelidir. "Python'da belirli bir konu nedir?" gibi istemler kullanabilir veya belirli bir konuyla ilgili kod göstermesini isteyebilirsiniz.
- Tarih botu: Belirli bir tarihî karakteri canlandırması için bota talimat verin ve ona karakterin yaşamı ve dönemi hakkında sorular sorun; tarihi canlandırın.

## Çözüm

### Çalışma arkadaşı

Aşağıda başlangıç için bir istem verilmiştir. Nasıl kullanabileceğinize bakın ve isteğinize göre düzenleyin.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Tarih botu

Kullanabileceğiniz bazı istemler şunlardır:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Bilgi kontrolü

Sıcaklık kavramı ne işe yarar?

1. Çıktının ne kadar rastgele olacağını kontrol eder.
1. Yanıtın ne kadar uzun olacağını kontrol eder.
1. Kaç token kullanılacağını kontrol eder.

## 🚀 Meydan okuma

Ödev üzerinde çalışırken sıcaklığı değiştirmeyi deneyin; 0, 0,5 ve 1 olarak ayarlayın. 0'ın en az, 1'in ise en çok çeşitlilik sağladığını unutmayın. Uygulamanız için hangi değer en iyi sonucu veriyor?

## Harika iş! Öğrenmeye devam edin

Bu dersi tamamladıktan sonra, üretken yapay zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!!

Üretken yapay zekâ bilginizi geliştirmeye devam etmek için [sohbet uygulamalarının nasıl oluşturulacağını inceleyeceğimiz 7. derse geçin](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->