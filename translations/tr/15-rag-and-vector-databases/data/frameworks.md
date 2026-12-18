# Sinir Ağı Çerçeveleri

Daha önce öğrendiğimiz gibi, sinir ağlarını verimli bir şekilde eğitebilmek için iki şey yapmamız gerekir:

* Tensörler üzerinde işlem yapmak; ör. çarpma, toplama ve sigmoid veya softmax gibi bazı fonksiyonları hesaplamak
* Gradyan inişi optimizasyonunu gerçekleştirmek için tüm ifadelerin gradyanlarını hesaplamak



İlk kısmı `numpy` kütüphanesi yapabilse de gradyanları hesaplamak için bir mekanizmaya ihtiyacımız var. Önceki bölümde geliştirdiğimiz çerçevemizde, geri yayılımı gerçekleştiren `backward` yönteminin içindeki tüm türev fonksiyonlarını elle programlamamız gerekiyordu. İdeal olarak bir çerçeve, tanımlayabileceğimiz *herhangi bir ifadenin* gradyanlarını hesaplama olanağı sunmalıdır.

Bir diğer önemli nokta, GPU'da veya TPU gibi başka özel hesaplama birimlerinde hesaplamalar yapabilmektir. Derin sinir ağı eğitimi *çok fazla* hesaplama gerektirir ve bu hesaplamaları GPU'larda paralelleştirebilmek çok önemlidir.

> ✅ 'Paralelleştirmek' terimi, hesaplamaları birden fazla cihaza dağıtmak anlamına gelir.

Günümüzde en popüler iki sinir ağı çerçevesi TensorFlow ve PyTorch'tur. Her ikisi de hem CPU hem de GPU'da tensörlerle çalışmak için düşük seviyeli bir API sunar. Düşük seviyeli API'nin yanı sıra, sırasıyla Keras ve PyTorch Lightning olarak adlandırılan daha yüksek seviyeli API'ler de vardır.

Düşük Seviyeli API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Yüksek Seviyeli API| Keras| PyTorch

**Her iki çerçevenin de düşük seviyeli API'leri** "hesaplama grafikleri" olarak adlandırılan yapıları oluşturmanıza olanak tanır **hesaplama grafikleri**. Bu grafik, çıktının nasıl hesaplanacağını tanımlar (genellikle kayıp fonksiyonu) verilen giriş parametreleriyle ve kullanılabilir olması durumunda GPU'da hesaplanmak üzere gönderilebilir. Bu hesaplama grafiğini türetmek ve gradyanları hesaplamak için kullanılabilecek fonksiyonlar vardır; bu gradyanlar daha sonra model parametrelerini optimize etmek için kullanılabilir.

**Yüksek seviyeli API'ler** sinir ağlarını büyük ölçüde **katmanlar dizisi**, olarak ele alır ve çoğu sinir ağının oluşturulmasını çok daha kolaylaştırır. Modeli eğitmek için genellikle verileri hazırlamak ve ardından işi yapacak bir `fit` fonksiyonu çağırmak gerekir.

Yüksek seviyeli API, birçok ayrıntıyla uğraşmadan tipik sinir ağlarını çok hızlı bir şekilde oluşturmanıza olanak tanır. Aynı zamanda düşük seviyeli API, eğitim süreci üzerinde çok daha fazla kontrol sağlar; bu nedenle yeni sinir ağı mimarileriyle uğraşırken araştırmalarda sıkça kullanılır.

Her iki API'yi birlikte kullanabileceğinizi anlamak da önemlidir; ör. düşük seviyeli API'yi kullanarak kendi ağ katmanı mimarinizi geliştirebilir, ardından bunu yüksek seviyeli API ile oluşturulup eğitilen daha büyük bir ağın içinde kullanabilirsiniz. Ya da yüksek seviyeli API'yi kullanarak katmanlar dizisi biçiminde bir ağ tanımlayabilir ve optimizasyonu gerçekleştirmek için kendi düşük seviyeli eğitim döngünüzü kullanabilirsiniz. Her iki API de aynı temel kavramları kullanır ve birlikte iyi çalışacak şekilde tasarlanmıştır.

## Öğrenme

Bu kursta içeriğin büyük bölümünü hem PyTorch hem de TensorFlow için sunuyoruz. Tercih ettiğiniz çerçeveyi seçip yalnızca ilgili not defterlerini inceleyebilirsiniz. Hangi çerçeveyi seçeceğinizden emin değilseniz, internette şu konudaki tartışmaları okuyun: **PyTorch ve TensorFlow karşılaştırması**. Daha iyi anlamak için her iki çerçeveyi de inceleyebilirsiniz.

Mümkün olduğunda basitlik için yüksek seviyeli API'leri kullanacağız. Ancak sinir ağlarının nasıl çalıştığını temelden anlamanın önemli olduğuna inanıyoruz; bu nedenle başlangıçta düşük seviyeli API ve tensörlerle çalışmaya başlıyoruz. Bununla birlikte, hızlıca başlamak istiyorsanız ve bu ayrıntıları öğrenmeye çok zaman ayırmak istemiyorsanız, bunları atlayıp doğrudan yüksek seviyeli API not defterlerine geçebilirsiniz.

## ✍️ Alıştırmalar: Çerçeveler

