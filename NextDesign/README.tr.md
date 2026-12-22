[English](README.md) · [Türkçe](README.tr.md)

# NextDesign: Önizlemede eksik bağlantıyı işaretleme

Bağlantısı eksik veya doğrulanmamış bir modül için örnek veriyle tasarım yapıyorsan, ilgili örneğin yanına küçük kırmızı bir etiket koy. Yalnız modülün standart adı görünsün: örneğin **NextMessage**. Ana cümle doğal kalsın. Parantez ya da tekrar eden açıklama ekleme. Etiketin anlamını erişilebilir ad ve kısa bir araç ipucuyla açıkla; gerçek servis kesintisi gibi algılanmamalı. Yüksek kontrastı, dar ekranı ve sağdan sola okuma yönünü gözet.

Örnek: “Üç yeni mesajın var.” **NextMessage** (arayüzde modül adı kırmızı).

Örneği yalnız geliştirme önizlemesinde göster. Normal ekranda örnek sayacı, mesajı, onayı veya işlemi gerçek veri gibi sunma. Beklenen kullanım durumlarını gösterirken ilgisiz denetimleri bozma. Geliştiriciye aktarırken hangi bağlantının eksik olduğunu ve gerçek akışta neyin doğrulanacağını belirt.

[NextDeveloper: Uygulama ve kabul kuralı](../NextDeveloper/README.tr.md)

## Ortak modül gezinme standardı

