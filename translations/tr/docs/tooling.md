# Depo araçları

## Müfredatı PDF'ye aktarın

Node.js 22 veya üzerini kullanın. Depo kök dizininden şu komutu çalıştırın:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux'ta Playwright, tarayıcı için sistem bağımlılıkları da gerektirebilir. Bunları
şu komutla yükleyin `npx playwright install --with-deps chromium`.

Dönüştürücü, şu dosyadaki Markdown bölüm bağlantılarını `docs/_sidebar.md`sırayla
okur ve `pdf/readme.pdf`dosyasını yazar. İçerik dosyalarını, `docsifytopdf.js` çıktı yolunu, yazdırma kenar boşluklarını veya medya modunu değiştirmek için
dosyasını düzenleyin. Bölümlerdeki göreli görseller,
özgün dizinlerine göre çözülür. Geçici HTML, hata durumunda bile her zaman silinir.

Dışa aktarma işlemi, kullanımdan kaldırılan
docsify-to-pdf araç zinciri yerine Markdown-it ve Playwright'ın Chromium'unu kullanır. Oluşturulan belgedeki JavaScript devre dışı bırakılır.

## TypeScript ders bağımlılıkları

TypeScript ders uygulamaları Node.js 20 veya 22 ve üzeri sürümleri gerektirir. Geçici olarak
yalnızca nodemon'un minimatch bağımlılığını 11. sürüme sabitlerler; çünkü nodemon 3.1.14
hâlâ 10. sürümü istiyor. Kilitlenmiş her minimatch kopyasını 11.0.10 veya
daha sonraki bir sürümde tutun; buna, nodemon geçersiz kılmasının kapsamadığı glob'un geçişli bağımlılığı da dahildir.
sürümünü de kapsayın. 11.0.6 ile 11.0.9 arasındaki sürümler şu güvenlik açığından etkilenir:
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
nodemon, upstream'de yamalı bir minimatch sürümünü desteklediğinde geçersiz kılmayı kaldırın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->