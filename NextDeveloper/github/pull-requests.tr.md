# Pull request inceleme ve geçici istisnalar

[İngilizce](pull-requests.md)

## Varsayılan kurallar

1. PR’ı hedef dalın güncel haliyle karşılaştır. Değişiklik hâlâ gerekli mi, tekrara mı düşüyor, yerini başka bir iş mi aldı, çakışıyor mu?
2. Birleştirilecek tam revizyonu incele. Zorunlu kontrolleri ve ilgili işlev testlerini yap. Geçenleri, doğrulanmayanları ve varsa dağıtım, erişim, özel veri veya yayın etkisini açıkça belirt.
3. Birleştirme gerekiyorsa sorumlu kişiye öneriyi göster. Birleştirmeden önce o depo, hedef dal ve revizyon için açık onay al. Kapsamı belli ve kontrolleri geçen PR veya PR grubu için açıkça “birleştir” denmesi onaydır; aynı iş için tekrar onay isteme. Açık onay kapsamdaki sonraki birleştirmeleri de içeriyorsa kontrollerden sonra onları da yap. Önemli yeni değişiklik, belirsiz kapsam veya onay dışı bir sonuç varsa yeniden onay al. Dal korumalarına ve yetkili rollere uy.
4. PR gereksiz, eski veya tekrarlıysa gerekçesini yazıp birleştirmeden kapat. Silme onayı yoksa kaynak dalı sakla. Yalnız bir kısmı yararlıysa daha dar bir PR öner.
5. İşlemden sonra GitHub’da sonucu doğrula. Ana dala birleştirmek, bir paketi yayımlamak ve canlıya dağıtmak ayrı işlemlerdir; birine verilen onay diğerlerini kapsamaz.

## Geçici istisnalar

Özel bir çalışma oturumunda yetkili kişi inceleme sürecinin belirli adımları için açıkça ve geçici esneklik verebilir. Depoları, dalları, esnetilen adımları, onayı veren kişiyi ve bitiş saatini veya koşulunu kaydet. Belirsiz ifadeleri istisna sayma. Onay veren kişi izni her an geri çekebilir; süre bitince varsayılan kurallara dön. İstisnalar güvenlik, gizlilik, yetki veya dal korumalarını geçersiz kılmaz; gizli bilgi paylaşımına ya da yetkisiz dağıtıma izin vermez.

## Murat Delen’in yetkileri ve ana dala birleştirme

- Murat Delen’in kişisel GitHub hesabının (`muratdelen`) mevcut yönetici ve PR birleştirme yetkileri, proje kuralları, botlar veya otomasyon tarafından kısıtlanmaz, kaldırılmaz ya da başka bir aktöre devredilmez. Ek insan incelemesi gelecekte ayrı bir kararla tanımlanabilir; bu, Murat Delen’in yönetici veya birleştirme rolünü daraltmaz.
- NextEthics’te ana dala birleştirme yetkisi Murat Delen ve açıkça tanımlanmış GitHub uygulamalarıyla sınırlıdır: ChatGPT Codex Connector ve Gemini için Google Antigravity’nin GitHub bağlantısı. Başka kullanıcılar değişiklik önerebilir, ancak sırf PR açtıkları için birleştirme yetkisi kazanmazlar.
- Yetki, her PR’ın otomatik birleşmesi demek değildir. Doğrudan ana dala yazmak yerine PR, doğrulanabilir işlem kaydı ve geçerli kontroller kullanılır. Uygulamalar kendi işlerini bağımsız insan incelemesi gibi göstermez. GitHub bir işlemi engellerse hangi koşulun etkili olduğunu doğrula; sorunu çözmek için sahibin yetkisini daraltma veya güvenlik kurallarını rastgele kaldırma.

### Birleştirme yetkisini korumalardan ayır

NextEthics’in ana dalı için iki etkin kural kullan. Birleştirme yetkisi kuralında yalnız **Restrict updates** bulunur; istisna belirtilen üç kimliğe ve yalnız PR üzerinden işlem yapmaya açıktır. Ayrı koruma kuralında istisna yoktur: PR zorunludur, force-push ve dal silme engellenir; geçerli inceleme ve test şartları korunur, genel bir ek inceleme şartı getirilmez. Yetki kuralını değiştirmeden önce korumaların etkin olduğunu doğrula. GitHub yetki istisnasına “bypass rules” diyebilir; bu seçenek bağımsız korumaları atlamamalıdır.
