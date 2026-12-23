🇬🇧 [English](SDP.md)

# Yazılım Geliştirme Planı (SDP)

**Kapsam:** Bu plan, Dijital Sistem Modeli (DSM) Bilgisayar Yazılım Konfigürasyon
Biriminin (CSCI) gereksinim mutabakatı olan
[SRS.tr.md](../requirements/SRS.tr.md) doğrultusunda geliştirilmesini kapsar:

* **§1, İş Kırılım Yapısı.** SRS'yi her bileşen için bir veya daha fazla olmak üzere teslimat kalemlerine ayırır.
* **§2, Artımlı Geliştirme Planı.** Teslimat kalemlerini, bağımlılık açısından güvenli bir sırayla, kesin olarak ardışık artımlara dizer. Her artım, bir bileşenin kapsamını DSM kullanıcı arayüzünün ilgili dilimiyle eşleştirir; böylece her artım uçtan uca bir gösterimle sonuçlanır.
* **§3, Geliştirme Takvimi.** Artımları tarihlendirir.
* **§4, Proje Yapısı.** Depo yerleşimini gösterir.
* **§5, Teknoloji Yığını.** Teknoloji seçimlerini listeler.
* **§6, İlerleme Durumu.** Mevcut kodun her bileşenin kaç gereksinimini karşıladığını gösterir.

**Atıf:** Gereksinimlere SRS'deki numaralarıyla atıf yapılır: `DSM-MDG req 4`; bir
gereksinimin bir maddesine `DSM-MDG req 2.1` biçiminde atıf yapılır ve numaralandırma her SRS bölümünde 1'den yeniden başlar.

---

## 1. İş Kırılım Yapısı

**Tablo 1. İKY Teslimat Kalemi Dağılımı**

| No | Bileşen | Kısaltma | Gereksinim Sayısı | Teslimat Kalemleri |
|---|---|---|---|---|
| 1 | Model Veri Üretici | DSM-MDG | 19 | 1 |
| 2 | Senaryo Üretici | DSM-SCG | 7 | 1 |
| 3 | Saha Verisi Yöneticisi | DSM-FDM | 6 | 1 |
| 4 | Analitik Veri Yöneticisi | DSM-ADM | 6 | 2 |
| 5 | Sistem Modeli Yöneticisi | DSM-SMM | 20 | 2 |
| 6 | Tasarım Doğrulama Motoru | DSM-DVE | 54 | 10 |
| **TOPLAM** | | | **113** | **17** |

Aşağıdaki her yaprak, gerçekleştirdiği SRS gereksinim numaralarına atıf yapar.

- **DSM**
  - **DSM-MDG**
    - **MDG: Model Veri Üretici** (req 1–20)
  - **DSM-SCG**
    - **SCG: Senaryo Üretici** (req 1–7)
  - **DSM-FDM**
    - **FDM: Saha Verisi Yöneticisi** (req 1–6)
  - **DSM-ADM**
    - **ADM: Analitik Veri Yöneticisi**
      - Sentetik Yol Veri Hazırlama (req 1, 3–4, 6)
      - Saha Yolu Veri Hazırlama (req 2, 5)
  - **DSM-SMM**
    - **SMM: Sistem Modeli Yöneticisi**
      - Yapısal Model Oluşturma (req 1–9, 15–20)
      - Analitik Veri Bağlama (req 10–14)
  - **DSM-DVE**
    - **DVE: Tasarım Doğrulama Motoru**
      - Kullanıcı Etkileşimi ve İşlemler (req 1–14, 16–17, 42–50)
        - Erişim ve Model Kurulum Verisi işlemleri (req 1–8)
        - Modelin Oluşturulması ve Görüntülenmesi (req 9, 43)
        - Çalışma Modeli Düzenleme ve Bulgular (req 17, 42, 44–47)
        - Sentetik Veri Kurulumu ve Takibi (req 10.2, 12–14)
        - Saha Verisi Seçimi ve Bağlama Durumu (req 10.1, 11, 16)
        - Simülasyon Senaryosu Kaydı (req 48)
        - Raporlama ve Otomasyon (req 49–50)
      - Yapısal Tasarım Doğrulaması (req 15, 18–30)
      - Davranışsal Simülasyon ve Analiz (req 31–41)
      - Kurulum Uygunluk Değerlendirmesi (req 51–54)

---

## 2. Artımlı Geliştirme Planı

Artım 0, depo iskelesini (temel altyapı) ve geliştirme veri kaynaklarını oluşturur.
Bunu izleyen yedi işlevsel artım ve ardından üç kapanış artımı, bağımlılık açısından
güvenli bir sırayla birer birer ele alınır. Her işlevsel artım, bir veya daha fazla
bileşenin gereksinimlerini DSM kullanıcı arayüzünün ilgili dilimiyle birlikte teslim
eder. Her artım, §5'teki tek DSM ürününün parçası olarak sunulur ve temiz kurulmuş
bir sistem üzerinde gösterilir.

**Kapatır**, kalan gereksinimleri o artıma düşen bileşeni belirtir; bir sonucu değil,
kapsamı ifade eder. **Kabul kriterleri** her artım için geçerlidir: listelenen
gereksinimler karşılanmış, Tasarım paragrafının ertelediği SRS maddeleri kararlaştırılmış
veya kayıtlı bir gerekçeyle devredilmiş, Test kalemleri gösterilmiş ve Gösterim uçtan
uca çalıştırılmış olmalıdır. Bir kutu, kriteri mevcut kod üzerinde tam olarak sağlandığında
işaretlenir; kısmen karşılanan açık bir kriter tarihli bir durum satırı taşır.

**Tablo 2. Artımlara Genel Bakış**

| # | Artım | Teslim edilen gereksinimler | Kapatır | Durum |
|---|---|---|---|---|
| 0 | Proje İskelesi | — | — | Tamamlandı |
| 1 | Model Kurulum Verisi Üretimi | DSM-MDG req 1–20; DSM-DVE req 1–8 | DSM-MDG | Devam Ediyor |
| 2 | Temel Sistem Modeli Oluşturma | DSM-SMM req 1–9, 15–20; DSM-DVE req 9, 43 | — | Planlandı |
| 3 | Yapısal Tasarım Doğrulaması | DSM-DVE req 15, 17–30, 42, 44–47 | — | Planlandı |
| 4 | Sentetik Veri Hattı | DSM-SCG req 1–7; DSM-ADM req 1, 3–4, 6; DSM-DVE req 10.2, 12–14 | DSM-SCG | Planlandı |
| 5 | Saha Verisi Hattı | DSM-SMM req 10–14; DSM-FDM req 1–6; DSM-ADM req 2, 5; DSM-DVE req 10.1, 11, 16 | DSM-FDM, DSM-ADM, DSM-SMM | Planlandı |
| 6 | Davranışsal Tasarım Analizi | DSM-DVE req 31–41, 48 | — | Planlandı |
| 7 | Kurulum Uygunluk Değerlendirmesi | DSM-DVE req 49–54 | DSM-DVE | Planlandı |
| 8 | Entegrasyon Sağlamlaştırma ve Kapasite Doğrulama | — | — | Planlandı |
| 9 | Pilot İşletim, Eğitim ve Dokümantasyon | — | — | Planlandı |
| 10 | Kabul ve Üretime Devir | — | — | Planlandı |

