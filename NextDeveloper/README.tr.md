[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper: Örnek veri önizleme kuralı

Planlanan bir modülün gerçek bağlantısı eksikse veya henüz doğrulanmadıysa ve geliştirme önizlemesinde örnek veri kullanılıyorsa, içeriğin yanına küçük kırmızı bir etiket koy. Etikette yalnız modülün standart adı görünür: örneğin `NextMessage`. Etiket bağlantı eksiğini gösterir; canlı servisin çevrimdışı olduğu anlamına gelmez. Açıklamayı sayfaya tekrar tekrar yazma; erişilebilir ada veya araç ipucuna ekle.

- Örnekleri yalnızca bilerek açılan geliştirme önizlemelerinde göster. Normal oturumda gerçek kayıt, okunmamış sayısı, onay veya teslim bilgisi yerine kullanma. Örnekler gerçek mesaj göndermemeli, onay oluşturmamalı ve ölçümleri etkilememeli.
- İncelemede iki yolu da sınayın: Önizlemede etiket görünür, normal ekranda örnek veri görünmez. Klavyeyle kullanımı, tema kontrastını ve rengin tek başına anlam taşımamasını kontrol edin.
- Normal özelliğe geçmeden önce gerçek akışı, erişim sınırlarını ve hata durumlarını yetkili testlerle doğrulayın. İzole örnekler geliştirme için kalabilir. Örnek veri, yayına hazır olunduğunun kanıtı değildir.

Bu bir geliştirme kuralıdır; yayın onayı, erişim yetkisi veya NextCouncil kararı değildir.

## Varsayılan: geliştirme ve test ortamı

Murat Delen açıkça uygulamaya geçildiğini söyleyip hangi kapsamın hangi canlı ortama alınacağını bildirmedikçe NextLife çalışmaları geliştirme ve test ortamında kalır. Bu karar gelene kadar olağan geliştirme ve doğrulama test ortamında sürer. Testlerin geçmesi, bir değişikliğin ana dala alınması veya üniversite adresinin kullanılması canlıya geçiş onayı değildir.

- Olağan testlerde sentetik veri ve ayrılmış test hesapları kullanın. Test şifrelerini yalnız gerektiğinde, ait oldukları test ortamında ve gereken en düşük yetkiyle kullanın. Şifreleri kaynak koda, GitHub değişikliklerine, raporlara, yapay zekâ istemlerine, ekran görüntülerine veya harici yapay zekâ servislerine koymayın. Üretim şifrelerini ve gerçek kurum kayıtlarını test verisi yapmayın.
- Yapay zekâ yönlendirmesini sentetik girdilerle sınayın. Kurum içi verinin dışarı çıkmadığını denetlemek için sentetik girdiyi kurum içi olarak işaretleyin ve harici sağlayıcıyı taklit eden bir bağlantıyla isteğin reddedildiğini doğrulayın. Sağlayıcı etiketi veya başarılı test tek başına verinin kurumda kaldığını kanıtlamaz.
- Canlı kurulumları, veri taşımayı, gerçek bildirimleri ve üretim ayarı değişikliklerini geliştirme testlerinden ayrı tutun. Kanıtın sentetik örnekten, yalıtılmış entegrasyon testinden veya yetkili bir canlı kontrolden geldiğini belirtin.

[NextDesign: Tasarım kuralı](../NextDesign/README.tr.md)

[İnsan ön onayı ve sonradan onay](APPROVAL-AND-PREAPPROVAL.tr.md).
