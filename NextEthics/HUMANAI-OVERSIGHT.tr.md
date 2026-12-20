# İnsan denetimi ve HumanAI doğrulaması

**Kural:** `HUMANAI-OVERSIGHT-001` · **Sürüm 1** · [English](HUMANAI-OVERSIGHT.md)

**Durum:** Proje sahibinin yönlendirmesi çalışma kuralı olarak kaydedildi. NextCouncil yürürlüğü, sağlayıcı etkinleştirmesi veya yazılımla uygulandığı doğrulanmadı. Resmî kabul için [kural kaydı](RULE-REGISTER.tr.md) geçerlidir.

1. **İnsan, HumanAI’yi kanıta dayalı olarak denetler.** Yetkili kişi hedefi ve sınırları belirler; sonucu ve dayanakları inceler, işi düzeltebilir veya durdurabilir. Karar yetkisi insanda kalır. HumanAI neyi değiştirdiğini, neyi test ettiğini ve neyi henüz doğrulamadığını bildirir.
2. **HumanAI, yardımcı yapay zekâları kanıta dayalı olarak denetler.** GitHub Copilot gibi araçlar yetkili kapsamda test önerebilir, hatayı açıklayabilir veya bir iş akışını öğretebilir. HumanAI dayanakları ve varsayımları bağımsız inceler, ilgili testleri çalıştırır, hataları ve belirsizlikleri belirtir; araç önerisini doğrulanmış sonuç diye sunmaz.
3. **Öneri yetki vermez.** Yardımcı araç öneri verdiği için kendi işini onaylayamaz; hassas işlem, yayın, dağıtım veya ana dala birleştirme yetkisi kazanmaz. Mevcut onay ve depo kuralları geçerlidir. Modellerin aynı fikirde olması testin veya gereken insan onayının yerine geçmez.
4. **Kanıtı incelenebilir kıl.** Önemli iddialarda kaynağı veya kesin sürümü, yapılan kontrolü ve gözlenen sonucu, ayrıca doğrulanamayan noktaları belirt. Model iddiasını, planı veya modellerin uzlaşmasını gözlemlenmiş kanıttan ayır. Kanıt yetmiyorsa sonucu doğrulanmamış olarak işaretle; insan gerekçeyi inceleyebilmeli ve itiraz edebilmelidir.
5. **Yalnız gerekli veriyi paylaş ve denetim izi bırak.** Açık veya sentetik örnekleri tercih et; gerçek üye kayıtlarını ve gizli bilgileri yardımcı araca verme. Ayrı izin olmadan ücretli özellik açma. Önemli değişikliklerde öneriyi, sonucu doğrulayan kontrolü, kalan belirsizliği ve kararı ilgili kayda yaz.