Artım 0 ve Artım 8–10 herhangi bir gereksinim teslim etmez. Artım 0 depoyu ve geliştirme
veri kaynaklarını kurar; Artım 8–10 ise tüm kümeyi yük altında, pilot işletimde ve kabulde
yeniden gösterir.

İki gereksinim iki artıma yayılarak teslim edilir ve her iki artım da bunu yerinde
belirtir: `DSM-ADM req 4` sentetik yolda Artım 4'te gerçekleştirilir ve saha yolunda
Artım 5'te kapatılır; `DSM-DVE req 10` ise Artım 4'te req 10.2 ve Artım 5'te req 10.1
olarak bölünür.

### Artım 0: Proje İskelesi

| Bileşen | Teslimat Kalemi |
|---|---|
| — | Depo iskelesi ve geliştirme veri kaynakları |

**Tasarım:** Herhangi bir SRS gereksinimi gerçekleştirilmez. §4'teki depo yerleşimini ve
`DSM-MDG req 2`'nin dış kaynaklarının yerini tutan geliştirme veri kaynaklarının kurulumunu
belirler. Her ikisi de tamamlanmış bir küme olarak değil, bir yapı olarak kararlaştırılır:
yerleşime uyulur ve her dağıtım paketi bir bileşen ona ilk kez ihtiyaç duyduğunda oluşturulur;
bir yer tutucu kaynak da bir bileşen o kaynak türüne ilk kez ulaştığında kurulur.

**Geliştirme:** §4 yerleşiminin paket iskeletleri, çevrimdışı paketleme mekanizması ve
her biri ilk ihtiyaç duyulduğunda eklenen geliştirme veri kaynakları ile §4'teki
doküman kümesi.

**Test:** Her paket kurulur, her test takımı çalışır ve geliştirme veri kaynakları seçilen
bir proje, platform ve sistem sürümüne hizmet verir.

**Gösterim:** Temiz bir checkout çevrimdışı kurulur, testleri çalışır ve geliştirme veri
kaynakları seçilen bir bağlama hizmet verir.

**Kabul kriterleri:**
- [x] §4'teki depo yerleşimi belirlenmiş ve uygulanmaktadır; bir dağıtım paketi ona ilk ihtiyaç duyan artım tarafından oluşturulur ve var olduğu andan itibaren çevrimdışı kurulur
- [x] Geliştirme veri kaynaklarının kurulumu belirlenmiştir; DSM-MDG req 2'nin bir dış kaynağı için yer tutucu, ona ilk ihtiyaç duyan artım tarafından eklenir
- [x] §4'teki doküman kümesi yerindedir ve §3'teki takvim temel çizgiye (baseline) alınmıştır
- [x] Gösterim uçtan uca çalıştırılmıştır

### Artım 1: Model Kurulum Verisi Üretimi

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-MDG | Model Kurulum Verisi Üretimi (req 1–20) |
| DSM-DVE | Erişim ve Model Kurulum Verisi işlemleri (req 1–8) |

**Kapatır:** DSM-MDG

**Tasarım:** ADR-0005'in karara bağladığı iki noktayı kararlaştırır: ağ topolojisinin Ansible
deposundan nasıl okunacağı (`DSM-MDG req 3.1`) ve `DSM-MDG req 16`'nın zorunlu dosya kümesi.

**Geliştirme:** MDG; bağlamı ve envanteri (req 4–12), ağ topolojisini otomatik olarak veya
kullanıcının yüklediği bir dosyadan (req 3) ve kaynak dosyaları dosya kayıtlarıyla birlikte (req 14–15) edinir,
zorunlu alan denetimini çalıştırır (req 18) ve Model Kurulum Verisi dosyasını kaydeder
(req 20). DVE; oturum açma ve yetkilendirme, bağlam seçimi, kaynak konfigürasyonu, üretimin
başlatılması ve durumu ile hata gösterimini ekler.

**Test:** Çalışan yolların yanı sıra hata yolları: req 13'ün hata durumu, req 16'nın
"eksik veri" durumu, req 17'nin dosya hataları ve req 19'un kayıt içeriği. Uçtan uca
yürütülen bir üretim, Artım 2'nin girdi olarak aldığı bir dosya ortaya koyar.

**Gösterim:** Bir operatör oturum açar, bir proje, platform ve sistem sürümü seçer ve
geçerli sürümün işaretlendiğini görür; dört dış kaynağın tamamına bağlanır, Model Kurulum
Verisi üretimini başlatır ve izler, her kaynağın erişilebilirliğini ve her hatayı görür
ve seçilen bağlamın Model Kurulum Verisi dosyasını elde eder.

**Kabul kriterleri:**
- [ ] DSM-MDG req 1–20 ve DSM-DVE req 1–8 karşılanmıştır
  - **Kısmi (2026-12-24), karşılananlar:** DSM-MDG req 1, 2.4, 6–12, 14, 16, 19; DSM-DVE req 4–6, 8
  - **Açık, DSM-MDG:**
    - req 2.3: paket deposu erişimi yoktur
    - req 3: topoloji dosyası yüklenemez; otomatik yol, Ansible deposunu kasıtlı yer tutucu
      ayrıştırıcı üzerinden okur (ADR-0005)
    - req 4: kaynak adı ve erişim yöntemi kullanıcıdan değil, `dve.ini` dosyasından gelir
    - req 5: kaynak konfigürasyonu oturum başına tutulur, kaydedilmez
    - req 13: sistem hiyerarşisi verisi bulunmayan bir birim hata durumuyla işaretlenmez
    - req 15: yalnızca zorunlu dosyalar bir dosya kaydı alır ve kayıt, dosyanın güncellenme zamanını değil, edinim zamanını taşır
    - req 17: hatalı biçimlendirilmiş bir konu (topic) manifestosu veya çalıştırmayı durduran bir hata gösterilir, ancak bir dosyaya kaydedilmez
    - req 18: zorunlu alan denetimi yalnızca beş kayıt türünü kapsar
    - req 20: zorunlu alan denetiminden geçemeyen kaynak veri hata olarak kaydedilir, ancak yine de dosyaya yazılır
  - **Açık, DSM-DVE:**
    - req 1–2: etkileşime girilecek yalnızca DSM-MDG mevcuttur
    - req 3: dizin hizmeti sabit bir kullanıcı kümesidir ve roller uygulanmaz; ADR-0004 ile birlikte Artım 8'e devredilmiştir
    - req 7: erişilebilirlik yalnızca bir kaynak bağlandığında denetlenir
