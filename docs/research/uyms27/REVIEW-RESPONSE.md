# Middleware 2026 (Industry Track) hakem görüşleri ve UYMS 2027 sürümü

| Görüş | Yapılan | Yer |
|---|---|---|
| A: yoğun metin, çok kısaltma, örnek yok | Metin yeniden yazıldı; kısaltmalar ilk kullanımda açıklanıyor; konfigürasyon → MSD → karar örneği eklendi (`fault-injection/example/run.py` ile çalışır) | §2, §4 |
| A: [8]'e (RASSE 2025) göre yenilik belirsiz | Çizge modeli ve izdüşüm artık katkı sayılmıyor; UYMS 2026 bildirilerine de atıf var; katkılar üç maddede | §1 |
| A: tespit etkinliği kanıtı yok, hata enjeksiyonu önerisi | Hatalar kaynak depolara enjekte edildi, MDG'nin üretim hattı her aday için çalıştırıldı | §5, §6.1 |
| A: ağırlıkların ve rubriğin katkısı gösterilmemiş | Ağırlıklar çıkarıldı; rubriğin karara etkisi ve QoS'tan türetilen kritikliğin hatası ölçüldü | §3.3, §6.2 |
| A: planlanan ile gerçekleşen karışıyor | "Durum" paragrafı; Şekil 1'de kesikli çerçeve; Tablo 1'de "Bugünkü MSD" sütunu | §1, §3 |
| A: veri erişimi engelleri için somut kanıt | Eksik verinin ve edinme hatalarının etkisi ölçüldü. **Emek (kişi-ay) ve kurumsal onay süreleri için veri yok; metin bunu açıkça söylüyor** | §6.1, §6.4, §7 |
| A: yeniden düzenleme/önleme faydası örneksiz | Örnek olmadığı için iddia kaldırıldı | – |
| B: doğru/yanlış pozitif yok | Tablo 2; zararsız operatörler; delta kipi | §6.1, §6.2 |
| B: üretilmiş topoloji, tek makine | Giderilemedi; tehditlerde belirtildi. Eşleşme kuralları Fast DDS ile bağımsız olarak sınandı | §6.3, §8 |
| B: ağırlıklar kalibre değil, duyarlılık analizi yok | Ağırlıklar çıkarıldı; rubriğin kalibre edilmediği yazıldı | §3.3 |
| B: `DEADLINE`, `LATENCY_BUDGET`, `LIVELINESS` eksik | RxO kuralına eklendi; `DEADLINE` ve `LIVELINESS` için hata operatörü var | §3.2, Tablo 2 |
| B: özet, kapsanmayan S1 hatalarını öne çıkarıyor | Özet yalnız ölçülenleri anlatıyor | Özet |
| B: yeniden üretilebilirlik beyanı yok | Kod, ham sonuçlar ve örnek DSM deposunda | §10 |
| B: biçimsel model sonuçlarda kullanılmıyor | Biçimsel tanım ve ağırlık denklemleri çıkarıldı | – |
| B: başlıktaki köşeli parantez | Başlık değişti | Başlık |

Önceki sürümdeki gecikme ölçümleri kullanılmadı: iç prototipe aittir ve
yeniden ölçülemedi. Buradaki süreler MDG'ye ve başvuru kapısına aittir.
