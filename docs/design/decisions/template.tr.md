# ADR-NNNN: {Sorunun ve seçilen çözümün kısa başlığı}

| Alan | Değer |
|---|---|
| Durum | {Önerildi \| Kabul Edildi \| Reddedildi \| Yerini aldı: [ADR-NNNN](NNNN-title.tr.md)} |
| Tarih | {son durum değişikliğinin YYYY-MM-DD tarihi} |
| Karar Verenler | {kararı veren kişiler} |
| Danışılanlar | {görüşüne başvurulan kişiler veya ekipler} |
| İzlenebilirlik | {SRS gereksinimleri, ör. DSM-SMM req 18–19, DSM-DVE req 50} |
| Çözdüğü Maddeler | {kritik tasarım aşamasına ertelenmiş SRS maddeleri, ör. DSM-MDG req 15 (bkz. [ADR Yol Haritası §4](roadmap.tr.md#4-kritik-tasarım-aşaması-kaydı)) ya da —} |
| Son Karar Tarihi | {[ADR Yol Haritası §3](roadmap.tr.md#3-karar-takvimi) uyarınca karar tarihi ve kararı kullanan SDP artımı} |
| Yerine Geçtiği | {[ADR-NNNN](NNNN-title.tr.md) ya da —} |

<!-- Esas metin İngilizce dosyadır; Türkçe çevirisi aynı klasördeki NNNN-title.tr.md dosyasıdır ve aynı pull request içinde güncellenir. Gereksinimlere SRS'teki numaralandırmayla atıf yapılır: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Bağlam ve Problem Tanımı

{Bağlamı ve problemi iki üç cümleyle ya da bir soru olarak açıklayın. SRS gereksinimlerine, kararı kullanan SDP artımına ve SRS'in "kritik tasarım aşamasına" ertelediği her maddeye atıf yapın.}

## Karar Etkenleri

* {Etken 1, ör. bir gereksinim (DSM-DVE req 54)}
* {Etken 2, ör. bir kısıt (çevrimdışı hedef sunucu, bir bileşen paketinde mevcut kod)}
* {…}

## Değerlendirilen Seçenekler

* {Seçenek 1, ör. SDP §5'te listelenen bir tercih}
* {Seçenek 2, ör. bir bileşen paketinde hâlihazırda bulunan bir gerçekleştirim}
* {Seçenek 3}

## Karar Sonucu

Seçilen seçenek: "{Seçenek N}", çünkü {gerekçe: hangi etkenleri karşıladığı, hangi eleme ölçütünü sağladığı ya da diğerlerinden neden daha iyi olduğu}.

### Sonuçlar

* İyi, çünkü {olumlu sonuç, ör. artık karşılanabilir hâle gelen bir gereksinim, daha basit dağıtım (deployment)}
* Kötü, çünkü {olumsuz sonuç, ör. geçiş çalışması, işletilmesi gereken yeni bir bağımlılık}
* {Takip çalışması: ADR Yol Haritası §4'te çözüldü olarak işaretlenecek ertelenmiş maddeler, değiştirilecek kod}

### Doğrulama

{Bu karara uyumun nasıl denetlendiği: bir pytest testi, kararı kullanan SDP artımının Test veya Demo bölümündeki bir kalem ya da bir gözden geçirme kontrol listesi maddesi.}

## Seçeneklerin Artıları ve Eksileri

### {Seçenek 1}

{Örnek, açıklama veya daha fazla bilgi için bağlantı}

* İyi, çünkü {argüman}
* Nötr, çünkü {argüman}
* Kötü, çünkü {argüman}

### {Seçenek 2}

{…}

## Ek Bilgiler

{İlgili ADR'lere, SRS gereksinimlerine, SDP bölümlerine, kod yollarına, prototiplere veya ölçümlere bağlantılar. Bu kararın hangi koşulda yeniden ele alınması gerektiğini belirtin.}