- [ ] Ertelenen DSM-MDG req 3.1 ve DSM-MDG req 16 noktaları kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
  - **Açık (2026-12-24):** her ikisi de ADR-0005'i beklemektedir; kod geçici olarak topolojiyi Ansible deposundan okur ve birim başına bir `Makefile` ile bir konu manifestosu gerektirir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır
  - **Kısmi (2026-12-15):** geliştirme veri kaynakları üzerinde bir üretim oturum açmadan kaydedilmiş bir dosyaya kadar çalışır ve erişim, yetkilendirme ve eksik dosya hataları raporlanır; dört dış kaynaktan yalnızca ikisine bağlanılabildiği için Gösterim açıktır ve DSM-SMM mevcut olmadığı için Artım 2'ye devir açıktır

### Artım 2: Temel Sistem Modeli Oluşturma

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-SMM | Yapısal Model Oluşturma (req 1–9, 15–20) |
| DSM-DVE | Modelin Oluşturulması ve Görüntülenmesi (req 9, 43) |

**Tasarım:** `DSM-SMM req 19` tarafından ertelenen eşzamanlı kullanıcı sayısını kararlaştırır.
`DSM-SMM req 20` buraya aittir, çünkü sürece özgü modeli üreten oluşturma yolu budur;
onu kullanan değerlendirme Artım 7'de gelir.

**Geliştirme:** SMM, Model Kurulum Verisi dosyasını denetler ve onu req 6–8'in varlık,
ilişki ve öznitelik gösterimiyle Temel Sistem Modeline dönüştürür, oluşturma hatalarını
raporlar (req 9), modeli kaydeder ve sunar (req 15–17) ve req 20'nin sürece özgü modeli
dahil olmak üzere eşzamanlı kullanım altında tutarlılığını korur (req 18–19). DVE, model
oluşturmanın izlenmesini (req 9) ve req 43'ün gezinme işlemlerini ekler.

**Test:** Artım 1'in dosyasından oluşturulan ve başarısız bir denetimin geçiştirilmek
yerine raporlandığı bir model (req 3, 9), tam düğüm, ilişki ve öznitelik kapsamı
(req 6–8), req 15'in model kaydı, tutarlı sonuçlar veren iki eşzamanlı oturum (req 18),
temelinden yalnızca aday sürümle ayrılan sürece özgü bir model (req 20) ve filtreleme
gerektirecek büyüklükte bir model üzerinde gezinme (req 43).

**Gösterim:** Bir operatör, seçilen Model Kurulum Verisi dosyasından bir Temel Sistem
Modeli oluşturur, başarılı olduğunu görür, ardından arar, filtreler, yakınlaştırır,
kaydırır ve öznitelikleri okur — bu sırada ikinci bir oturum aynı model üzerinde çalışır
ve hiçbiri etkilenmez.

**Kabul kriterleri:**
- [ ] DSM-SMM req 1–9, 15–20 ve DSM-DVE req 9, 43 karşılanmıştır
  - **Kısmi (2026-12-15):** DSM-DVE req 43'ün gezinme işlemleri mevcuttur, ancak Model Kurulum Verisi dosyası üzerindedir ve proje, platform, sistem sürümü ve yazılım birimi filtreleri yoktur; DSM-SMM ve DSM-DVE req 9 uygulanmamıştır
- [ ] Ertelenen DSM-SMM req 19 noktası kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 3: Yapısal Tasarım Doğrulaması

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-DVE | Yapısal Tasarım Doğrulaması (req 15, 18–30) |
| DSM-DVE | Çalışma Modeli Düzenleme ve Bulgular (req 17, 42, 44–47) |

**Tasarım:** Planın en büyük açık tasarım alanı: SRS, req 20, 22–26, 30 ve 42'nin kural
ve metrik içeriğini erteler ve bu artım her birini kararlaştırır ya da açıkça devreder.

**Geliştirme:** DVE, req 20–30'un yapısal denetimlerini Temel Sistem Modeline veya
kullanıcının yapısal bütünlüğünü bozmadan değiştirdiği bir çalışma modeline (req 17) karşı
çalıştırır, modelin kendisini hiçbir zaman değiştirmez (req 15) ve bulguları req 42 ve
44–47'ye göre raporlar.

**Test:** Her denetim, onu ihlal eden ve etmeyen birer modele karşı; etkilenen varlık,
kanıtı ve önem derecesi belirtilerek çalıştırılır; bir çalışma modeli düzenlenirken model
dokunulmadan kalır. Ertelenen bir kural hâlâ açıksa, denetimin mekaniği gösterilir ve eşik
değeri devredilmiş olarak kaydedilir.

**Gösterim:** Bir operatör bir çalışma modelini düzenler — düğüm ve ilişki ekler ve
kaldırır, öznitelikleri günceller — ona karşı tasarım doğrulamasını çalıştırır ve önem
derecesine göre sınıflandırılmış ve sıralanmış, her biri etkilenen varlığı ve kanıtını
belirten bulguları inceler.

**Kabul kriterleri:**
- [ ] DSM-DVE req 15, 17–30, 42, 44–47 karşılanmıştır
- [ ] DSM-DVE req 20, 22–26, 30 ve 42'nin ertelenen kural içeriği kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 4: Sentetik Veri Hattı

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-SCG | Senaryo Üretici (req 1–7) |
| DSM-ADM | Sentetik Yol Veri Hazırlama (req 1, 3–4, 6) |
| DSM-DVE | Sentetik Veri Kurulumu ve Takibi (req 10.2, 12–14) |

**Kapatır:** DSM-SCG

**Tasarım:** Analitik Değerlendirme Verisi zincirinin ilk yarısı: `DSM-ADM req 4` saha
yolunda Artım 5'te kapanır. `DSM-SCG req 2`'nin simülasyon süreçlerini ve `DSM-ADM req 4`'teki
Analitik Değerlendirme Verisinin içeriğini kararlaştırır.