- Menüde modül adına tıklanınca `/<modül-kimliği>` adresindeki **Genel bakış** açılır. Araya zorunlu bileşen ekranı girmez.
- Bileşenler alt menüde gerçek adlarıyla görünür. Liste `/<modül-kimliği>/bilesen`, numaralı sayfalar `/<modül-kimliği>/bilesen1`, `bilesen2` gibi tire kullanmayan adreslerle açılır. Önceden paylaşılmış adresler mümkün olduğunda çalışmaya devam eder.
- Türkçe arayüzde modül üst başlığındaki sloganlara cümle düzeni uygula: ilk harf büyük, sonraki sözcükler küçük; özel adları ve kısaltmaları koru.
- Teknik destek ve eğitim geçişi için [NextTeach standardını](../NextTeach/README.tr.md#modül-eğitimleri-ve-erişim-standardı) kullan.

## Arama standardı

İki davranış aynı görsel yapıyı kullanır: alan etiketi üstte, metin alanı ve varsa işlem düğmesi aynı satırda. Türkçede düğme kutunun sağındadır; sağdan sola dillerde okuma yönüne uyar. Ara ile Enter aynı işlemi yapar, çevredeki formu göndermez.

1. **Tümünü göster:** Kullanıcının görmeye yetkili olduğu birim, program veya benzeri hazır listeleri başta göster. Yazılanla listeyi daralt; **Tümünü göster** aramayı temizleyip tam yetkili listeye döndürür. Mevcut seçimi sessizce değiştirme.
2. **Arama ile getir:** Kişi dizini veya sorgu gerektiren kaynak başlangıçta boş kalır. Yeterli sorgu girilince kutunun sağındaki **Ara** düğmesi veya Enter sonuçları getirir. Kişileri topluca listeleme; yalnız yetkili servisten, seçim için gerekli en az bilgiyi göster. Sorgu değişince önceki sonuç ve seçim temizlenir.

Yükleniyor, boş sonuç ve kaynak hatasını ayrı göster. Örnek: NextVoice birim/program seçimi **Tümünü göster**, NextVoiceCenter’ın NextID kişi seçimi **Arama ile getir**. Bu, proje tasarım talimatıdır; ayrıca bir Kurul kararı anlamına gelmez.

## Sade ve Ayrıntılı görünüm standardı

- **Sade** ilk açılışta ana işi öne çıkarır: zorunlu alanlar, birincil işlem, geçerli durum ve ilerlemek için gerekli uyarılar görünür. İsteğe bağlı veya nadir kullanılan denetimleri kısa bir başlıkla açılabilir yap; uzun rehberleri, örnekleri ve ikincil ayrıntıları gösterme.
- **Ayrıntılı** aynı işi açıklamalı sunar. İlk kez kullanan kişinin karar vermesine yardım eden kısa örnekler, alanın neden istendiği, seçim yapılmazsa ne olduğu ve işlemden sonra ne yapılacağı ilgili yerde görünür. Aynı metni tekrar etmek veya yalnız düğmenin seçili rengini değiştirmek yeterli değildir.
- Görünüm değişince yazılan metin, seçili kayıt, hedef, işlem durumu ve yetkiler korunur. Kritik uyarılar veya işlem koşulları iki görünümde de erişilebilir kalır. Seçili görünüm klavyeyle kullanılabilir ve ekran okuyucuya bildirilir.
- **Kabul kontrolü:** Aynı ekranı iki görünümde yan yana ve dar ekranda kontrol et. Bir taslak yaz, iki mod arasında geç ve taslağın korunduğunu doğrula. Örnek: NextVoice Sade’de temel gönderim formu ve açılabilir hedef seçimi; Ayrıntılı’da açık hedef seçimi, ilk kullanım rehberi ve takip notları.

Bu, proje tasarım standardıdır; bir Kurul kararı veya kişisel veri işleme yetkisi oluşturmaz.

## Bilgilendirme simgesi standardı

Kullanım rehberi, kısa ipucu ve açıklama kartında ortak **ampul** simgesini **Bilgilendirme** etiketi veya eşdeğer açıklayıcı bir başlıkla birlikte kullan. Simge anlamı tek başına taşımaz: yanındaki metin ekran okuyucuda okunur, dekoratif SVG erişilebilirlik ağacında tekrarlanmaz. Hata, uyarı, başarı ve zorunlu işlem bildirimlerinde ampul kullanma; bunların kendi simge ve etiketleri kalır. Örnek: NextVoice Ayrıntılı görünümündeki “Nasıl kullanılır?” rehberi.

## Bilgilendirme ve durum paneli standardı

- Aynı panel çerçevesini kullan: ortalı simge ve görünür etiket, farklı arka planlı başlık şeridi ve altında açıklama alanı. Kullanım rehberi veya ipucu **Bilgilendirme** olarak ampulle gösterilir; başlıktan açılır ve açıklama aynı panelin içinde kalır.
- **Hata**, **Uyarı**, **Başarılı**, **Yükleniyor** ve **Sonuç yok** için ayrı simge, etiket ve renk kullan; yalnız renk veya simgeye güvenme. Kısa durum özeti açma gerektirmeden görünür. Uyarının ek açıklaması başlıktan aynı panelde açılabilir; acil hata veya zorunlu güvenlik bilgisi gizlenmez. Engelleyici hata ve önemli uyarıyı Sade ve Ayrıntılı görünümde aynı şekilde göster.
- Ne olduğunu ve varsa bir sonraki adımı kısa yaz. Ekran okuyucuda yalnız acil hata için `alert`, dinamik ve acil olmayan durumlar için `status` kullan; sabit notu canlı bildirim yapma. Veri alınamaması, hiç kayıt olmaması ve aramanın sonuç vermemesi farklı durumlardır. Durum değişince taslak ve geçerli seçim korunur.
- Yeni ekranlarda NextDesign ortak bileşenlerini kullan: `nd-info-note-panel` ve `nd-status-panel`. Örnek: NextVoice Karekod Tasarımı’nda NextOrg yükleniyor, erişilemiyor ve sonuç yok ayrı gösterilir.

Sade ve Ayrıntılı düğmeleri ortak çalışma alanında aynı tercih üzerinden çalışır. Seçili mod yalnız renkle değil metin, onay işareti ve erişilebilir basılı durumla belirtilir. Ayrıntılı modda modül rehberi aynı panelde açılır; teknik bilgiler kullanıcının taslağını, aramasını veya açık kaydını yerinden etmez. Bir modülün tasarım önizlemesinde çalışması, bağımsız veya canlı sürümünün de bu görünümleri desteklediğini kanıtlamaz.
