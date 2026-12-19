# Sinir Ağlarına Giriş. Çok Katmanlı Algılayıcı

Önceki bölümde, en basit sinir ağı modeli olan tek katmanlı algılayıcıyı, doğrusal iki sınıflı bir sınıflandırma modelini öğrendiniz.

Bu bölümde, bu modeli daha esnek bir çerçeveye genişleterek şunları yapmamızı sağlayacağız:

* gerçekleştirmek **çok sınıflı sınıflandırma** iki sınıflıya ek olarak
* çözmek **regresyon problemlerini** sınıflandırmaya ek olarak
* doğrusal olarak ayrıştırılamayan sınıfları ayırmak

Ayrıca, farklı sinir ağı mimarileri oluşturmamızı sağlayacak kendi modüler çerçevemizi Python'da geliştireceğiz.

## Makine Öğreniminin Formelleştirilmesi

Makine Öğrenimi problemini formelleştirerek başlayalım. Bir eğitim veri kümesine sahip olduğumuzu varsayalım: **X** etiketleriyle birlikte **Y**, ve bir model oluşturmamız gerekiyor *f* en doğru tahminleri yapacak. Tahminlerin kalitesi şu ölçütle değerlendirilir: **Kayıp fonksiyonu** &lagran;. Sık kullanılan kayıp fonksiyonları şunlardır:

* Bir sayı tahmin etmemiz gereken regresyon probleminde şunu kullanabiliriz: **mutlak hata** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ya da **karesel hata** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Sınıflandırma için şunu kullanırız: **0-1 kaybı** (özünde aynı olan **doğruluk** modelin)ya da **lojistik kayıp**.

Tek katmanlı algılayıcıda fonksiyon *f* doğrusal bir fonksiyon olarak tanımlanmıştı *f(x)=wx+b* (burada *w* ağırlık matrisidir, *x* girdi özelliklerinin vektörüdür ve *b* bias vektörüdür). Farklı sinir ağı mimarilerinde bu fonksiyon daha karmaşık bir biçim alabilir.

> Sınıflandırmada, ağ çıktısı olarak karşılık gelen sınıfların olasılıklarını elde etmek çoğunlukla istenir. Keyfi sayıları olasılıklara dönüştürmek için (ör. çıktıyı normalize etmek için), sıklıkla şunu kullanırız: **softmax** fonksiyonunu &sigma;ve fonksiyon *f* şu hale gelir: *f(x)=&sigma;(wx+b)*

Tanımında *f* yukarıdaki, *w* ve *b* şöyle adlandırılır: **parametreler** &theta;=⟨*w,b*⟩. Veri kümesi verildiğinde ⟨**X**,**Y**⟩, parametrelerin bir fonksiyonu olarak veri kümesinin tamamındaki toplam hatayı hesaplayabiliriz &theta;.

> ✅ **Sinir ağı eğitiminin amacı, parametreleri değiştirerek hatayı en aza indirmektir &theta;**

## Gradyan İnişiyle Optimizasyon

Fonksiyon optimizasyonu için bilinen bir yöntem vardır; bu yönteme **gradyan inişi**. denir. Temel fikir, bir türev hesaplayabilmemizdir (çok boyutlu durumda buna **gradyan**) denir. Kayıp fonksiyonunun parametrelere göre türevini hesaplayıp hatayı azaltacak şekilde parametreleri değiştirebiliriz. Bu, aşağıdaki gibi formelleştirilebilir:

* Parametreleri rastgele w değerleriyle başlatın<sup>(0)</sup>, b<sup>(0)</sup>
* Aşağıdaki adımı birçok kez tekrarlayın:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Eğitim sırasında optimizasyon adımlarının tüm veri kümesi dikkate alınarak hesaplanması gerekir (kaybın tüm eğitim örnekleri üzerinden toplam olarak hesaplandığını unutmayın). Ancak gerçek hayatta veri kümesinin adı verilen küçük bölümlerini kullanırız: **mini yığınlar**, ve gradyanları verilerin bir alt kümesine dayanarak hesaplarız. Alt küme her seferinde rastgele seçildiği için bu yönteme **stokastik gradyan inişi** (SGD).

## Çok Katmanlı Algılayıcılar ve Geri Yayılım

Yukarıda gördüğümüz gibi, tek katmanlı bir ağ doğrusal olarak ayrılabilen sınıfları sınıflandırabilir. Daha zengin bir model oluşturmak için ağın birkaç katmanını birleştirebiliriz. Matematiksel olarak bu, fonksiyonun *f* daha karmaşık bir biçime sahip olacağı ve birkaç adımda hesaplanacağı anlamına gelir:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Burada, &alpha; bir **doğrusal olmayan aktivasyon fonksiyonudur**, &sigma; bir softmax fonksiyonudur ve parametreler &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradyan inişi algoritması aynı kalır, ancak gradyanları hesaplamak daha zorlaşır. Zincir türev kuralı sayesinde türevleri şöyle hesaplayabiliriz:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Zincir türev kuralı, kayıp fonksiyonunun parametrelere göre türevlerini hesaplamak için kullanılır.

Bu ifadelerin en solundaki kısmın hepsinde aynı olduğuna dikkat edin; dolayısıyla türevleri kayıp fonksiyonundan başlayıp hesaplama grafiği boyunca "geriye doğru" ilerleyerek verimli bir şekilde hesaplayabiliriz. Bu nedenle çok katmanlı bir algılayıcıyı eğitme yöntemine **geri yayılım**, ya da 'backprop' denir.



> YAPILACAK: görsel atfı

> ✅ Backprop'u not defteri örneğimizde çok daha ayrıntılı ele alacağız.  

## Sonuç

Bu derste kendi sinir ağı kitaplığımızı oluşturduk ve bunu basit bir iki boyutlu sınıflandırma görevinde kullandık.

## 🚀 Görev

Ekteki not defterinde, çok katmanlı algılayıcılar oluşturup eğitmek için kendi çerçevenizi uygulayacaksınız. Modern sinir ağlarının nasıl çalıştığını ayrıntılı olarak görebileceksiniz.

OwnFramework not defterine geçin ve içindeki adımları uygulayın.



## Gözden Geçirme ve Bireysel Çalışma

Geri yayılım, yapay zekâ ve makine öğreniminde kullanılan yaygın bir algoritmadır ve daha ayrıntılı incelenmeye değerdir

## Ödev

Bu laboratuvarda, MNIST el yazısı rakam sınıflandırmasını çözmek için bu derste oluşturduğunuz çerçeveyi kullanmanız isteniyor.

* Talimatlar
* Not defteri

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->