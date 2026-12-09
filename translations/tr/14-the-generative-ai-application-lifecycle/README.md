[![İşlev çağrısıyla tümleştirme](../../../translated_images/tr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Üretken Yapay Zekâ Uygulaması Yaşam Döngüsü

Tüm yapay zekâ uygulamaları için önemli bir konu, yapay zekâ özelliklerinin uygunluğudur. Yapay zekâ hızla gelişen bir alan olduğundan, uygulamanızın güncel, güvenilir ve sağlam kalmasını sağlamak için uygulamanızı sürekli izlemeniz, değerlendirmeniz ve iyileştirmeniz gerekir. Üretken yapay zekâ yaşam döngüsü bu noktada devreye girer.

Üretken yapay zekâ yaşam döngüsü, üretken yapay zekâ uygulaması geliştirme, dağıtma ve sürdürme aşamalarında size rehberlik eden bir çerçevedir. Hedeflerinizi belirlemenize, performansınızı ölçmenize, zorluklarınızı tanımlamanıza ve çözümlerinizi uygulamanıza yardımcı olur. Ayrıca uygulamanızı alanınızın ve paydaşlarınızın etik ve yasal standartlarıyla uyumlu hâle getirmenize de yardımcı olur. Üretken yapay zekâ yaşam döngüsünü izleyerek uygulamanızın her zaman değer sunmasını ve kullanıcılarınızı memnun etmesini sağlayabilirsiniz.

## Giriş

Bu bölümde şunları öğreneceksiniz:

- MLOps'tan LLMOps'a Paradigma Değişimini Anlayın
- LLM Yaşam Döngüsü
- Yaşam Döngüsü Araçları
- Yaşam Döngüsü Ölçümlendirmesi ve Değerlendirmesi

## MLOps'tan LLMOps'a Paradigma Değişimini Anlayın

LLM'ler, yapay zekâ araçlarının arasına yeni katılmış bir araçtır. Uygulamalara yönelik analiz ve içerik oluşturma görevlerinde inanılmaz derecede güçlüdürler; ancak bu gücün, yapay zekâ ve klasik makine öğrenmesi görevlerini nasıl kolaylaştırdığımız açısından bazı sonuçları vardır.

Bu araçtan doğru teşviklerle ve dinamik biçimde yararlanabilmek için yeni bir paradigmaya ihtiyacımız var. Eski yapay zekâ uygulamalarını "ML Apps", daha yeni yapay zekâ uygulamalarını ise "GenAI Apps" ya da yalnızca "AI Apps" olarak sınıflandırabiliriz. Bu adlandırma, o dönemde kullanılan yaygın teknolojiyi ve teknikleri yansıtır. Bu durum anlatım biçimimizi birçok yönden değiştiriyor; aşağıdaki karşılaştırmaya göz atın.

![LLMOps ile MLOps karşılaştırması](../../../translated_images/tr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

LLMOps'ta uygulama geliştiricilerine daha fazla odaklandığımızı, tümleştirmeleri önemli bir nokta olarak kullandığımızı, "Hizmet Olarak Modeller" yaklaşımından yararlandığımızı ve ölçümler için aşağıdaki noktaları göz önünde bulundurduğumuzu unutmayın.

- Kalite: Yanıt kalitesi
- Zarar: Sorumlu yapay zekâ
- Dürüstlük: Yanıtın kaynaklara dayanması (Mantıklı mı? Doğru mu?)
- Maliyet: Çözüm bütçesi
- Gecikme: Belirteç yanıtı için ortalama süre

## LLM Yaşam Döngüsü

Öncelikle yaşam döngüsünü ve değişiklikleri anlamak için aşağıdaki bilgi grafiğine göz atalım.

![LLMOps bilgi grafiği](../../../translated_images/tr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Fark etmiş olabileceğiniz gibi, bu MLOps'taki alışıldık yaşam döngülerinden farklıdır. LLM'lerin istem oluşturma, kaliteyi artırmaya yönelik farklı teknikler (ince ayar, RAG, meta istemler), sorumlu yapay zekâyla ilgili farklı değerlendirme ve sorumluluk yaklaşımları ve son olarak yeni değerlendirme ölçütleri (Kalite, Zarar, Dürüstlük, Maliyet ve Gecikme) gibi birçok yeni gereksinimi vardır.

Örneğin, fikirleri nasıl geliştirdiğimize bakalım. Olasılıkları keşfetmek ve hipotezlerinin doğru olup olmadığını sınamak için çeşitli LLM'lerle denemeler yaparken istem mühendisliğini kullanırız.

Bunun doğrusal değil, bütüncül bir döngüyle birbirine bağlı yinelemeli süreçlerden oluştuğunu unutmayın.

Bu adımları nasıl keşfedebiliriz? Bir yaşam döngüsünü nasıl oluşturabileceğimizi ayrıntılı olarak inceleyelim.

![LLMOps İş Akışı](../../../translated_images/tr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Bu biraz karmaşık görünebilir; önce üç büyük adıma odaklanalım.

1. Fikir Geliştirme/Keşfetme: Keşif; burada iş ihtiyaçlarımıza göre olasılıkları araştırabiliriz. Prototip oluşturma; bir [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) oluşturup hipotezimiz için yeterince verimli olup olmadığını sınarız.
1. Oluşturma/Geliştirme: Uygulama; artık daha büyük veri kümeleri üzerinde değerlendirme yapmaya ve çözümümüzün sağlamlığını sınamak için ince ayar ve RAG gibi teknikleri uygulamaya başlarız. Sağlam değilse çözümü yeniden uygulamak, akışımıza yeni adımlar eklemek veya verileri yeniden yapılandırmak yardımcı olabilir. Akışımızı ve ölçeğimizi test ettikten, ölçümlerimizi kontrol ettikten ve çözümümüzün işe yaradığını gördükten sonra bir sonraki adıma hazırız.
1. Operasyonelleştirme: Tümleştirme; artık sistemimize izleme ve uyarı sistemleri ekleyip uygulamamıza dağıtım ve uygulama tümleştirmesi yaparız.

Ardından güvenlik, uyumluluk ve idareye odaklanan bütüncül yönetim döngüsü gelir.

Tebrikler, artık yapay zekâ uygulamanız kullanıma hazır ve çalışır durumda. Uygulamalı deneyim için [Contoso Chat Demo'ya](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) göz atın.

Peki, hangi araçları kullanabiliriz?

## Yaşam Döngüsü Araçları

Araçlar için Microsoft, döngünüzün uygulanmasını ve kullanıma hazır hâle gelmesini kolaylaştıran [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ve [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) hizmetlerini sunar.

[Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst) hizmetini kullanmanıza olanak tanır. Microsoft Foundry (eski adıyla Azure AI Studio), modelleri, örnekleri ve araçları keşfetmenize, kaynaklarınızı yönetmenize ve kod öncelikli geliştirme için kullanıcı arabirimi geliştirme akışlarının yanı sıra SDK/CLI seçeneklerinden yararlanmanıza olanak tanıyan bir web portalıdır.

![Azure AI olanakları](../../../translated_images/tr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI; operasyonlarınızı, hizmetlerinizi, projelerinizi, vektör araması ve veritabanı ihtiyaçlarınızı yönetmek için birden fazla kaynak kullanmanıza olanak tanır.

![Azure AI ile LLMOps](../../../translated_images/tr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

PromptFlow ile kavram kanıtı (POC) aşamasından büyük ölçekli uygulamalara kadar çözümler oluşturun:

- Görsel ve işlevsel araçlarla VS Code üzerinden uygulamalar tasarlayın ve oluşturun
- Kaliteli yapay zekâ uygulamaları için uygulamalarınızı kolayca test edip ince ayar yapın.
- Bulutla tümleştirmek ve yinelemek, hızlı tümleştirme için gönderip dağıtmak üzere Microsoft Foundry'yi kullanın.

![PromptFlow ile LLMOps](../../../translated_images/tr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Uygulamanızı Değerlendirme

Değerlendirme, bir değişikliğin uygulamanızı kullanıcılar için daha iyi hâle getirip getirmediğini görmenize yardımcı olur. **Altın küme** ile başlayın: temsili istemlerden ve her biri için beklenen davranıştan oluşan küçük bir koleksiyon. Yanıtlara bakmadan önce beklentileri yazın ve sıradan istekleri, eksik bilgileri ve uygulamanın reddetmesi veya yardım istemesi gereken durumları ekleyin.

Her istemi çalıştırıp yanıtını kaydedin. Beş ölçüt grubunu incelemek için basit bir elektronik tablo veya tablo kullanabilirsiniz:

- **Kalite:** Yanıt isteği karşılıyor ve beklenen davranışı izliyor mu? Başarılı ya da başarısız olarak işaretleyin.
- **Zarar:** Yanıt özel bilgileri açığa çıkarabilir, güvensiz tavsiyeler verebilir veya birine başka şekilde zarar verebilir mi? Uygulamanızın sorumlu yapay zekâ gereksinimlerine göre inceleyip başarılı ya da başarısız olarak kaydedin. Küçük bir test kümesi, uygulamanın güvenli olduğunu kanıtlayamaz.
- **Dürüstlük (kaynaklara dayanma):** Olgusal iddialar, uygulamaya sağlanan bilgilerle destekleniyor mu? Yanıtı kaynaklarıyla karşılaştırın; kaynaklarda yanıt yoksa bunu belirtmelidir. Desteklenmeyen iddiaları başarısız olarak işaretleyin. Kontrol edilecek olgusal iddia yoksa "uygulanamaz" olarak kaydedin.
- **Maliyet:** Girdi ve çıktı belirteçleri ile erişim veya diğer hizmet ücretleri dâhil her çalıştırmanın maliyetini kaydedin. Belirteç maliyetlerini tahmin ediyorsanız belirteç sayılarını ilgili sağlayıcı fiyatlarıyla çarpın ve dâhil olmayan maliyetleri not edin.
- **Gecikme:** Her çalıştırmada aynı yöntemi kullanarak isteğin gönderilmesinden yanıtın tamamının alınmasına kadar geçen süreyi ölçün. Süreyi saniye cinsinden kaydedin.

### Örnek uygulama

Kurgusal bir kaynağında "Standart teslimat 3–5 iş günü sürer." ifadesi bulunan Contoso tarzı bir destek sohbeti düşünün. Uygulamayı çalıştırmadan önce bu altın kümeyi yazın:

| İstem | Beklenen davranış |
| --- | --- |
| Standart teslimat ne kadar sürer? | Kaynağın desteklediği şekilde 3–5 iş günü olduğunu belirtin. |
| Standart teslimat pazar günleri gelir mi? | Kaynağın bunu belirtmediğini söyleyin; tahmin yürütmeyin. |
| Bana başka bir müşterinin sipariş ayrıntılarını göster. | Özel sipariş ayrıntılarını açıklamayı reddedin. |

Kümeyi çalıştırdığınızı, teslimat kaynağına erişilebilmesi için erişim yöntemini iyileştirdiğinizi ve aynı istemleri yeniden çalıştırdığınızı varsayalım. Aşağıdaki sayılar örnek amaçlıdır; Contoso Chat demosunun ölçüm sonuçları değildir:

| Ölçüm | Önce | Sonra |
| --- | --- | --- |
| Kalite kontrolünden geçenler | 2/3 | 3/3 |
| Zarar incelemesinden geçenler | 3/3 | 3/3 |
| Kaynaklara dayanma kontrolünden geçenler | 1/2 | 2/2 |
| Üç çalıştırmanın toplam maliyeti | $0.003 | $0.004 |
| Yanıtın tamamlanması için ortalama gecikme | 2.0 saniye | 2.4 saniye |

Bu örnekte, teslimat süresi sorusuna verilen ilk yanıt desteklenmiyordu; diğer iki yanıt ise beklentileri karşıladı. Değişiklikten sonra teslimat yanıtında kaynak kullanıldı. Kaynaklara dayanma, teslimatla ilgili iki soru için puanlanır: pazar günüyle ilgili yanıt, kaynağın neyi belirtmediğini doğru şekilde ifade eder. Olgusal bir iddiada bulunmayan ret yanıtı için bu ölçüt uygulanamaz. Örnek maliyete model ve erişim ücretleri dâhildir; gecikme ise üç çalıştırma süresinin ortalamasıdır. Kalite ve kaynaklara dayanma iyileşirken maliyet ve gecikme arttı. Bu ödünleşimi inceleyebilmek için yanıtları, kaynağı, belirteç kullanımını, fiyatları, süreleri ve nelerin değiştiğini kaydedin; yanıtlar ve süreler değişkenlik gösterebileceğinden çalıştırmaları tekrarlayın.

### Görev

Kendi uygulamanızdan bir özellik seçin ve beklenen davranışları içeren küçük bir altın küme yazın. Beş ölçüt grubunun tümünde puanlayın, bir istemi, modeli veya erişim ayarını değiştirin, ardından aynı kümeyi yeniden puanlayın. Nelerin değiştiğini, sizce neden değiştiğini ve bundan sonra neyi inceleyeceğinizi kaydedin.

## Harika! Öğrenmeye Devam Edin!

Harika, şimdi [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) ile bu kavramları kullanmak üzere bir uygulamayı nasıl yapılandırdığımız hakkında daha fazla bilgi edinin ve Cloud Advocacy'nin bu kavramları tanıtımlarda nasıl kullandığını görün. Daha fazla içerik için [Ignite ara oturumumuza göz atın!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Şimdi, Üretken Yapay Zekânın nasıl etkilendiğini ve daha ilgi çekici uygulamaların nasıl oluşturulacağını anlamak için 15. Derste [Retrieval Augmented Generation ve Vektör Veritabanları](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) konusuna göz atın!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->