**Geliştirme:** SCG, senaryo girdilerinden sentetik veri üretir ve bu veriyi girdileriyle
birlikte izlenebilir biçimde kaydeder (req 3–7). ADM bu veriden Analitik Değerlendirme
Verisini hazırlar (req 1, 3–4) ve hatalı biçimlendirilmiş girdiyi raporlar (req 6). DVE,
sentetik kaynağı, senaryo girdilerini ve her iki üretimin takibini sunar (req 10.2, 12–14).

**Test:** SCG req 4'ün şemasına, alan adlandırmasına ve değer aralıklarına ve kullanıcının
belirlediği yoğunluk ve aralığa uygunluk; senaryoya, zamana, bağlama ve girdilere
izlenebilir çıktılar (req 5–6); ADM tarafından raporlanan hatalı biçimlendirilmiş girdi
(req 6); her iki üretimin başlatılması, takip edilmesi ve raporlanması (req 13–14).

**Gösterim:** Bir operatör, Analitik Değerlendirme Verisi kaynağı olarak sentetik veriyi
seçer; kapsamı, türü, zaman aralığını, yoğunluğu ve veri türlerini belirler; sentetik
veri üretimini ve ardından Analitik Değerlendirme Verisi üretimini başlatır ve izler ve
verinin, varsa biçim veya eksik alan hatalarıyla birlikte, senaryosuna ve girdilerine
bağlı olarak kaydedildiğini görür.

