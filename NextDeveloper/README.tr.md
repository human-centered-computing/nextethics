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

## Yapay zekâyla insan merkezli yazılım geliştirme kuralları

1. **Tek çalışma kökü.** Modüllerin kopyalarını belirlenen Human Centered Computing çalışma alanında tut. Her modülün kaynağı kendi adlı klasörüdür. Taslaklar için ChatGPT’ye ayrılmış `CHATGPT` veya Gemini’ye ayrılmış `GEMINE` klasörünü kullan; paralel çalışma kökü açma. Taslak, arşiv veya geçici kopyalardan derleme yapma.
2. **GitHub’dan başla.** Yerel işlerin üzerine yazmadan ilgili dalı eşitle ve değişikliği modülün kendi klasöründe yap. NextLife Java arka ucu, NextDesign ortak Angular arayüzü yönetir.
3. **`http://nextlife.localhost/` adresinde yeniden derle ve doğrula.** Docker’ı tam bu klasörlerden derle. Tarayıcıda yeni sürümün sunulduğunu doğrula. Hem yapay zekâ hem insan gerçek kullanım noktasından ayrı ayrı test eder. Menüde görünme, konteynerin çalışması ve işlevin doğrulanması farklıdır; hazır olmayan modülü sağlıklı gösterme. Yalnız sentetik veri ve yerel test hesabı kullan.
4. **İnsan onayından sonra yayımla.** Değişiklik ve yapılacak işlem onaylanmadan GitHub’a gönderme, PR açma veya ana dala birleştirme yapma. Kesin sürümü, testleri ve eksikleri kaydet. Özel arşiv, parola ve kurum verisini GitHub’a gönderme.
5. **Onaylı sürümü NextSetup ile yeniden kur ve doğrula.** Kurum için izlenebilir, onaylı GitHub sürümünü kullan. Kurumun NextLife adresinde (Harran için `nextlife.harran.edu.tr`) o sürümün sunulduğunu, girişin ve değişen modüllerin çalıştığını doğrula. Yerel test veya GitHub birleştirmesi canlıya geçiş onayı değildir. Veri birimlerini ve doğrulanmış yedekleri koru; arşivi kaynak olarak kullanma.

Geliştirme kanıtı: [ETH-E002 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/9f500408fb86ba9234809af53b12ccee65e9c028/evidence/nextdeveloper/human-ai/ETH-E002.md) (erişim kısıtlı). Deneyim ve kanıtları NextEvidence’da sakla; NextEthics’e yalnız kuralı ve referansı yaz.

[NextDesign: Tasarım kuralı](../NextDesign/README.tr.md)

[İnsan ön onayı ve sonradan onay](APPROVAL-AND-PREAPPROVAL.tr.md).

## Kural: Test ve dağıtım koşulları doğrulanabilir olmalı

İnsan testinden önce gösterilen sürümü, yerel değişiklikleri, Docker imajını, etkin özellik anahtarlarını, servis profilini ve sonucu etkileyen ayar farklarını görünür şekilde kaydet. Parola ve özel verileri kayda koyma. İnsana bildirilmeyen bir ayar, ek servis, hazır imaj ya da özel yönlendirme ile test sonucunu değiştirme.

Yerel çalışma ile GitHub/NextSetup kurulumu aynı onaylı kod ve davranışı etkileyen eşdeğer koşullarda aynı kullanıcı akışını vermeli. Deney ayrı koşul gerektiriyorsa önce açıkça belirt ve sonucu dağıtım kanıtı sayma. GitHub'dan onaylı sürümü temiz kurulumla tekrar çalıştırıp aynı akışı doğrulamadan eşdeğerlik iddiasında bulunma. Depo sürümünün güncel olması, servisin çalıştığı anlamına gelmez.

Deneyim ve kanıt: [ETH-E003 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/3760d3f8b252b6abb3d89fa2e89c039cd6d90bd9/evidence/nextdeveloper/human-ai/ETH-E003.md) (erişim kısıtlı).

## Kural: Yerel geliştirme ile NextSetup kurulumu ayrı doğrulanır

- **Yerel geliştirme**: Modülü, o modül için belirlenen kanonik kaynak klasöründen derle ve Docker’da istenen `http://nextlife.localhost/` adresinde çalıştır. Başka bir çalışma kopyası, eski imaj veya ayrı porttaki önizleme, istenen modülün güncel sürümü olarak gösterilmez. Birden fazla depo gerekiyorsa modül servisi ile ortak arayüzün kaynaklarını ayrı belirt.
- **Kaynağı doğrula**: Depo ve dalı, commit’i ve varsa yerel değişiklikleri, bunlardan üretilen paket veya imajı ve tarayıcıda doğrulanan tam adresi kaydet. Mevcut yerel değişiklikleri koru. Testler, derleme çıktıları, geçici yamalar ve raporlar kullanıcının belirlediği çalışma alanında kalır; bu alan ürünün kanonik kaynak deposunun yerine geçmez.
- **Yerel durum ve yetki**: Yerel elle başlatma, NextSetup kurulumu sayılmaz. Docker’da çalışan, durmuş, kurulu olmayan ve durumu doğrulanamayan servisleri ayrı göster. Normal gezinti erişime göre kalır; yönetici envanterinde tüm modüller durumlarıyla listelenebilir, ancak görünürlük işlem veya veri erişimi izni vermez.
- **Kurum kurulumu**: NextSetup, onaylı GitHub sürümleri veya sabitlenmiş imajlarla ayrı bir kurum kurulumu yapar. Her modülün sağlık, giriş ve temel kullanım kontrolleri temiz kurulumda tekrarlanır. Yerel başarı, kurucunun veya kurum ortamının başarı kanıtı değildir; NextSetup’ın hazır olmaması da yerel geliştirmeyi durdurmaz.
- İki ortamın durumu ayrı raporlanır. Sağlık kontrolü ile kullanıcı erişimini, kurulum planı ile tamamlanmış kurulumu karıştırma. Başarıları ve başarısızlıkları kaydet; vaka ve kanıtları NextEvidence’da tut.

Ayrıntılı uygulama ve ön onaylı GitHub teslimi: [Yerel kod geliştirme standardı](localhost/README.tr.md).
