[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper çalışma kuralları

Geliştirme önizlemelerinde [örnek veri etiketi için NextDesign kuralını](../NextDesign/README.tr.md) uygulayın. Sentetik veriyi gerçek kayıt veya yayın kanıtı olarak sunmayın.

## Varsayılan: geliştirme ve test ortamı

Murat Delen açıkça uygulamaya geçildiğini söyleyip hangi kapsamın hangi canlı ortama alınacağını bildirmedikçe NextLife çalışmaları geliştirme ve test ortamında kalır. Bu karar gelene kadar olağan geliştirme ve doğrulama test ortamında sürer. Testlerin geçmesi, bir değişikliğin ana dala alınması veya üniversite adresinin kullanılması canlıya geçiş onayı değildir.

- Olağan testlerde sentetik veri ve ayrılmış test hesapları kullanın. Test şifrelerini yalnız gerektiğinde, ait oldukları test ortamında ve gereken en düşük yetkiyle kullanın. Şifreleri kaynak koda, GitHub değişikliklerine, raporlara, yapay zekâ istemlerine, ekran görüntülerine veya harici yapay zekâ servislerine koymayın. Üretim şifrelerini ve gerçek kurum kayıtlarını test verisi yapmayın.
- Yapay zekâ yönlendirmesini sentetik girdilerle sınayın. Kurum içi verinin dışarı çıkmadığını denetlemek için sentetik girdiyi kurum içi olarak işaretleyin ve harici sağlayıcıyı taklit eden bir bağlantıyla isteğin reddedildiğini doğrulayın. Sağlayıcı etiketi veya başarılı test tek başına verinin kurumda kaldığını kanıtlamaz.
- Canlı kurulumları, veri taşımayı, gerçek bildirimleri ve üretim ayarı değişikliklerini geliştirme testlerinden ayrı tutun. Kanıtın sentetik örnekten, yalıtılmış entegrasyon testinden veya yetkili bir canlı kontrolden geldiğini belirtin.

## HumanAI

[HumanAI · NextDeveloper / Geliştirme](../NextEthics/HumanAI/NextDeveloper/README.tr.md)

## Yapay zekâyla insan merkezli yazılım geliştirme kuralları

1. [Yerel kaynak, Docker ve tarayıcı doğrulaması](localhost/README.tr.md).
2. [İnsan ön onayı ve kapsam sınırı](APPROVAL-AND-PREAPPROVAL.tr.md).
3. [GitHub incelemesi ve ana dal korumaları](github/pull-requests.tr.md).
4. **Onaylı sürümü NextSetup ile yeniden kur ve doğrula.** Kurumun hedef adresinde doğru revizyonu, giriş ve değişen modülleri doğrula. Yerel test ya da birleştirme canlıya geçiş izni değildir. Mevcut veri birimlerini ve doğrulanmış yedekleri koru.

[**Kullanımdan kalkmış bileşenleri etkin sistemlerden çıkar**](RETIRE-OBSOLETE-COMPONENTS.tr.md).

Geliştirme kanıtı: [ETH-E002 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/9f500408fb86ba9234809af53b12ccee65e9c028/evidence/nextdeveloper/human-ai/ETH-E002.md) (erişim kısıtlı). Deneyim ve kanıtları NextEvidence’da sakla; NextEthics’e yalnız kuralı ve referansı yaz.

[NextDesign: Tasarım kuralı](../NextDesign/README.tr.md)

[İnsan ön onayı ve sonradan onay](APPROVAL-AND-PREAPPROVAL.tr.md).

## Localhost geliştirici kuralları

[Yerel çalışma kurallarının tek kaynağı](localhost/README.tr.md).

[Yapay zekâ komutları](ai-commands/README.tr.md)

## Kod geliştirirken standartları belirleme ve doğrulama

1. **Uygulamadan önce mevcut standarda bak.** Modül, menü, adres, destek ve eğitim değişikliklerinde [NextDesign](../NextDesign/README.tr.md) ve [NextTeach](../NextTeach/README.tr.md) kurallarını esas al.
2. **Belirsizliği açık tut.** Yeni veya standart dışı bir örnekle karşılaşırsan, mevcut kurala uymuyor mu yoksa kural bu örneği kapsamıyor mu ayır. Kural yeterliyse ürünü düzelt; yetersizse örnek ve kanıtla yeni ya da güncellenmiş ortak kuralı öner. Tek seferlik bir çözümü sessizce standart sayma.
3. **Bağlantıyı uçtan uca doğrula.** Kullanıcının girişinden gerçek hedefe kadar tıkla ve hedef işlevin çalıştığını gör. Örneğin eğitim sayfasının başlığının açılması, içindeki alıştırmanın çalıştığını kanıtlamaz.
4. **Doğrulanan standardı ortaklaştır.** Karara bağlanan kuralı NextEthics'te yaz; örnek, kabul ölçütü ve gerekiyorsa geçiş kuralını ekle. Etkilenen modüllerde ortak bileşenleri ve testleri güncelle. Bu, açık olasılıklardan doğrulanmış ortak uygulamaya geçiştir.