**Kabul kriterleri:**
- [ ] DSM-SCG req 1–7, DSM-ADM req 1, 3, 6 ve DSM-ADM req 4'ün sentetik yolu ile DSM-DVE req 10.2, 12–14 karşılanmıştır
- [ ] Ertelenen DSM-SCG req 2 ve DSM-ADM req 4 noktaları kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 5: Saha Verisi Hattı

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-SMM | Analitik Veri Bağlama (req 10–14) |
| DSM-FDM | Saha Verisi Yöneticisi (req 1–6) |
| DSM-ADM | Saha Yolu Veri Hazırlama (req 2, 5; req 4'ü kapatır) |
| DSM-DVE | Saha Verisi Seçimi ve Bağlama Durumu (req 10.1, 11, 16) |

**Kapatır:** DSM-FDM, DSM-ADM, DSM-SMM

**Tasarım:** `DSM-FDM req 6` tarafından ertelenen depolama kapasitesini kararlaştırır.
Bağlayıcı kaynaktan bağımsızdır: her iki yol da Temel Sistem Modeline aynı şekilde ulaşır.

**Geliştirme:** FDM, Sistem Saha Kayıtlarını depolar, yükler, kaydeder ve sunar ve hatalı
yüklemeleri raporlar (req 1–5); bunu kararlaştırılan kapasitede yapar (req 6). ADM bu
kayıtları edinir ve onlardan Analitik Değerlendirme Verisi üretir, okunamayanları raporlar
(req 2, 4, 5). SMM bu veriyi modele bağlar, modelden ayrılabilir tutar ve eşleşmeyen
kayıtları raporlar (req 10–14). DVE, kaynak seçimini, kayıt seçimini ve bağlama durumunu
sunar (req 10.1, 11, 16).

**Test:** req 4'ün her kriterine göre yükleme, kayıt ve seçim ile yükleme hatalarının
raporlanması (req 5); saha ve sentetik verinin ayrılabilir tutulması; eşleşmeyen kayıtları
raporlayan (req 14), kaynak türünü koruyan (req 12) ve Temel Sistem Modelini tam olarak
Artım 2'nin ürettiği hâliyle bırakan (req 13) bağlama.

**Gösterim:** Artım 4'ün sentetik kaynaklı verisi model değiştirilmeden bağlanır ve
kaynağı gösterilir. Operatör ardından Sistem Saha Kayıtlarını seçer; kayıtları yükler
ve proje, platform, sistem sürümü, kaynak ve yükleme zamanına göre seçer ve saha kaynaklı
verinin aynı bağlayıcı üzerinden, kökeni ve eşleşme durumuyla birlikte bağlandığını görür.

**Kabul kriterleri:**
- [ ] DSM-SMM req 10–14, DSM-FDM req 1–6, DSM-ADM req 2 ve 5 ile kapatılmış DSM-ADM req 4 ve DSM-DVE req 10.1, 11, 16 karşılanmıştır
- [ ] Ertelenen DSM-FDM req 6 noktası kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 6: Davranışsal Tasarım Analizi

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-DVE | Davranışsal Simülasyon ve Analiz (req 31–41) |
| DSM-DVE | Simülasyon Senaryosu Kaydı (req 48) |

**Tasarım:** Kendisine ait hiçbir şeyi ertelemez; Artım 3'teki req 42 kurallarıyla
sınıflandırır ve Artım 7'de kararlaştırılan req 49 raporunu besler.

**Geliştirme:** DVE, sentetik kaynaklı Analitik Değerlendirme Verisiyle (req 31–36: akış,
etkin olmayan varlık etkileri, trafik, yayılım, özet göstergeler) ve saha kaynaklı veriyle
(req 37–41: sağlık ve kullanım, hatalar ve zaman aşımları, gecikme ve kayıp, mimari sapma
(architectural drift), olay kayıtları, özet göstergeler) analiz yapar ve her senaryoyu
req 48'e göre kaydeder.

**Test:** Her analiz, onu işleten veri üzerinde; req 35'in yayılım yolu en az bir ara
düğüm üzerinden izlenerek; req 39'un üç biçiminin tamamında sapma tespit edilerek;
senaryo req 48'e göre kaydedilerek ve model req 15'e göre dokunulmadan bırakılarak.

**Gösterim:** Bir operatör, sentetik kaynaklı veri üzerinde — akış, etkin olmayan bir
düğüm, artan yoğunluk, arıza ve bant genişliği yayılımı — ve saha kaynaklı veri üzerinde
— sağlık, kullanım, hatalar, gecikme ve sapma — analiz çalıştırır; yayılım yolları ve en
yüksek kullanımlı varlıklar özet göstergeler olarak sunulur ve senaryo sonuçlara bağlı
olarak kaydedilir.

**Kabul kriterleri:**
- [ ] DSM-DVE req 31–41 ve 48 karşılanmıştır
- [ ] DSM-DVE req 42'nin sınıflandırma kuralları Artım 3'te kararlaştırıldığı şekliyle kullanılmış ve DSM-DVE req 49'un rapor biçimi Artım 7'ye devredilmiş olarak kaydedilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 7: Kurulum Uygunluk Değerlendirmesi

| Bileşen | Teslimat Kalemi |
|---|---|
| DSM-DVE | Raporlama ve Otomasyon (req 49–50) |
| DSM-DVE | Kurulum Uygunluk Değerlendirmesi (req 51–54) |

**Kapatır:** DSM-DVE

**Tasarım:** SRS'nin ertelediği iki madde buraya düşer: req 49'un rapor biçimi ve req 52'nin
puanlama yöntemi. req 50 ve 54'ün otomasyon istemcileri bunları doğrudan tükettiği için
her biri, artım ele alınmadan önce kararlaştırılmalıdır (tercihen).

**Geliştirme:** DVE, req 49'a göre raporlar; kullanıcı arayüzünün isteklerini derleme
otomasyonu araçlarından ve komut satırından, her ikisi için durum bilgisi ve bağımsız
eşzamanlı çalıştırmalarla kabul eder (req 50) ve bir aday birimi req 51'in başlıkları
altında, req 52'nin kontrol kuralları ve puanlamasıyla, req 53'ün engelleme kararıyla ve
req 54'ün birim başına makine tarafından okunabilir sonuçlarıyla değerlendirir — her
değerlendirme, `DSM-SMM req 20`'nin aday etrafında oluşturduğu sürece özgü model üzerinde
yapılır.

**Test:** Rapor içeriğinin req 49'un madde listesine göre denetimi; bir otomasyon istemcisi
tarafından gönderim, durum ve sonuç; kritik veya engelleyici bir bulgunun herhangi bir
puanda uygunsuzluk kararı vermesi (req 53); bir birimin engelleyici bulgusunun diğerlerinin
puanlarını değiştirmeden bıraktığı, aynı anda değerlendirilen birkaç birim (req 54,
`DSM-SMM req 19`).

**Gösterim:** Bir otomasyon istemcisi, bir veya daha fazla aday birim için kurulum uygunluk
değerlendirmesi gönderir; sistem her birim için uygunluk puanını, puan sınıfını, engelleyici
bulguları ve kurulum kararını, toplu sonuçla birlikte makine tarafından okunabilir biçimde
döndürür, kritik veya engelleyici bir bulguda engeller ve bunun arkasındaki ayrıntılı
raporu düzenler.

**Kabul kriterleri:**
- [ ] DSM-DVE req 49–54 karşılanmıştır
  - **Kısmi (2026-12-22):** req 50'nin web API'si ve durum raporlamasıyla eşzamanlı ve
    bağımsız çalışan işlemleri Model Kurulum Verisi üretimi üzerinde zaten mevcuttur;
    `dsm` komutu yalnızca sunucuyu başlatır; komut satırı istekleri, derleme aracı giriş
    noktası, analiz istekleri ve req 49, 51–54 uygulanmamıştır
- [ ] Ertelenen DSM-DVE req 49 ve 52 noktaları kararlaştırılmış veya kayıtlı bir gerekçeyle devredilmiştir
- [ ] Test kalemleri gösterilmiş ve Gösterim temiz kurulmuş bir sistem üzerinde uçtan uca çalıştırılmıştır

### Artım 8: Entegrasyon Sağlamlaştırma ve Kapasite Doğrulama

| Bileşen | Teslimat Kalemi |
|---|---|
| — | Eşzamanlılık, kapasite ve otomasyon gereksinimlerinin tüm sistem düzeyinde doğrulanması |

**Tasarım:** Yeni gereksinim yoktur; her artımın gösterimi tek bir sistem üzerinde,
`DSM-SMM req 19` ve `DSM-FDM req 6`'nın kararlaştırılan değerlerine ve `DSM-DVE req 50, 54`'ün
otomasyon davranışına karşı tekrarlanır.

**Geliştirme:** ADR-0004 (LDAP kimlik doğrulama, yetkilendirme, oturum koruması ve kimlik
bilgileri) ile ADR-0006 (yürütme, eşzamanlılık ve kayıtlar) uygulanır ve önceki artımların geçici
tasarımı bu kararlara uygun hâle getirilir. Her gösterim eşzamanlı oturumlar altında yeniden çalıştırılır, kesintiye
uğrayan ve sürdürülen işlemlerin davranışı `DSM-DVE req 47`'ye göre sağlamlaştırılır ve
erişilebilirlik gösterimi (`req 7`) ile kimlik doğrulama ve yetkilendirme sınırı (`req 3`),
otomasyon giriş noktası dahil her giriş noktasında doğrulanır.

**Test:** Eşzamanlı oturumlar altında model bütünlüğü ve sorgu tutarlılığı
(`DSM-SMM req 18`), bağımsız işlemler (`DSM-SMM req 19`, `DSM-DVE req 54`), kararlaştırılan
kapasitede kayıt hacmi (`DSM-FDM req 6`) ve planlanmamış bir sapma olmadan planlanan
süresine ulaşan sürekli bir çalıştırma.

**Gösterim:** Yedi işlevsel artımın tüm yetenekleri, tek bir sistem üzerinde eşzamanlı çok
oturumlu yük altında sürekli bir süre boyunca çalışır ve doğrulama, analiz ve
değerlendirme sonuçları üretmeyi sürdürür.

**Kabul kriterleri:**
- [ ] Her artım gösterimi tüm sisteme karşı başarıyla geçer ve DSM-DVE req 3 her giriş noktasında sağlanır
- [ ] Kararlaştırılan kullanıcı sayısında DSM-SMM req 18–19 ve kararlaştırılan kapasitede DSM-FDM req 6 yük altında sağlanır
- [ ] Sürekli çalıştırma planlanan süresine ulaşır; kalan her kalem Artım 9 için kaydedilir

### Artım 9: Pilot İşletim, Eğitim ve Dokümantasyon

| Bileşen | Teslimat Kalemi |
|---|---|
| — | Kurumsal pilot işletim, operatör eğitimi ve dokümantasyon |

**Tasarım:** Yeni tasarım yoktur. Pilot senaryolar artım gösterimlerini kurumsal veri
üzerinde yeniden çalıştırır ve operatör dokümantasyonu kullanıcıya yönelik
gereksinimleri kapsar.

**Geliştirme:** Pilot kullanımın ortaya çıkardığı kullanılabilirlik kalemleri, her biri
ilgili olduğu gereksinime göre ifade edilerek düzeltilir ve `DSM-DVE req 49`'un raporu
kurumsal veri üzerinde doğrulanır.

**Test:** Pilot operatörler her akışı yardım almadan yürütür ve geri bildirime dayalı her
değişiklik, ilgili olduğu gereksinimleri yeniden gösterir.

**Gösterim:** Pilot operatörler, Model Kurulum Verisi üretiminden komut satırından yapılan
bir kurulum uygunluk değerlendirmesine kadar ekipten destek almadan ilerler.

**Kabul kriterleri:**
- [ ] Her pilot senaryo yardım alınmadan yürütülmüştür
- [ ] Kullanılabilirlik listesi kapatılmış veya her açık kalem kayıtlı bir gerekçeyle devredilmiştir
- [ ] Operatör dokümantasyonu ve eğitim materyali yayımlanmıştır
- [ ] Çevrimdışı kurulum pilot ortamda doğrulanmıştır

### Artım 10: Kabul ve Üretime Devir

| Bileşen | Teslimat Kalemi |
|---|---|
| — | CSCI kabulü, ertelenen maddelerin kapatılması ve üretime devir |

**Tasarım:** Yeni tasarım yoktur. SRS'nin ertelediği her madde kararlaştırılır veya kayıtlı
bir gerekçeyle kabulün ötesine devredilir ve SRS, kayıt altındaki mutabakat olarak temel
çizgiye alınır. Her maddenin son tarihi, onu kararlaştıran ADR'nin karar tarihidir
([ADR Yol Haritası §3](../design/decisions/roadmap.tr.md#3-karar-takvimi)):
- 2026-12-31, ADR-0005 ve ADR-0006: `DSM-MDG req 3.1 and 16`, `DSM-SMM req 19`
- 2027-06-01, ADR-0008 ve kural aileleri: `DSM-DVE req 20, 22–26, 30 and 42`
- 2027-09-01, ADR-0009 ve ADR-0010: `DSM-SCG req 2`, `DSM-ADM req 4`, `DSM-FDM req 6`
- 2027-12-01, ADR-0011: `DSM-DVE req 49 and 52`

**Geliştirme:** Artım 9'dan kalan kusurlar giderilir ve geri alma planı ile destek devri
dahil olmak üzere pilottan üretime geçiş hazırlanır.

**Test:** Kabul çalıştırması, 113 gereksinimin tamamını artım gösterimleri üzerinden yeniden
gerçekleştirir; ardından her artımın kabul kriterleri gözden geçirilir.

**Gösterim:** Model Kurulum Verisi üretimi, model oluşturma, yapısal doğrulama, sentetik
ve saha Analitik Değerlendirme Verisi, davranışsal analiz ve komut satırından bir
değerlendirme, uçtan uca.

**Kabul kriterleri:**
- [ ] Altı bileşenin tamamı ve CSCI kabul edilmiştir
- [ ] Ertelenen her madde kararlaştırılmış veya kayıtlı bir gerekçeyle açıkça devredilmiştir
- [ ] SRS ve bu plan temel çizgiye alınmıştır
- [ ] Üretime devir ve geri alma tatbikatı gerçekleştirilmiştir
- [ ] Kapanış raporu yayımlanmıştır

---

## 3. Geliştirme Takvimi

**Tahmini tamamlanma: 2028-06-30.** §2'ye göre Artım 0, yedi işlevsel artım ve üç kapanış
artımı, bağımlılık açısından güvenli bir sırayla kesin olarak ardışık biçimde ele alınır;
**2026-07-06** tarihinde başlar ve **2028-06-30** tarihinde biter — toplam
**104 iş haftası**. Kapsama ve ağırlığa göre boyutlandırılan işlevsel artımlar, bileşen
çalışması ile kullanıcı arayüzü çalışmasının eşzamanlı yürüdüğü, 7–13 haftalık, gösterilebilir,
uçtan uca dilimlerdir; kapanış artımları 8–16 hafta sürer. Bir hafta = 5 iş
günü (hafta sonları hariç).

**Tablo 3. Artım Takvimi Özeti**

| Artım | Başlangıç | Bitiş | Süre |
|---|---|---|---|
| 0 — Proje İskelesi | 2026-07-06 | 2026-07-17 | 2w |
| 1 — Model Kurulum Verisi Üretimi | 2026-07-20 | 2026-09-04 | 7w |
| 2 — Temel Sistem Modeli Oluşturma | 2026-09-07 | 2026-11-06 | 9w |
| 3 — Yapısal Tasarım Doğrulaması | 2026-11-09 | 2027-01-22 | 11w |
| 4 — Sentetik Veri Hattı | 2027-01-25 | 2027-03-12 | 7w |
| 5 — Saha Verisi Hattı | 2027-03-15 | 2027-05-14 | 9w |
| 6 — Davranışsal Tasarım Analizi | 2027-05-17 | 2027-08-13 | 13w |
| 7 — Kurulum Uygunluk Değerlendirmesi | 2027-08-16 | 2027-10-08 | 8w |
| 8 — Entegrasyon Sağlamlaştırma ve Kapasite Doğrulama | 2027-10-11 | 2028-01-28 | 16w |
| 9 — Pilot İşletim, Eğitim ve Dokümantasyon | 2028-01-31 | 2028-05-05 | 14w |
| 10 — Kabul ve Üretime Devir | 2028-05-08 | 2028-06-30 | 8w |

**Takvime göre durum (2026-12-22):** yukarıdaki tarihler temel çizgidir (baseline) ve
değişmemiştir. Artım 1 bitiş tarihini geçmiştir ve hâlâ devam etmektedir. Artım 2'nin tarihleri
geçmiştir, Artım 3'ün takvim dönemi ise sürmektedir; ikisi de henüz başlamamıştır.

**Şekil 1. DSM Geliştirme Takvimi**

```mermaid
%%{init: { 'themeVariables': { 'excludeBkgColor': 'rgba(128,128,128,0.08)' } } }%%
gantt
    title DSM Geliştirme Takvimi (Tahmini Tamamlanma Haziran 2028)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    excludes weekends

    section Proje İskelesi
    Proje İskelesi (2w)           :scaffold1, 2026-07-06, 2026-07-17
    Artım 0 Gösterimi (0d)        :milestone, demo0, after scaffold1, 0d

    section DSM-MDG — Model Veri Üretici
    Model Kurulum Verisi Üretimi MDG (7w)         :mdg, 2026-07-20, 2026-09-04
    Artım 1 Gösterimi (0d)                        :milestone, demo1, after mdg, 0d

    section DSM-SCG — Senaryo Üretici
    Senaryo Üretici SCG (3w)                      :scg, 2027-01-25, 2027-02-12

    section DSM-FDM — Saha Verisi Yöneticisi
    Saha Verisi Yöneticisi FDM (3w)               :fdm, 2027-04-12, 2027-04-30

    section DSM-ADM — Analitik Veri Yöneticisi
    Sentetik Yol Veri Hazırlama ADM (4w)          :adpa, 2027-02-15, 2027-03-12
    Artım 4 Gösterimi (0d)                        :milestone, demo4, after adpa, 0d
    Saha Yolu Veri Hazırlama ADM (2w)             :adpb, 2027-05-03, 2027-05-14
    Artım 5 Gösterimi (0d)                        :milestone, demo5, after adpb, 0d

    section DSM-SMM — Sistem Modeli Yöneticisi
    Yapısal Model Oluşturma SMM (9w)              :smm01, 2026-09-07, 2026-11-06
    Artım 2 Gösterimi (0d)                        :milestone, demo2, after smm01, 0d
    Analitik Veri Bağlama SMM (4w)                :smm02, 2027-03-15, 2027-04-09

    section DSM-DVE — Doğrulama, Analiz, Değerlendirme
    Erişim ve Model Kurulum Verisi DVE (7w)       :2026-07-20, 2026-09-04
    Modelin Oluşturulması ve Görüntülenmesi DVE (9w) :2026-09-07, 2026-11-06
    Çalışma Modeli Düzenleme ve Bulgular DVE (11w) :2026-11-09, 2027-01-22
    Sentetik Veri Kurulumu ve Takibi DVE (7w)     :2027-01-25, 2027-03-12
    Saha Verisi Seçimi ve Bağlama Durumu DVE (9w) :2027-03-15, 2027-05-14
    Simülasyon Senaryosu Kaydı DVE (13w)          :2027-05-17, 2027-08-13
    Raporlama ve Otomasyon DVE (8w)               :2027-08-16, 2027-10-08
    Yapısal Tasarım Doğrulaması DVE (11w)         :dve01, 2026-11-09, 2027-01-22
    Artım 3 Gösterimi (0d)                        :milestone, demo3, after dve01, 0d
    Davranışsal Simülasyon ve Analiz DVE (13w)    :dve02, 2027-05-17, 2027-08-13
    Artım 6 Gösterimi (0d)                        :milestone, demo6, after dve02, 0d
    Kurulum Uygunluk Değerlendirmesi DVE (8w)     :dve03, 2027-08-16, 2027-10-08
    Artım 7 Gösterimi (0d)                        :milestone, demo7, after dve03, 0d

    section Sağlamlaştırma ve Kabul
    Entegrasyon Sağlamlaştırma ve Kapasite (16w)  :hard, 2027-10-11, 2028-01-28
    Artım 8 Gösterimi (0d)                        :milestone, demo8, after hard, 0d
    Pilot İşletim, Eğitim ve Dokümantasyon (14w)  :pilot, 2028-01-31, 2028-05-05
    Artım 9 Gösterimi (0d)                        :milestone, demo9, after pilot, 0d
    Kabul ve Üretime Devir (8w)                   :accept, 2028-05-08, 2028-06-30
    Artım 10 Gösterimi (0d)                       :milestone, demo10, after accept, 0d
```

---

## 4. Proje Yapısı

SRS'nin her bileşeni, bileşen kısaltmasıyla adlandırılan ve kendi çevrimdışı wheelhouse'una
sahip bir Python dağıtım paketidir. Altısı da aynı yerleşimi izler ve DSM kullanıcı arayüzü
`dve/` içinde yer alır.

```text
dsm/
├── README.md
├── docs/                  alana göre proje dokümantasyonu
│   ├── requirements/      gereksinim mutabakatı
│   ├── plan/              geliştirme planı, iş listesi
│   ├── design/decisions/  mimari karar kayıtları
│   ├── research/          kararları besleyen çalışmalar
│   └── test/              test planları ve kanıtlar
├── mdg/                   DSM-MDG: Model Veri Üretici
├── scg/                   DSM-SCG: Senaryo Üretici
├── fdm/                   DSM-FDM: Saha Verisi Yöneticisi
├── adm/                   DSM-ADM: Analitik Veri Yöneticisi
├── smm/                   DSM-SMM: Sistem Modeli Yöneticisi
├── dve/                   DSM-DVE: API, üretim çalıştırmaları ve DSM kullanıcı arayüzü
└── dev/                   geliştirme veri kaynakları ve çevrimdışı paketleme betiği
```

Bu, CSCI'nin hedef yerleşimidir: yapı burada belirlenir ve her dağıtım paketi, ona ilk
ihtiyaç duyan artım tarafından aşağıdaki biçimde oluşturulur.

Her bileşen dağıtım paketi aynı biçime sahiptir:

```text
<component>/
├── setup.py
├── wheelhouse/            üretilen çevrimdışı wheel'ler, sürüm kontrolünde değil
├── src/<component>/
│   ├── domain/  ports/  services/  adapters/
│   ├── __init__.py        genel cephe (façade) ve çalışma zamanı bağlantıları
│   ├── config.py          paketlenmiş varsayılanlar; sunucu geçersiz kılmaları ADR-0002 R5 uyarınca
│   └── <component>.ini    paketlenmiş varsayılanlar, ör. dve.ini
└── tests/                 src/ yapısını yansıtır; yer tutucu adaptörler için tests/fakes/
```

Bir bileşenin içinde `domain/` varlıkları ve değer nesnelerini, `ports/` her dış etkileşime
erişilen soyut arayüzleri, `services/` yalnızca bu arayüzlere bağımlı kullanım senaryolarını
ve `adapters/` gerçekleştirimleri barındırır; `config.py`, `<component>.ini` dosyasını
yükler. Bugün yalnızca paketlenmiş dosyayı okur; sunucunun geçersiz kılma dosyalarının bunun
üzerine katmanlanması ADR-0002 R5'in hedefidir. `dve/`, API ve `dsm` komutu için
`api.py` ve `__main__.py` dosyalarını, kullanıcı arayüzü için ise `templates/` ve
`static/` dizinlerini ekler.

**Tablo 4. Proje Dizin Eşlemesi**

| Dizin | Bileşen | Kapsanan gereksinimler |
|---|---|---|
| `mdg/` | DSM-MDG Model Veri Üretici | req 1–20 |
| `scg/` | DSM-SCG Senaryo Üretici | req 1–7 |
| `fdm/` | DSM-FDM Saha Verisi Yöneticisi | req 1–6 |
| `adm/` | DSM-ADM Analitik Veri Yöneticisi | req 1–6 |
| `smm/` | DSM-SMM Sistem Modeli Yöneticisi | req 1–20 |
| `dve/` | DSM-DVE Tasarım Doğrulama Motoru, kullanıcının ve otomasyon istemcisinin üzerinden çalıştığı arayüz dahil | req 1–54 |
| `dev/` | Geliştirme veri kaynakları ve çevrimdışı paketleme | — |
| `docs/` | Proje dokümantasyonu, alan başına bir dizin | — |

Çevrimdışı teslim `dev/bundle.sh` ile üretilir: bu betik her bileşenin `wheelhouse/`
dizinini hedef platformun wheel'leriyle doldurur ve deponun bir tarball arşivini yazar.
Bir dağıtım paketi, oluşturulduğunda pakete (bundle) katılır.

---

## 5. Teknoloji Yığını

Her teknoloji seçimi için bir satır; **Karşıladığı**, seçimin yanıt verdiği gereksinimleri belirtir. Bu tablo
seçimi kaydeder, mekaniğini değil: bir seçimin nasıl teslim edildiği, yapılandırıldığı ve çalıştırıldığı ilgili
ADR'ye aittir.

**Tablo 5. Teknoloji Yığını**

| Alan | Seçim | Karşıladığı |
|---|---|---|
| **Çalışma zamanı ve paketleme** | | |
| Dil ve çalışma zamanı | CPython | — |
| Çevrimdışı teslim | `dev/bundle.sh`: bileşen başına wheelhouse ve bir depo tarball'ı; paket dizini olmadan pip ile kurulur | — |
| Konfigürasyon | bileşen başına paketlenmiş `.ini` varsayılanları | DSM-MDG req 4–5, 16 |
| Geliştirme veri kaynakları | Docker Compose MySQL ve Gitea, yalnızca geliştirici makinelerinde | DSM-MDG req 2.1, 2.2 |
| **Arayüz** | | |
| Web çatısı | Flask | DSM-DVE req 1–17, 42–50 |
| İstek sahteciliği (CSRF) koruması | Flask-WTF | DSM-DVE req 3 |
| Komut satırı | `dsm` konsol betiği; bugün yalnızca sunucuyu başlatır | DSM-DVE req 50, 54 |
| Görselleştirme | AntV G6 | DSM-DVE req 43–47 |
| 3B gemi görünümü | Three.js | — |
| **Dış kaynaklar** | | |
| Konfigürasyon yönetimi veritabanı | PyMySQL | DSM-MDG req 7–10, 13 |
| Kaynak kod deposu | HTTPS üzerinden `git`; ilk adreste depo bulunmadığında veya adrese erişilemediğinde denenen isteğe bağlı bir yedek adresle | DSM-MDG req 14–17 |
| Kaynak yeniden üretimi | ayrıştırmadan önce her birimde `gmake regenerate_code`; isteğe bağlı, varsayılan olarak kapalı | DSM-MDG req 14, 20 |
| Ağ topolojisi verisi | PyYAML; bağımlılık olarak tanımlı, henüz kullanılmıyor (yer tutucu ayrıştırıcı) | DSM-MDG req 3 |
| Dizin hizmeti | LDAP; henüz bağlı değil (sabit bir kullanıcı kümesi) | DSM-DVE req 3 |
| **Dosyalar ve depolama** | | |
| Model Kurulum Verisi | bileşen çalışma alanı altındaki JSON dosyaları | DSM-MDG req 20; DSM-DVE req 5 |
| **Test** | | |
| Testler | bileşen başına pytest | — |

Sürümler burada izlenmez: her bileşenin `setup.py` dosyası doğrudan bağımlılıklarını sabitler ve
`dev/bundle.sh` wheel'leri o bileşenin `wheelhouse/` dizininde toplar. Dolaylı bağımlılıkların
sürümleri paketleme anında çözülür; ADR-0002 R3'ün hash ile sabitlenmiş kilit dosyası henüz yazılmamaktadır.

Kritik tasarım aşamasında kararlaştırılan maddeler Artım 10'un Tasarım paragrafında
listelenir; §2, her birinin kararlaştırıldığı artımı belirtir.

---

## 6. İlerleme Durumu

Her SRS gereksinimi, mevcut kodun yaptığına göre bir kez sayılır: tam olarak karşılanıyorsa **Karşılandı**,
bir kısmı uygulanmışsa **Kısmi**, aksi hâlde **Uygulanmadı**. Her kısmi gereksinimin hâlâ
eksik olan yönü, ilgili artımın kabul kriterlerinde belirtilir (§2).
Kasıtlı bir yer tutucu adaptörden ([İş Listesi §1](BACKLOG.tr.md)) gelen içerik karşılanmış
sayılır; `DSM-DVE req 3`'ün LDAP dizin hizmeti, böyle bir adaptör nedeniyle açık tutulan
tek gereksinimdir. Bir bileşen, üzerinde çalışma başlayana kadar `Planned`, tüm
gereksinimleri karşılanana kadar `In progress`, ardından `Complete` durumundadır.

**Tablo 6. Bileşen İlerleme Durumu (2026-12-24)**

| Bileşen | Artımlar | Gereksinimler | Karşılandı | Kısmi | Uygulanmadı | Durum |
|---|---|---|---|---|---|---|
| DSM-MDG Model Veri Üretici | 1 | 20 | 11 (req 1, 6–12, 14, 16, 19) | 8 (req 2–4, 13, 15, 17–18, 20) | 1 (req 5) | Devam Ediyor |
| DSM-SCG Senaryo Üretici | 4 | 7 | 0 | 0 | 7 (req 1–7) | Planlandı |
| DSM-FDM Saha Verisi Yöneticisi | 5 | 6 | 0 | 0 | 6 (req 1–6) | Planlandı |
| DSM-ADM Analitik Veri Yöneticisi | 4, 5 | 6 | 0 | 0 | 6 (req 1–6) | Planlandı |
| DSM-SMM Sistem Modeli Yöneticisi | 2, 5 | 20 | 0 | 0 | 20 (req 1–20) | Planlandı |
| DSM-DVE Tasarım Doğrulama Motoru | 1–7 | 54 | 4 (req 4–6, 8) | 6 (req 1–3, 7, 43, 50) | 44 (req 9–42, 44–49, 51–54) | Devam Ediyor |
| **TOPLAM** | | **113** | **15 (%13)** | **14 (%12)** | **84 (%74)** | |

Bir gereksinimi tamamen veya kısmen karşılayan değişiklik, bu tabloyu ilgili kabul
kriterinin durum satırıyla birlikte günceller.
