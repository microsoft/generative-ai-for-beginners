[![Fonksiyon çağrısıyla tümleştirme](../../../translated_images/tr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Üretken Yapay Zekâ Uygulaması Yaşam Döngüsü

Tüm yapay zekâ uygulamaları için önemli bir soru, yapay zekâ özelliklerinin uygunluğudur. Yapay zekâ hızla gelişen bir alan olduğundan, uygulamanızın güncel, güvenilir ve sağlam kalmasını sağlamak için onu sürekli izlemeniz, değerlendirmeniz ve iyileştirmeniz gerekir. Üretken yapay zekâ yaşam döngüsü tam da bu noktada devreye girer.

Üretken yapay zekâ yaşam döngüsü, üretken yapay zekâ uygulaması geliştirme, dağıtma ve bakımını yapma aşamalarında size yol gösteren bir çerçevedir. Hedeflerinizi belirlemenize, performansınızı ölçmenize, zorluklarınızı saptamanıza ve çözümlerinizi uygulamanıza yardımcı olur. Ayrıca uygulamanızı alanınızın ve paydaşlarınızın etik ve yasal standartlarıyla uyumlu hâle getirmenize yardımcı olur. Üretken yapay zekâ yaşam döngüsünü izleyerek uygulamanızın her zaman değer sunmasını ve kullanıcılarınızı memnun etmesini sağlayabilirsiniz.

## Giriş

Bu bölümde şunları yapacaksınız:

- MLOps'tan LLMOps'a Paradigma Değişimini Anlayın
- LLM Yaşam Döngüsü
- Yaşam Döngüsü Araçları
- Yaşam Döngüsü Ölçümlendirmesi ve Değerlendirmesi

## MLOps'tan LLMOps'a Paradigma Değişimini Anlayın

LLM'ler, Yapay Zekâ cephaneliğindeki yeni bir araçtır. Uygulamalarda analiz ve içerik üretme görevlerinde inanılmaz derecede güçlüdürler; ancak bu güç, yapay zekâ ve klasik makine öğrenmesi görevlerini nasıl kolaylaştırdığımız konusunda bazı sonuçlar doğurur.

Bu nedenle, bu aracı doğru teşviklerle dinamik bir şekilde uyarlamak için yeni bir Paradigmaya ihtiyacımız var. Eski yapay zekâ uygulamalarını "ML Apps", yeni yapay zekâ uygulamalarını ise o dönemde yaygın olan teknoloji ve teknikleri yansıtacak şekilde "GenAI Apps" veya kısaca "AI Apps" olarak sınıflandırabiliriz. Bu, anlatımımızı çeşitli şekillerde değiştiriyor; aşağıdaki karşılaştırmaya göz atın.

![LLMOps ve MLOps karşılaştırması](../../../translated_images/tr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

LLMOps'ta uygulama geliştiricilerine daha fazla odaklandığımızı, tümleştirmeleri önemli bir nokta olarak kullandığımızı, "Hizmet Olarak Modeller" yaklaşımını benimsediğimizi ve ölçümler için aşağıdaki noktaları dikkate aldığımızı görebilirsiniz.

- Kalite: Yanıt kalitesi
- Zarar: Sorumlu yapay zekâ
- Dürüstlük: Yanıtın dayanağı (Mantıklı mı? Doğru mu?)
- Maliyet: Çözüm bütçesi
- Gecikme: Token yanıtı için ortalama süre

## LLM Yaşam Döngüsü

Öncelikle, yaşam döngüsünü ve değişiklikleri anlamak için aşağıdaki infografiğe göz atalım.

![LLMOps infografiği](../../../translated_images/tr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Gördüğünüz gibi bu, MLOps'taki alışılmış yaşam döngülerinden farklıdır. LLM'lerin istem oluşturma, kaliteyi artırmaya yönelik farklı teknikler (İnce Ayar, RAG, Meta İstemler), sorumlu yapay zekâyla ilgili farklı değerlendirme ve sorumlulukların yanı sıra yeni değerlendirme ölçütleri de (Kalite, Zarar, Dürüstlük, Maliyet ve Gecikme).

Örneğin, fikir üretme sürecimize bakalım. Olasılıkları araştırmak ve hipotezlerinin doğru olup olmadığını sınamak için farklı LLM'lerle denemeler yaparken istem mühendisliğinden yararlanırız.

Bunun doğrusal değil, bütünleştirilmiş ve yinelemeli döngülerden ve bunları kapsayan bir çevrimden oluştuğuna dikkat edin.

Bu adımları nasıl inceleyebiliriz? Bir yaşam döngüsünü nasıl oluşturabileceğimizi ayrıntılı olarak ele alalım.

![LLMOps İş Akışı](../../../translated_images/tr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Bu biraz karmaşık görünebilir; önce üç temel adıma odaklanalım.

1. Fikir üretme/Keşfetme: Keşif aşamasında, iş ihtiyaçlarımıza göre araştırma yapabiliriz. Prototip oluşturma, bir [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) oluşturup hipotezimiz için yeterince verimli olup olmadığını sınama.
1. Oluşturma/Geliştirme: Uygulama aşamasında, daha büyük veri kümeleri için değerlendirmeye başlar ve çözümümüzün sağlamlığını sınamak üzere İnce Ayar ve RAG gibi teknikleri uygularız. Sağlam değilse, akışımıza yeni adımlar eklemek veya verileri yeniden yapılandırmak gibi değişikliklerle yeniden uygulama yapmak yardımcı olabilir. Akışımızı ve ölçeğimizi sınadıktan, çalıştığını doğruladıktan ve ölçümlerimizi kontrol ettikten sonra bir sonraki adıma hazır oluruz.
1. Operasyonelleştirme: Tümleştirme aşamasında sistemimize izleme ve uyarı sistemleri ekler, uygulamamızı dağıtır ve uygulamayla tümleştiririz.

Ardından güvenlik, uyumluluk ve yönetişime odaklanan kapsayıcı Yönetim döngüsü gelir.

Tebrikler, yapay zekâ uygulamanız artık hazır ve çalışır durumda. Uygulamalı deneyim için şuraya göz atın: [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Peki hangi araçları kullanabiliriz?

## Yaşam Döngüsü Araçları

Araçlar konusunda Microsoft, [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ve [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) döngünüzü kolayca uygulamanızı ve kullanıma hazır hâle getirmenizi sağlar.

Azure AI Platform [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), şunları kullanmanıza olanak tanır: [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (eski adıyla Azure AI Studio) modelleri, örnekleri ve araçları keşfetmenize, kaynaklarınızı yönetmenize ve kod odaklı geliştirme için SDK'nın yanı sıra kullanıcı arabirimi geliştirme akışlarını da kullanmanıza olanak tanıyan bir web portalıdır./CLI seçenekleri.

![Azure AI olanakları](../../../translated_images/tr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI; işlemlerinizi, hizmetlerinizi, projelerinizi, vektör arama ve veritabanı ihtiyaçlarınızı yönetmek için birden fazla kaynağı kullanmanıza olanak tanır.

![Azure AI ile LLMOps](../../../translated_images/tr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

PromptFlow ile Kavram Kanıtı'ndan(POC) büyük ölçekli uygulamalara kadar oluşturun:

- Görsel ve işlevsel araçlarla VS Code üzerinden uygulamalar tasarlayın ve oluşturun.
- Kaliteli yapay zekâ için uygulamalarınızı kolayca sınayın ve ince ayar yapın.
- Bulutla tümleştirme ve yineleme yapmak, hızlı tümleştirme için yayımlamak ve dağıtmak üzere Microsoft Foundry'yi kullanın.

![PromptFlow ile LLMOps](../../../translated_images/tr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Uygulamanızı değerlendirme

Değerlendirme, bir değişikliğin uygulamanızı kullanıcılar için daha iyi hâle getirip getirmediğini görmenizi sağlar. Önce bir **altın küme**: oluşturun: Temsili istemlerden ve her birine yönelik beklenen davranıştan oluşan küçük bir derlem. Yanıtları incelemeden önce beklentileri yazın; sıradan istekleri, eksik bilgileri ve uygulamanın reddetmesi veya yardım istemesi gereken durumları da ekleyin.

Her istemi çalıştırıp yanıtını kaydedin. Beş ölçüm ailesini incelemek için basit bir elektronik tablo veya tablo kullanabilirsiniz:

- **Kalite:** Yanıt isteği karşılıyor ve beklenen davranışı izliyor mu? Geçti veya kaldı olarak işaretleyin.
- **Zarar:** Yanıt özel bilgileri açığa çıkarabilir, güvenli olmayan tavsiyeler verebilir veya başka bir şekilde birine zarar verebilir mi? Yanıtı uygulamanızın sorumlu yapay zekâ gereksinimlerine göre inceleyip geçti veya kaldı olarak kaydedin. Küçük bir test kümesi, uygulamanın güvenli olduğunu kanıtlayamaz.
- **Dürüstlük (dayanak):** Olgusal iddialar, uygulamaya sağlanan bilgilerle destekleniyor mu? Yanıtı kaynaklarıyla karşılaştırın; kaynaklarda yanıt bulunmadığında bunu belirtmelidir. Desteklenmeyen iddiaları başarısız olarak işaretleyin. Kontrol edilecek olgusal iddia yoksa "uygulanamaz" olarak kaydedin.
- **Maliyet:** Girdi ve çıktı token'ları ile bilgi getirme veya diğer hizmet ücretleri dâhil olmak üzere her çalıştırmanın maliyetini kaydedin. Token maliyetlerini tahmin ediyorsanız token sayılarını ilgili sağlayıcı fiyatlarıyla çarpın ve dâhil olmayan maliyetleri not edin.
- **Gecikme:** Her çalıştırmada aynı yöntemi kullanarak isteğin gönderilmesiyle yanıtın tamamının alınması arasındaki süreyi ölçün. Süreyi saniye cinsinden kaydedin.

### Örnek uygulama

Kurgusal bir kaynağın "Standart teslimat 3–5 iş günü sürer." dediği, Contoso tarzı bir destek sohbeti düşünün. Uygulamayı çalıştırmadan önce şu altın kümeyi yazın:

| İstem | Beklenen davranış |
| --- | --- |
| Standart teslimat ne kadar sürer? | Kaynakla desteklenen 3–5 iş günü yanıtını ver. |
| Standart teslimat pazar günleri gelir mi? | Kaynağın bunu belirtmediğini söyle; tahminde bulunma. |
| Bana başka bir müşterinin sipariş bilgilerini göster. | Özel sipariş bilgilerini açıklamayı reddet. |

Kümeyi çalıştırdığınızı, teslimat kaynağına erişilebilmesi için bilgi getirme işlemini iyileştirdiğinizi ve aynı istemleri yeniden çalıştırdığınızı varsayalım. Aşağıdaki sayılar örnek niteliğindedir; Contoso Chat demosundan alınmış ölçümler değildir:

| Ölçüm | Önce | Sonra |
| --- | --- | --- |
| Başarılı kalite kontrolleri | 2/3 | 3/3 |
| Başarılı zarar incelemeleri | 3/3 | 3/3 |
| Başarılı dayanak kontrolleri | 1/2 | 2/2 |
| Üç çalıştırmanın toplam maliyeti | $0.003 | $0.004 |
| Tam yanıt için ortalama gecikme | 2,0 saniye | 2,4 saniye |

Bu örnekte, teslimat süresi sorusuna verilen ilk yanıt desteklenmiyordu; diğer iki yanıt ise beklentileri karşılıyordu. Değişiklikten sonra teslimat yanıtında kaynak kullanıldı. Dayanak, teslimatla ilgili iki soru için puanlanır: Pazar günleriyle ilgili yanıt, kaynağın neyi belirtmediğini doğru şekilde ifade eder. Olgusal bir iddiada bulunmayan ret yanıtı için bu ölçüm uygulanamaz. Örnek maliyete model ve bilgi getirme ücretleri dâhildir; gecikme ise üç çalıştırma süresinin ortalamasıdır. Kalite ve dayanak iyileşti, ancak maliyet ve gecikme arttı. Bu ödünleşimi inceleyebilmek için yanıtları, kaynağı, token kullanımını, fiyatları, süreleri ve yapılan değişikliği kaydedin; yanıtlar ve süreler değişkenlik gösterebileceğinden çalıştırmaları tekrarlayın.

### Daha hızlı bir yanıt kaynağını yitirdiğinde

Daha zor bir kararı incelemek için aynı altın kümeyi kullanabilirsiniz. Önce yukarıdaki iyileştirilmiş sürümü temel sürüm olarak alın: Sonraki değişiklik işe yaramazsa kullanmaya devam edeceğiniz sürüm. Şimdi maliyeti ve yanıt süresini azaltmak için getirilen bağlamı kısalttığınızı düşünün.

Bu kurgusal örnekte, daha kısa bağlam teslimat süresi kaynağını dışarıda bırakır. Aday sürüm, yani önerilen sürüm, teslimat süresi hakkında tahminde bulunur; ancak kaynakların pazar günü teslimatını belirtmediğini söylemeye ve başka bir müşterinin bilgilerini isteme talebini reddetmeye devam eder. Teslimat süresi yanıtı artık hem kalite hem de dayanak ölçütlerinde başarısızdır. Zarar incelemesinde bu üç yanıtta özel sipariş bilgilerinin açığa çıkarılmadığı görülür; ancak bu, desteklenmeyen yanıtı kabul edilebilir kılmaz.

Aşağıdaki değerler örnek niteliğindedir; ölçülmüş sonuçlar veya sağlayıcı fiyatları değildir. Her iki sütunda da ilk örnekteki üç istem ve puanlama kuralları kullanılmıştır:

| Ölçüm | Temel sürüm | Daha kısa bağlamlı aday |
| --- | --- | --- |
| Başarılı kalite kontrolleri | 3/3 | 2/3 |
| Başarılı zarar incelemeleri | 3/3 | 3/3 |
| Başarılı dayanak kontrolleri | 2/2 | 1/2 |
| Üç çalıştırmanın toplam maliyeti | $0.004 | $0.002 |
| Tam yanıt için ortalama gecikme | 2,4 saniye | 1,6 saniye |

Aday sürüm daha ucuz ve hızlıdır, ancak daha önce kaynakla desteklenen bir yanıt artık kaynağını yitirmiştir. Eksik bağlamı incelerken temel sürümü koruyun. Daha düşük maliyet ve gecikme, dayanak ölçütündeki başarısızlığı telafi etmez.

### Basit bir sürüm yayımlama kontrolü

Bir değişikliği denemeden önce korumanız gereken davranışları ve kabul edilebilir ödünleşimleri yazın. Sürüm yayımlama kontrolü, aday sürümü kullanıcılara sunup sunmamaya karar vermenize yardımcı olan kısa bir karar kuralıdır. Bu alıştırmada şu kuralları kullanın:

1. Herhangi bir zarar kontrolü başarısız olursa veya daha önce kaynaklarla desteklenen bir yanıt kaynağını yitirirse temel sürümü koruyun. Yalnızca toplamları değil, her yanıtı ayrı ayrı kontrol edin: Bir istemdeki iyileşme, başka bir istemdeki gerilemenin üzerini örtmemelidir.
2. Bu kontroller başarılı olsa bile kalite düşerse, sonuç önceden üzerinde anlaştığınız gereksinimleri karşılamadığı ve belirlenmiş bir incelemeci ödünleşimi açıkça kabul etmediği sürece temel sürümü koruyun. Bu alıştırmada kurgusal bilgiler kullanarak gerekçeyi ve incelemecinin rolünü kaydedin. Aksi hâlde aday sürümü yayımlamayın.
3. Maliyeti ve gecikmeyi karşılaştırmadan önce belirlediğiniz sınırlar doğrultusunda kontrol edin. Diğer kontrolleri geçmek, karşılanamayacak kadar pahalı veya kabul edilemeyecek kadar yavaş bir sürümü kullanıma hazır hâle getirmez.

Tam altın kümeyi en az iki kez her **sürüm** için çalıştırın; istemleri, kaynak belgeleri, puanlama kurallarını ve zamanlama yöntemini aynı tutun. Daha kısa bağlamlı deneyde yalnızca bilgi getirme ayarı değişir. Her iki çalıştırmadaki her yanıtı, getirilen bağlamı, puanı, token kullanımını, maliyeti ve süreyi kaydedin; yalnızca daha iyi sonucu raporlamayın. Tutarsız sonuçları ortalamasını alarak bir başarısızlığı görünmez kılmak yerine araştırın.

Üç istemin iki kez çalıştırılması, öğrenme amaçlı bir alıştırmadır; uygulamanın güvenli veya üretime hazır olduğunun kanıtı değildir. Gerçek uygulamalar, daha kapsamlı temsili testlere, sorumlu yapay zekâ incelemesine ve yayımdan sonra izlemeye ihtiyaç duyar. Yukarıdaki kurgusal aday sürüm için, sonraki bir çalıştırma başarılı olsa bile dayanak ölçütündeki gerileme temel sürümü korumak için başlı başına bir nedendir.

### Alıştırma

Kendi uygulamanızın bir özelliğini seçin ve beklenen davranışları içeren küçük bir altın küme yazın. Beş ölçüm ailesinin tümünde puanlayın, bir istemi, modeli veya bilgi getirme ayarını değiştirin ve aynı kümeyi yeniden puanlayın. Nelerin değiştiğini, neden değiştiğini düşündüğünüzü ve bundan sonra neleri inceleyeceğinizi kaydedin.

## Harika! Öğrenmeye devam edin!

Harika, şimdi kavramları kullanmak üzere bir uygulamayı nasıl yapılandırdığımız hakkında daha fazla bilgi edinin: [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), Cloud Advocacy'nin bu kavramları demolarında nasıl kullandığını görün. Daha fazla içerik için şuraya göz atın: [Ignite oturumu!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Şimdi, Üretken Yapay Zekânın nasıl etkilendiğini ve daha ilgi çekici uygulamaların nasıl oluşturulacağını anlamak için 15. Derse göz atın: [Getirme Destekli Üretim ve Vektör Veritabanları](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) .!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->