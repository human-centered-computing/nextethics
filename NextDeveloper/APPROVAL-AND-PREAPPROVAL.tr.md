# İnsan onayı: ön onay ve sonradan onay

İnsan onayı iki zamanda verilebilir. Her ikisi de yetkili kişinin açık kararıdır.

- **Ön onay:** İnsan, belirli işi ve sınırlarını önceden yetkilendirir. İşlem anında karar kaydı, kapsam ve uygulanabilir sürüm doğrulanabiliyorsa aynı işlem için tekrar onay istenmez. Örneğin birlikte tanımlanan bir GitHub değişikliğinin normal PR sürecinden ana dala alınması açıkça onaylanmışsa, aynı kapsam için ikinci bir onay gerekmez.
- **Sonradan onay:** İnsan daha önce yetki vermediyse veya çalışma onun bilgisi dışında hazırlanmışsa, yapay zekâ önce ne yaptığını, neleri doğruladığını ve neyi uygulamak istediğini kısaca sunar. Onay, taslak hazırlandıktan sonra ama ana dala birleştirme, dağıtım veya diğer sonuç doğuran uygulamadan önce verilir.

Kayıt; karar sahibini, işin ve işlemin kapsamını, kısıtları, varsa kesin sürümü ve geçerliliği içerir. Karar belirsizse, kaybolmuşsa, geri çekilmişse veya kapsam/sürüm yetkinin dışına çıkmışsa yeni açık karar gerekir. Sessizlik onay değildir. Ön onay, adı konmayan başka depoları, canlı dağıtımı veya korumaları atlamayı kapsamaz.

NextAI ve diğer yapay zekâlar insan adına onay oluşturamaz ve kendi işlerini onaylayamaz. Hazırlık, test, ana dala birleştirme ve canlıya dağıtım ayrı durumlar olarak raporlanır. Tamamlanan iş “Bitti”; tamamlanmayan iş doğrulanmış adım, kalan iş ve varsa başarısızlıkla belirtilir.

## Kanıta dayalı teslim ve onay

1. Uygulayan kişi veya yapay zekâ amaç, kesin sürüm, değişen dosyalar, tekrar edilebilir testler, başarısız denemeler ve doğrulanmamış işleri teslim eder.
2. Kontrolü yapan kişi veya yapay zekâ önemli bir sonucu bağımsız olarak, mümkünse kişinin kullanacağı gerçek giriş noktasından yeniden doğrular. Bir test farklı sürümde veya yalnız benzetimde çalıştıysa bunu açıkça yazar. Yetersiz kanıt “Bitti” olarak sunulmaz.
3. Doğrulanan ve doğrulanamayan sonuçları, erişim düzeyini koruyarak NextEvidence’da modül kategorisine kaydet. Yeni insan onayı gerekiyorsa karar özetine doğrulanmış kanıtı ve açık sınırlarını ekle. Aynı kapsam için geçerli ön onay varsa yeniden sorma; ön onay kanıt üretme veya kontrol etme yükümlülüğünü kaldırmaz. Yapay zekâ kontrolü insan onayı yerine geçmez.

Yerel uygulama ve birleşim ayrıntıları: [Localhost standardı](localhost/README.tr.md).