Öğrenmeye şu not defterlerinde devam edin:

Düşük Seviyeli API | TensorFlow+Keras Not Defteri | PyTorch
--------------|-------------------------------------|--------------------------------
Yüksek Seviyeli API| Keras | *PyTorch Lightning*

Çerçevelerde ustalaştıktan sonra, aşırı öğrenme kavramını gözden geçirelim.

# Aşırı Öğrenme

Aşırı öğrenme, makine öğrenmesinde son derece önemli bir kavramdır ve bunu doğru anlamak çok önemlidir!

Aşağıdaki grafiklerde gösterilen 5 noktanın yaklaştırılmasıyla ilgili şu problemi ele alalım (ile gösterilen `x` aşağıdaki grafiklerde):

!doğrusal | aşırı uyum
-------------------------|--------------------------
**Doğrusal model, 2 parametre** | **Doğrusal olmayan model, 7 parametre**
Eğitim hatası = 5.3 | Eğitim hatası = 0
Doğrulama hatası = 5.1 | Doğrulama hatası = 20

* Solda, iyi bir düz çizgi yaklaşımı görüyoruz. Parametre sayısı yeterli olduğundan model, noktaların dağılımının ardındaki fikri doğru kavrıyor.
* Sağda ise model çok güçlü. Yalnızca 5 noktamız, modelde de 7 parametremiz olduğundan model, tüm noktalardan geçecek şekilde ayarlanabilir ve böylece eğitim hatası 0 olur. Ancak bu, modelin verilerin ardındaki doğru örüntüyü anlamasını engeller; dolayısıyla doğrulama hatası çok yüksektir.

Modelin karmaşıklığı (parametre sayısı) ile eğitim örneği sayısı arasında doğru bir denge kurmak çok önemlidir.

## Aşırı öğrenme neden oluşur?

  * Yeterli eğitim verisi olmaması
  * Aşırı güçlü model
  * Giriş verilerinde çok fazla gürültü olması

## Aşırı öğrenme nasıl tespit edilir?

Yukarıdaki grafikten de görebileceğiniz gibi, aşırı öğrenme eğitim hatasının çok düşük, doğrulama hatasının ise yüksek olmasıyla tespit edilebilir. Normalde eğitim sırasında hem eğitim hem de doğrulama hatalarının azalmaya başladığını görürüz; ardından bir noktada doğrulama hatası azalmayı bırakıp yükselmeye başlayabilir. Bu, aşırı öğrenmenin işareti ve muhtemelen bu noktada eğitimi durdurmamız gerektiğinin göstergesidir (ya da en azından modelin bir anlık görüntüsünü almamız gerekir).

aşırı öğrenme

## Aşırı öğrenme nasıl önlenir?

Aşırı öğrenmenin oluştuğunu görüyorsanız aşağıdakilerden birini yapabilirsiniz:

 * Eğitim verisi miktarını artırın
 * Modelin karmaşıklığını azaltın
 * Daha sonra ele alacağımız Dropout gibi bir düzenlileştirme tekniği kullanın.

## Aşırı Öğrenme ve Yanlılık-Varyans Dengesi

Aşırı öğrenme, aslında istatistikte Yanlılık-Varyans Dengesi adı verilen daha genel bir sorunun özel bir durumudur. Modelimizdeki olası hata kaynaklarını ele alırsak iki tür hata görebiliriz:

* **Yanlılık hataları** algoritmamızın eğitim verileri arasındaki ilişkiyi doğru şekilde yakalayamamasından kaynaklanır. Bunun nedeni modelimizin yeterince güçlü olmaması olabilir (**yetersiz öğrenme**).
* **Varyans hataları**, modelin anlamlı ilişki yerine giriş verilerindeki gürültüyü yaklaştırmasından kaynaklanır (**aşırı öğrenme**).

Eğitim sırasında yanlılık hatası azalırken (modelimiz veriye yaklaşmayı öğrendikçe)varyans hatası artar. Aşırı öğrenmeyi tespit ettiğimizde (eğitimi elle durdurarak) ya da otomatik olarak (düzenlileştirme uygulayarak) aşırı öğrenmeyi önlemek için eğitimi durdurmak önemlidir.

## Sonuç

Bu derste, en popüler iki yapay zekâ çerçevesi olan TensorFlow ve PyTorch'un çeşitli API'leri arasındaki farkları öğrendiniz. Ayrıca çok önemli bir konu olan aşırı öğrenmeyi de öğrendiniz.

## 🚀 Meydan Okuma

Eşlik eden not defterlerinin alt kısmında 'görevler' bulacaksınız; not defterlerini inceleyin ve görevleri tamamlayın.

## Gözden Geçirme ve Bireysel Çalışma

Şu konular hakkında araştırma yapın:

- TensorFlow
- PyTorch
- Aşırı öğrenme

Kendinize şu soruları sorun:

- TensorFlow ve PyTorch arasındaki fark nedir?
- Aşırı öğrenme ile yetersiz öğrenme arasındaki fark nedir?

## Ödev

Bu laboratuvarda, PyTorch veya TensorFlow kullanarak tek ve çok katmanlı tam bağlantılı ağlarla iki sınıflandırma problemini çözmeniz isteniyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->