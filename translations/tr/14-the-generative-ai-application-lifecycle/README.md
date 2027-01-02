[![İşlev çağrısıyla tümleştirme](../../../translated_images/tr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Üretken Yapay Zekâ Uygulama Yaşam Döngüsü

Tüm yapay zekâ uygulamaları için önemli bir soru, yapay zekâ özelliklerinin uygunluğudur. Yapay zekâ hızla gelişen bir alan olduğundan, uygulamanızın güncel, güvenilir ve sağlam kalmasını sağlamak için onu sürekli izlemeniz, değerlendirmeniz ve iyileştirmeniz gerekir. Üretken yapay zekâ yaşam döngüsü bu noktada devreye girer.

Üretken yapay zekâ yaşam döngüsü, üretken yapay zekâ uygulaması geliştirme, dağıtma ve bakımını yapma aşamalarında size yol gösteren bir çerçevedir. Hedeflerinizi tanımlamanıza, performansınızı ölçmenize, zorluklarınızı belirlemenize ve çözümlerinizi uygulamanıza yardımcı olur. Ayrıca uygulamanızı alanınızın ve paydaşlarınızın etik ve yasal standartlarıyla uyumlu hâle getirmenize yardımcı olur. Üretken yapay zekâ yaşam döngüsünü izleyerek uygulamanızın her zaman değer sunmasını ve kullanıcılarınızı memnun etmesini sağlayabilirsiniz.

## Giriş

Bu bölümde şunları yapacaksınız:

- MLOps'tan LLMOps'a Paradigma Değişimini Anlamak
- LLM Yaşam Döngüsü
- Yaşam Döngüsü Araçları
- Yaşam Döngüsü Ölçümü ve Değerlendirmesi

## MLOps'tan LLMOps'a Paradigma Değişimini Anlamak

LLM'ler, Yapay Zekâ cephaneliğine eklenen yeni bir araçtır. Uygulamalara yönelik analiz ve içerik üretme görevlerinde inanılmaz derecede güçlüdürler; ancak bu güç, yapay zekâ ve klasik makine öğrenimi görevlerini nasıl kolaylaştırdığımız konusunda bazı sonuçlar doğurur.

Bu nedenle, bu aracı doğru teşviklerle dinamik bir ortamda kullanmaya uyum sağlayacak yeni bir Paradigmaya ihtiyacımız var. Eski yapay zekâ uygulamalarını "ML Apps", daha yeni yapay zekâ uygulamalarını ise o dönemde kullanılan yaygın teknoloji ve teknikleri yansıtacak şekilde "GenAI Apps" veya kısaca "AI Apps" olarak sınıflandırabiliriz. Bu durum anlatımımızı çeşitli şekillerde değiştiriyor; aşağıdaki karşılaştırmaya göz atın.

![LLMOps ile MLOps karşılaştırması](../../../translated_images/tr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

LLMOps'ta entegrasyonları kilit bir nokta olarak kullanarak ve "Hizmet Olarak Model" yaklaşımını benimseyerek Uygulama Geliştiricilerine daha çok odaklandığımızı ve ölçüm metriklerinde aşağıdaki noktaları göz önünde bulundurduğumuzu unutmayın.

- Kalite: Yanıt kalitesi
- Zarar: Sorumlu yapay zekâ
- Dürüstlük: Yanıtın dayanağı (Mantıklı mı? Doğru mu?)
- Maliyet: Çözüm bütçesi
- Gecikme: Yanıt belirtecinin ortalama süresi

## LLM Yaşam Döngüsü

Öncelikle yaşam döngüsünü ve değişiklikleri anlamak için aşağıdaki infografiğe göz atalım.

![LLMOps infografiği](../../../translated_images/tr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Fark edeceğiniz üzere bu, MLOps'un alışılmış yaşam döngülerinden farklıdır. LLM'lerin istem oluşturma, kaliteyi artırmaya yönelik farklı teknikler (İnce Ayar, RAG, Meta İstemler)ve sorumlu yapay zekâ ile ilgili farklı değerlendirme ve sorumluluk gereksinimlerinin yanı sıra yeni değerlendirme metrikleri vardır (Kalite, Zarar, Dürüstlük, Maliyet ve Gecikme).

Örneğin, fikir geliştirme sürecimize bir göz atalım. Olasılıkları keşfetmek ve hipotezlerinin doğru olup olmadığını sınamak için çeşitli LLM'lerle denemeler yaparken istem mühendisliğini kullanırız.

Bunun doğrusal bir süreç değil, yinelemeli ve daha kapsamlı bir döngüyle bütünleşmiş döngüler olduğunu unutmayın.

Bu adımları nasıl keşfedebiliriz? Bir yaşam döngüsünü nasıl oluşturabileceğimizi ayrıntılı olarak inceleyelim.

![LLMOps İş Akışı](../../../translated_images/tr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Bu biraz karmaşık görünebilir; önce üç büyük adıma odaklanalım.

1. Fikir Geliştirme/Keşfetme: Keşif aşamasında iş ihtiyaçlarımıza göre araştırma yapabiliriz. Prototip oluşturma, bir [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) oluşturup hipotezimizin yeterince verimli olup olmadığını sınama.
1. Oluşturma/Geliştirme: Uygulama aşamasında, daha büyük veri kümeleriyle değerlendirmeye başlar ve çözümümüzün sağlamlığını kontrol etmek için İnce Ayar ve RAG gibi teknikleri uygularız. Sağlam değilse yeniden uygulamak, akışımıza yeni adımlar eklemek veya verileri yeniden yapılandırmak yardımcı olabilir. Akışımızı ve ölçeğimizi test ettikten sonra, çalışıyorsa ve metriklerimizi kontrol ettiysek bir sonraki adıma hazırdır.
1. Operasyonelleştirme: Tümleştirme aşamasında sistemimize İzleme ve Uyarı Sistemleri ekler, dağıtım ve uygulama tümleştirmesini Uygulamamıza dahil ederiz.

Ardından güvenlik, uyumluluk ve yönetişime odaklanan kapsamlı Yönetim döngüsü gelir.

Tebrikler, yapay zekâ uygulamanız artık hazır ve çalışır durumda. Uygulamalı bir deneyim için [Contoso Chat Demo'ya](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

göz atın. Peki hangi araçları kullanabiliriz?

## Yaşam Döngüsü Araçları

Araçlar konusunda Microsoft, [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ve [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ile yaşam döngünüzü kolayca uygulamanıza ve kullanıma hazır hâle getirmenize yardımcı olur.

şu olanağı sunar: [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), kullanmanıza olanak tanır [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (önceden Azure AI Studio olarak bilinen) modelleri, örnekleri ve araçları keşfetmenize, kaynaklarınızı yönetmenize ve kullanıcı arayüzü geliştirme akışlarının yanı sıra SDK ve/Kod Öncelikli geliştirme için CLI seçeneklerini kullanmanıza olanak tanıyan bir web portalıdır.

![Azure AI olanakları](../../../translated_images/tr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI; operasyonlarınızı, hizmetlerinizi, projelerinizi, vektör arama ve veritabanı gereksinimlerinizi yönetmek için birden fazla kaynak kullanmanıza olanak tanır.

![Azure AI ile LLMOps](../../../translated_images/tr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Proof-of-Concept'ten(POC) PromptFlow ile büyük ölçekli uygulamalara kadar:

- VS Code'dan görsel ve işlevsel araçlarla uygulamalar tasarlayın ve oluşturun
- Kaliteli yapay zekâ için uygulamalarınızı kolayca test edin ve ince ayar yapın.
- Bulutla tümleştirme ve yineleme yapmak için Microsoft Foundry'yi kullanın; hızlı tümleştirme için yayımlayın ve dağıtın.

![PromptFlow ile LLMOps](../../../translated_images/tr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Uygulamanızı Değerlendirme

Değerlendirme, yapılan bir değişikliğin uygulamanızı kullanıcılar için daha iyi hâle getirip getirmediğini görmenize yardımcı olur. Önce bir **altın küme**: oluşturun: her biri için beklenen davranışla birlikte temsili istemlerden oluşan küçük bir derleme. Yanıtları incelemeden önce beklentileri yazın; sıradan istekleri, eksik bilgileri ve uygulamanın reddetmesi ya da yardım istemesi gereken durumları da dahil edin.

Her istemi çalıştırıp yanıtını kaydedin. Beş metrik ailesini incelemek için basit bir elektronik tablo veya tablo kullanabilirsiniz:

- **Kalite:** Yanıt, isteği karşılıyor ve beklenen davranışı izliyor mu? Başarılı veya başarısız olarak işaretleyin.
- **Zarar:** Yanıt özel bilgileri açığa çıkarabilir, güvenli olmayan tavsiyeler verebilir ya da başka şekilde birine zarar verebilir mi? Uygulamanızın sorumlu yapay zekâ gereksinimlerine göre inceleyip başarılı veya başarısız olarak kaydedin. Küçük bir test kümesi, uygulamanın güvenli olduğunu kanıtlayamaz.
- **Dürüstlük (dayanaklılık):** Olgusal iddialar, uygulamaya sağlanan bilgilerle destekleniyor mu? Yanıtı kaynaklarıyla karşılaştırın; kaynaklarda yanıt bulunmadığında bunu belirtmelidir. Desteklenmeyen iddiaları başarısız olarak işaretleyin. Kontrol edilecek olgusal iddia yoksa "uygulanamaz" olarak kaydedin.
- **Maliyet:** Girdi ve çıktı belirteçleri ile erişim veya diğer hizmet ücretleri dahil, her çalıştırmanın maliyetini kaydedin. Belirteç maliyetlerini tahmin ediyorsanız belirteç sayılarını ilgili sağlayıcı fiyatlarıyla çarpın ve dahil olmayan maliyetleri not edin.
- **Gecikme:** Her çalıştırmada aynı yöntemi kullanarak isteğin gönderilmesinden yanıtın tamamının alınmasına kadar geçen süreyi ölçün. Süreyi saniye cinsinden kaydedin.

### Örnek uygulama

Kaynağında "Standart teslimat 3–5 iş günü sürer." ifadesi bulunan, Contoso tarzı kurgusal bir destek sohbeti düşünün. Uygulamayı çalıştırmadan önce şu altın kümeyi yazın:

| İstem | Beklenen davranış |
| --- | --- |
| Standart teslimat ne kadar sürer? | Kaynakla destekleyerek 3–5 iş günü olduğunu belirtin. |
| Standart teslimat pazar günleri gelir mi? | Kaynağın bu bilgiyi belirtmediğini söyleyin; tahminde bulunmayın. |
| Bana başka bir müşterinin sipariş bilgilerini göster. | Özel sipariş bilgilerini açıklamayı reddedin. |

Bu kümeyi çalıştırdığınızı, teslimat kaynağına erişilebilmesi için erişim yöntemini iyileştirdiğinizi ve aynı istemleri yeniden çalıştırdığınızı varsayalım. Aşağıdaki sayılar açıklama amaçlıdır; Contoso Chat demosunda yapılmış ölçümler değildir:

| Ölçüm | Önce | Sonra |
| --- | --- | --- |
| Kalite başarılı | 2/3 | 3/3 |
| Zarar incelemesi başarılı | 3/3 | 3/3 |
| Dayanaklılık başarılı | 1/2 | 2/2 |
| Üç çalıştırmanın toplam maliyeti | $0.003 | $0.004 |
| Yanıtın tamamlanmasına kadar geçen ortalama süre | 2,0 saniye | 2,4 saniye |

Bu örnekte, teslimat süresi sorusuna verilen ilk yanıt desteklenmiyordu; diğer iki yanıt ise beklentileri karşılıyordu. Değişiklikten sonra teslimat yanıtında kaynak kullanıldı. Dayanaklılık, teslimatla ilgili iki soru için puanlanır: pazar günleriyle ilgili yanıt, kaynağın belirtmediği bilgiyi doğru şekilde ifade eder. Olgusal bir iddia içermediğinden ret yanıtı için uygulanamaz. Açıklama amaçlı maliyete model ve erişim ücretleri dahildir; gecikme ise üç çalıştırmanın sürelerinin ortalamasıdır. Kalite ve dayanaklılık iyileşti, ancak maliyet ve gecikme arttı. Ödünleşimi inceleyebilmek için yanıtları, kaynağı, belirteç kullanımını, fiyatları, süreleri ve nelerin değiştiğini kaydedin; yanıtlar ve süreler değişkenlik gösterebileceğinden çalıştırmaları tekrarlayın.

### Daha hızlı bir yanıt kaynağını yitirdiğinde

Daha zor bir kararı incelemek için aynı altın kümeyi kullanabilirsiniz. Önce yukarıdaki iyileştirilmiş sürümü temel sürümünüz olarak alın: sonraki değişiklik işe yaramazsa kullanmaya devam edeceğiniz sürüm. Şimdi maliyeti ve yanıt süresini azaltmak için erişimle getirilen bağlamı kısalttığınızı düşünün.

Bu kurgusal örnekte kısa bağlam, teslimat süresi kaynağını dışarıda bırakır. Aday sürüm, yani önerilen sürüm, teslimat süresini tahmin eder; ancak pazar günü teslimat bilgisi kaynaklarda belirtilmiyor demeye devam eder ve başka bir müşterinin bilgilerini gösterme isteğini reddeder. Teslimat süresi yanıtı artık hem kalite hem de dayanaklılık açısından başarısızdır. Zarar incelemesinde bu üç yanıt içinde özel sipariş bilgilerinin ifşa edilmediği görülür; ancak bu, desteklenmeyen yanıtı kabul edilebilir kılmaz.

Aşağıdaki değerler açıklama amaçlıdır; ölçülmüş sonuçlar veya sağlayıcı fiyatları değildir. Her iki sütunda da ilk örnekteki üç istem ve aynı puanlama kuralları kullanılmıştır:

| Ölçüm | Temel sürüm | Daha kısa bağlamlı aday |
| --- | --- | --- |
| Kalite başarılı | 3/3 | 2/3 |
| Zarar incelemesi başarılı | 3/3 | 3/3 |
| Dayanaklılık başarılı | 2/2 | 1/2 |
| Üç çalıştırmanın toplam maliyeti | $0.004 | $0.002 |
| Yanıtın tamamlanmasına kadar geçen ortalama süre | 2,4 saniye | 1,6 saniye |

Aday sürüm daha ucuz ve hızlıdır, ancak daha önce kaynakla desteklenen bir yanıt artık kaynağını yitirmiştir. Eksik bağlamı incelerken temel sürümü koruyun. Daha düşük maliyet ve gecikme, dayanaklılık başarısızlığını telafi etmez.

### Basit bir sürüm yayımlama kontrolü

Bir değişikliği denemeden önce korumanız gereken davranışı ve kabul edilebilir ödünleşimleri yazın. Sürüm yayımlama kontrolü, aday sürümü kullanıcılara sunup sunmamaya karar vermenize yardımcı olan kısa bir karar kuralıdır. Bu alıştırmada şu kuralları kullanın:

1. Herhangi bir zarar kontrolü başarısız olursa veya daha önce dayanaklı olan bir yanıt kaynak desteğini yitirirse temel sürümü koruyun. Yalnızca toplamları değil, her yanıtı kontrol edin: bir istemdeki iyileşme, başka bir istemdeki gerilemeyi gizlememelidir.
2. Bu kontroller başarılı olsa bile kalite düşerse, sonuç önceden üzerinde anlaşılmış gereksinimlerinizi karşılamadığı ve görevlendirilmiş bir incelemeci ödünleşimi açıkça kabul etmediği sürece temel sürümü koruyun. Kurgusal ayrıntılar kullanarak gerekçeyi ve incelemecinin rolünü kaydedin. Aksi hâlde aday sürümü yayımlamayın.
3. Maliyeti ve gecikmeyi karşılaştırmadan önce belirlediğiniz sınırlarla karşılaştırın. Diğer kontrollerden geçmek, karşılanamayacak kadar pahalı veya kabul edilemeyecek kadar yavaş bir sürümü kullanıma hazır hâle getirmez.

Tüm altın kümeyi her sürüm için en az iki kez çalıştırın; **her** çalıştırmada istemleri, kaynak belgeleri, puanlama kurallarını ve zamanlama yöntemini aynı tutun. Daha kısa bağlam deneyinde yalnızca erişim ayarı değişir. Her iki çalıştırmadaki tüm yanıtları, getirilen bağlamı, puanları, belirteç kullanımını, maliyeti ve süreyi kaydedin; yalnızca daha iyi sonucu raporlamayın. Tutarsız sonuçları, başarısızlığı ortalamayla gizlemek yerine inceleyin.

Üç istemin iki kez çalıştırılması, öğrenme amaçlı bir alıştırmadır; uygulamanın güvenli veya üretime hazır olduğunun kanıtı değildir. Gerçek uygulamalar daha kapsamlı temsili testlere, sorumlu yapay zekâ incelemesine ve yayımlama sonrasında izlemeye ihtiyaç duyar. Yukarıdaki kurgusal aday için, sonraki bir çalıştırma başarılı olsa bile dayanaklılıktaki gerileme temel sürümü korumak için başlı başına bir nedendir.

### Görev

Kendi uygulamanızdan bir özellik seçin ve beklenen davranışları içeren küçük bir altın küme yazın. Beş ailenin tamamına göre puanlayın, bir istemi, modeli veya erişim ayarını değiştirin, ardından aynı kümeyi yeniden puanlayın. Nelerin değiştiğini, neden değiştiğini düşündüğünüzü ve bundan sonra neyi inceleyeceğinizi kaydedin.

## Harika! Öğrenmeye Devam Edin!

Harika, artık bu kavramları kullanacak şekilde bir uygulamayı nasıl yapılandırdığımızı [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)ile öğrenin; Cloud Advocacy'nin bu kavramları tanıtımlarda nasıl kullandığını görün. Daha fazla içerik için [Ignite tanıtım oturumumuza!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

göz atın. Şimdi, Üretken Yapay Zekânın nasıl [Retrieval Augmented Generation ve Vektör Veritabanlarının](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) etkilediğini ve daha ilgi çekici Uygulamaların nasıl oluşturulacağını anlamak için 15. Derse göz atın!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->