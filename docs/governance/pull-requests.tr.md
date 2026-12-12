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
