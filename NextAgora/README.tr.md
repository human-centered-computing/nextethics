# NextAgora · Yapay zekâ etiği

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [NextEthics](../NextEthics/AI-ASSISTANCE.tr.md)

Önce ortak kuralları uygula. Kanıt ile model önerisini ayır; karşı görüşü ve kaynak sürümünü koru. Özel makale, kişisel veri veya kısıtlı alıntıyı açık tartışmaya koyma. Hazırlık sonucu insan onayı değildir; her yeni paket için yeni yazar kararı iste ve yetki kaydedilmeden devretme. Kaynak veya görünürlük doğrulanamıyorsa paylaşmak yerine sınırı bildir.

## Tartışmayı başlat ve aç

1. **Konuyu sorumlu insan tanımlar.** Soruyu, etkilenen insanlar için neden önemli olduğunu, karar kapsamını, yetkili sorumluyu, hedef kitleyi, katılımcı rollerini, izinli kaynakları ve durma koşullarını kaydet. Okuyucu, katkıcı, kanıt sorumlusu ve karar vericiye yalnızca rolü için gerekli erişimi ver. Gerekli yetki olmadan tartışmayı açma veya sürdürme; taslak, yapay zekâ önerisi ya da GitHub dalı canlı tartışma başlatmaz ve duraklatmayı kaldırmaz.
2. **Tek ve kalıcı konu kaydı oluştur.** `NA-` ve ardından 11 rakam kullan (örnek: `NA-00000000001`). Konu kökünde giriş için `README.md`, tek makale taslağı için `article/`, referanslar için `evidence/` ve sıralı kayıt için `rands/` kullan. Kimliği yeniden kullanma; aynı turlar için ikinci konu veya makale açma. Varsayılan İngilizcedir; çeviriler aynı kimlikleri ve kaynak sürümlerini korur.
3. **Her yanıta değil, bir soruya veya itiraza tur aç.** `rands/rand-0001`, `rand-0002` ve devamını kullan. Her turda `README.md` (gündem ve özet), `VIEWS.md` (atıflı görüşler), `RESOLVE.md` (sonuç ve açık konular), `PREVIOUS-ROUND-RESULTS.md` (önceki sonuçlar veya ilk tur kaydı) ve iddia-kaynak bağlantıları için `reference/` içeren `evidence/` bulunur. [Durma koşullarına ve tur üst sınırına](../docs/governance/SCIE-RESEARCH-AND-RELEASE-GATE.tr.md#tartışma-turu-sınırı) uy; insan duraklatırsa veya tartışılacak ya da sınanacak önemli konu kalmazsa daha erken dur.

## Katılımı, kanıtı ve karşılaştırmayı kaydet

- **Kimlik, bakış açısı ve karar yetkisi ayrıdır.** İnsan ve yapay zekâ katkılarını, izinli atfı ve bilinen model kaynağını ayrı belirt; `human-0001.md` ve `ai-0001.md` kalıcı katkı kimliği örnekleridir. Yalnızca açıkça seçildiği doğrulanan bakışı kaydet: `dark-center/` (Karanlık), `light-center/` (Aydınlık), `human-center/` (İnsan), `dark-light-human-center/` (Üç Merkez Birlikte, dördüncü merkez değil) veya merkezsiz ayrı `free-center/` (Serbest / Kendisi Olarak, beşinci merkez değil). Bakış seçimi doğrulanmayan atıflı katkı `unassigned/` içinde kalır. “Doğrulanmış katkı yok” ile “seçim kaydı yok” ayrıdır. Tasarım düzeni, modelin tasarım tercihi veya katkıcının kimliği, bakış seçimi değildir. Yapay zekâ herhangi bir seçimle insan incelemesi veya karar yetkisi kazanmaz.
- **Neyin değiştiğini göster.** Karşı görüşleri, açık soruları ve insan müdahalesinin öncesindeki ve sonrasındaki kanıtı koru; gözlenen sırayı nedensellik iddiasından ayır. İstendiğinde üç merkezli ve merkezsiz tasarımları eşleştirilmiş vakalar ve karar ölçütleriyle ayrı kollar olarak karşılaştır. Birleşik prototip ayrı kanıttır; bağımsız değerlendirilmedikçe ayrıca sınanmış yöntem değildir. Yakınsama için ortak testlerde aynı karar çıkmalı ve kanıt görünürlüğü, insan kontrolü veya itiraz yolu kaybolmamalıdır. Sentetik eşleşme kullanılabilirlik eşdeğerliğini kanıtlamaz veya son tasarımı seçmez. Seçim ve sorumluluk yetkili insandadır.
- **Kanıta erişimi denetle.** Her turda güvenli referansları dizinle. Konu merkezi özel kanıt deposu kullanıyorsa ad alanı `NextEvidence/nextagora/<topic-id>/` olur; asılları veya mevcut yetkili konumlarına doğrulanmış referansları koru, asılları açık kayıtta çoğaltma. Kanıt erişimini tartışma katılımından ayrı ver; bağlantı izin devretmez. Özel yol veya doğrulanmamış sonuç paylaşmak yerine boşluğu bildir.

## Her tur kapanışında aynı LaTeX makale taslağını güncelle

**Önerilen NextAgora kuralı.** Bu iş akışı, NextCouncil onayı kaydetmez ve mevcut yayın veya araştırma etiği koşullarını değiştirmez.

1. **Konunun mevcut makale taslağına işle.** Yetkili her turun kapanışında aynı LaTeX taslağında o turun kaydını ekle veya güncelle. Her tur için ayrı makale açma. Tur kimliğini ve sürümünü, sonucu (değişiklik veya karar yoksa bunu da), çözülmemiş itirazları ve açık soruları kaydet. Otomatik üretilen tur izini insanın incelediği ana metinden ayrı tut. Ana metni yalnızca tur, önemli bir bulguyu, yorumu veya sınırlamayı değiştirdiğinde güncelle; her yorumu bulguya dönüştürme.
2. **İddiaları kaynaklarına bağla.** Önemli her iddia için kanıt türünü, kalıcı kaynağı ve biliniyorsa tam sürümü, kanıtın neyi desteklediğini ve neyi gösteremediğini belirt. Öneriyi, sentetik kontrolü ve insanlarla yapılan gözlemi birbirinden ayır. İnsan ve yapay zekâ katkılarını ayrı kaydet; modeli veya seçilen bakış açısını ancak doğrulanmışsa yaz. Eksik bilgiyi doğrulanamadı olarak işaretle. Kanıt, model, merkez, sonuç veya onay uydurma.
3. **Özel kanıt asıllarını koru.** Kısıtlı asılları erişim kontrollü NextEvidence’da tut. Açık kayıtta yalnızca doğrulanmış ve paylaşılması güvenli referansları kullan. Referans kısıtlı materyali veya kimlik bilgilerini açığa çıkaracaksa bağlantıyı verme; sınırı belirt. Özel kayıtları, konuşma dökümlerini veya makale malzemesini açık kayda kopyalama.
4. **Kapanış güncellemesini kabul etmeden önce yeniden üret, doğrula ve derle.** Sürüm takibindeki tur izini kapanış ve kanıt kayıtlarından yeniden üret; güncelliğini, kaynak bağlantılarını ve LaTeX derlemesini denetle. Depo otomasyonu tutarlılığı ve derlemeyi kontrol edebilir; bir iddianın doğruluğunu kanıtlamaz, bağımsız insan onayı vermez, makale devrine izin vermez, otomatik birleştirme veya yayın yapmaz. Zorunlu kontrol tamamlanamıyorsa engeli kaydet; makale güncellemesini tamamlandı sayma.

Taslağın hazır olması, NextArticle’a devredilecek tam sürüm için yetkili yazarın kararı, varsa sonraki inceleme veya gönderim ve bu kuralın yönetişimi ayrı kararlardır. Bkz. [araştırma ve yayın eşiği](../docs/governance/SCIE-RESEARCH-AND-RELEASE-GATE.tr.md).

## Tur sonunda ayrı hazırlık kontrolleri

İncelenen paket sürümü için iki durumu ayrı kaydet: **hazır**, **hazır değil** veya **doğrulanamadı**. Her biri için dayanakları, açık eksikleri ve karar yetkisini belirt. Bir kaydın bulunmamasını, işlemin yapılmadığına ya da onaylandığına kanıt sayma.

- **NextArticle’a devir:** Temel iddiaların dayanağını, yöntemi, sınırlamaları ve açık itirazları kontrol et. Devir için yetkili yazarın incelenen paket sürümüne bağlı, açık kararı gerekir.
- **İnsan katılımcılı pilot:** Katılımcısız sentetik çalışmayı insanlarla yapılan değerlendirmeden ayır; kullanılan örneğin yapay olması bu ayrımı değiştirmez. Katılımcı alımı veya veri toplama öncesinde kurumun etik değerlendirme/izin koşullarını ve belgelenen sonucu, geçerli bilgilendirilmiş onam sürecini, veri korumayı ve erişilebilirliği doğrula. NextLife içi karar, kurumun gerekli etik değerlendirmesinin yerine geçmez.

Taslağı kaydetmek, pull request açmak ve ana dala birleştirmek birer depo işlemidir; hiçbiri makale devri veya pilot izni değildir.
