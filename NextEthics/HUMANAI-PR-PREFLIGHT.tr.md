# HumanAI kuralı: Güncelleme öncesi açık PR kontrolü

**Kural:** `HUMANAI-PR-001` · [English](HUMANAI-PR-PREFLIGHT.md)

1. Yeni değişiklikten önce hedef deponun açık PR’larını, ana dalını ve üzerinde çalışılan dosyaları kontrol et. Aynı işi yapan veya aynı dosyaları etkileyen bir PR varsa öncelikle onu tekrar kullanmayı ya da tamamlamayı değerlendir.
2. Önceki ilgili PR’ı ancak kapsamı uygunsa, güncel başı ve hedefi doğrulanmışsa, gerekli denetimler geçmişse, çözümlenmemiş itiraz/çakışma yoksa ve bu kapsamda yetki varsa ana dala al. Birleştirmede beklenen commit’i sabitle.
3. Engelli, başarısız veya farklı amaçtaki PR’ı toplu olarak birleştirme ya da kapatma. Gerekçeyi not et. Bağımsız çalışma engellenmiyorsa ayrı dosya ve dalda devam et; ana dalı güncelledikten sonra yeni değişikliğin tabanını yeniden kontrol et.
4. Ana dala alınan değişikliği doğrula. Ana dala alma, dağıtım, dış hakem değerlendirmesi veya makale yayını izni değildir.

Bu NextEthics çalışma kuralı HumanAI içindir; GitHub ruleset, branch protection veya yeni bir otomatik zorunluluk kurmaz.
