# Sinir Ağlarına Giriş: Perceptron

Modern bir sinir ağına benzer bir şeyi uygulamaya yönelik ilk girişimlerden biri, 1957'de Cornell Havacılık Laboratuvarı'ndan Frank Rosenblatt tarafından gerçekleştirildi. "Mark-1" adlı bu donanım uygulaması, üçgen, kare ve daire gibi temel geometrik şekilleri tanımak üzere tasarlanmıştı.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/tr/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/tr/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Görseller Wikipedia'dan

Bir giriş görüntüsü 20x20'lik bir fotosel dizisiyle temsil ediliyordu; dolayısıyla sinir ağının 400 girişi ve bir ikili çıkışı vardı. Basit bir ağ, nöron olarak da adlandırılan bir **eşik mantık birimi**. içeriyordu. Sinir ağı ağırlıkları, eğitim aşamasında elle ayarlanması gereken potansiyometreler gibi işlev görüyordu.

> ✅ Potansiyometre, kullanıcının bir devrenin direncini ayarlamasını sağlayan bir aygıttır.

> The New York Times, o dönemde perceptron hakkında şunları yazdı: *... bir elektronik bilgisayarın embriyosu [the Navy] Donanmanın yürüyebileceğini, konuşabileceğini, görebileceğini, yazabileceğini, kendini yeniden üretebileceğini ve varlığının bilincinde olabileceğini umduğu.*

## Perceptron Modeli

Modelimizde N özellik bulunduğunu varsayalım; bu durumda girdi vektörü N boyutunda olur. Perceptron, bir **ikili sınıflandırma** modelidir; yani iki girdi verisi sınıfını birbirinden ayırabilir. Her girdi vektörü x için perceptronumuzun çıktısının, sınıfa bağlı olarak +1 veya -1 olacağını varsayacağız. Çıktı şu formülle hesaplanır:

y(x) = f(w<sup>T</sup>x)

burada f, basamak etkinleştirme fonksiyonudur

## Perceptronun Eğitilmesi

Bir perceptronu eğitmek için, değerlerin çoğunu doğru sınıflandıran, yani en küçük **hatayı**. veren bir w ağırlık vektörü bulmamız gerekir. Bu hata, **perceptron ölçütü** olarak şu şekilde tanımlanır:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

burada:

* Toplam, yanlış sınıflandırmayla sonuçlanan i eğitim veri noktaları üzerinde alınır
* x<sub>i</sub> girdi verisidir ve t<sub>i</sub> negatif ve pozitif örnekler için sırasıyla -1 veya +1 değerini alır.

Bu ölçüt, w ağırlıklarının bir fonksiyonu olarak değerlendirilir ve bunu en aza indirmemiz gerekir. Genellikle, **gradyan inişi** yöntemi kullanılır. Bu yöntemde, başlangıçta bazı w ağırlıkları belirlenir<sup>(0)</sup>ve ardından her adımda ağırlıklar şu formüle göre güncellenir:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Burada &eta; sözde **öğrenme oranı**, ve &nabla;E(w) ifadesi, E'nin **gradyanını** belirtir. Gradyanı hesapladıktan sonra şu sonuca ulaşırız:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Python'daki algoritma şöyle görünür:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Sonuç

Bu derste, ikili sınıflandırma modeli olan perceptronu ve bir ağırlık vektörü kullanarak nasıl eğitileceğini öğrendiniz.

## 🚀 Meydan Okuma

Kendi perceptronunuzu oluşturmayı denemek isterseniz, Azure ML tasarımcısını kullanan Microsoft Learn'deki bu laboratuvarı deneyin


## Gözden Geçirme ve Kendi Kendine Çalışma

Perceptronu örnek bir problemi ve gerçek yaşam problemlerini çözmek için nasıl kullanabileceğimizi görmek ve öğrenmeye devam etmek için Perceptron not defterine gidin.

Perceptronlar hakkında ilginç bir makale de burada.

## Ödev

Bu derste, ikili sınıflandırma görevi için bir perceptron uyguladık ve bunu el yazısıyla yazılmış iki rakamı sınıflandırmak için kullandık. Bu laboratuvarda, rakam sınıflandırma problemini bütünüyle çözmeniz, yani verilen bir görüntüye hangi rakamın karşılık gelme olasılığının en yüksek olduğunu belirlemeniz isteniyor.

* Yönergeler
* Not defteri

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->