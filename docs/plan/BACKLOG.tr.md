🇬🇧 [English](BACKLOG.md)

# Geliştirme İş Listesi

**Tanım:** İş listesi (backlog), Dijital Sistem Modeli (DSM) Bilgisayar Yazılım
Konfigürasyon Birimi (CSCI) geliştirmesini sürümlere, epiklere ve kullanıcı hikâyelerine böler ve
her hikâyenin teslim durumunu kaydeder.

**Kapsam:** Bu iş listesi, iş kalemlerini gereksinim mutabakatından,
[SRS.tr.md](../requirements/SRS.tr.md), geliştirme planından, [SDP.tr.md](SDP.tr.md), ve karar
planından, [ADR Yol Haritası](../design/decisions/roadmap.tr.md), türetir:

* **§1, Kurallar.** Katmanlar, tanımlayıcılar, roller, büyüklükler, durum değerleri ve tamamlanma tanımı.
* **§2, Teslimat Kalemi Kaydı.** Epiklerin üzerine kurulduğu SDP iş kırılımının yaprakları.
* **§3, Karar Kulvarı.** Her sürümün kabul edilmiş görmesi gereken ADR'ler ve her birinin karara bağlanacağı tarih.
* **§4, Sürümler, Epikler, Hikâyeler.** Her SDP artımı için bir sürüm, epikleri ve hikâyeleriyle birlikte.
* **§5, Gereksinim Kapsamı.** Her SRS gereksiniminin, onu teslim eden sürüme eşlenmesi.
* **§6, Durum.** Her sürümün bulunduğu nokta ve açık kalan işler.
* **§7, Bu İş Listesinin Güncel Tutulması.** Bu dokümanın nasıl güncel tutulduğu.

**Atıf:** Gereksinimlere SRS'teki numaralarıyla atıf yapılır: `DSM-MDG req 4`; bir gereksinimin
bir maddesine `DSM-MDG req 2.1` biçiminde atıf yapılır ve numaralandırma her SRS bölümünde 1'den yeniden başlar.

---

## 1. Kurallar

**Tablo 1. İş Listesi Katmanları**

| Katman | Karşılığı | Kimlik şeması |
|---|---|---|
| Sürüm | Bir SDP artımı ([SDP §2](SDP.tr.md#2-artımlı-geliştirme-planı)); aynı ad ve tarihler ([SDP §3](SDP.tr.md#3-geliştirme-takvimi)) | `R0…R10` = Artım 0…10 |
| Epik | §2'deki bir teslimat kalemi, §3'teki bir karar kapısı ya da izlenebilirliği olmayan bir temel veya kapanış kapsamı | `E<release>.<n>` |
| Kullanıcı Hikâyesi | Aynı bileşen ve arayüze ait bir ila beş gereksinim | `S<epic>-<nn>` |

* **Roller:** `Operator` (DSM kullanıcı arayüzünün kullanıcısı), `Automation Client` (bir derleme
  otomasyon aracı veya komut satırı, ör. Jenkins), `Platform Team`, `CDR Board` (ADR'leri kabul
  eden karar vericiler), `QA`.
* **Büyüklük:** S ≤ 2 gün, M ≤ 4 gün, L ≤ 8 gün.
* **Durum:** `Planned` (sürümü başlamamıştır), `Not started` (sürümü devam etmektedir ve
  hikâye üzerinde henüz çalışma yoktur), `Partial` (kısmen uygulanmıştır; not neyin eksik olduğunu
  belirtir), `Done` (hikâyenin gereksinimleri mevcut kod üzerinde karşılanmaktadır),
  `In progress` (karar hikâyeleri: ADR `Proposed` durumundadır).
* **Yer tutucu adaptör:** canlı bir harici kaynak yerine geliştirme tohum verisinden (seed) yanıt veren
  bir Artım 1 adaptörü ile model çizgesinin ürettiği özniteliklerdir: bir
  uygulamanın `priority` ve `hotstandby`, bir konunun `frequency` ve `criticality` öznitelikleri. Yerini tuttuğu
  maddeler ADR-0005'i beklerken amaçlanan uygulama budur; bu nedenle hiçbir hikâyeyi veya gereksinimi
  açık tutmaz; hikâye notu onu bir eksiklik olarak değil, yer tutucu olarak adlandırır. `DSM-DVE req 3`
  kapsamındaki LDAP dizin hizmeti tek istisnadır: SRS, kapsamı belirlenmiş yetkilendirmelere sahip
  tanımlı bir dizin hizmeti istediğinden, bu hizmetin sabit kullanıcı kümesi bir yer tutucu değil,
  açık bir eksikliktir.
* **Edinim kapsamı:** DSM-MDG'nin kaynak kod deposundan edindiği birimler, sistem deposunun
  düğümlere atadığı birimlerdir; bir kütüphane Model Kurulum Verisine onu kullanan uygulamalar
  aracılığıyla girer; dolayısıyla kendi deposu olmayan bir kütüphane `DSM-MDG req 13` açısından
  bir eksiklik değildir.
* **Sahiplik:** her SRS gereksiniminin sahibi tam olarak bir hikâyedir. SDP'nin iki artıma
  yayarak teslim ettiği iki gereksinim parçalarına göre bölünür ve her iki parça da yerinde
  adlandırılır: `DSM-DVE req 10` (req 10.2 R4'te, req 10.1 R5'te) ve
  `DSM-ADM req 4` (sentetik yol R4'te, saha yolu R5'te).
* **Tamamlanma tanımı:** bir sürüm, artımının SDP kabul kriterleri sağlandığında tamamlanmış
  sayılır: listelenen gereksinimler karşılanmış, Tasarım paragrafının ertelediği SRS maddeleri
  karara bağlanmış veya kaydedilmiş bir gerekçeyle devredilmiş, Test kalemleri gösterilmiş ve
  Demosu temiz kurulmuş bir sistemde uçtan uca çalışmış olmalıdır.

---

## 2. Teslimat Kalemi Kaydı

On yedi teslimat kalemi, [SDP §1](SDP.tr.md#1-i̇ş-kırılım-yapısı) iş kırılımının
yapraklarıdır ve atıf amacıyla burada numaralandırılmıştır.

**Tablo 2. Teslimat Kalemi Kaydı**

| Kimlik | Bileşen | Teslimat Kalemi | Gereksinimler | Sürüm |
|---|---|---|---|---|
| D-01 | DSM-MDG | Model Veri Üretici | req 1–19 | R1 |
| D-02 | DSM-SCG | Senaryo Üretici | req 1–7 | R4 |
| D-03 | DSM-FDM | Saha Verisi Yöneticisi | req 1–6 | R5 |
| D-04 | DSM-ADM | Sentetik Yol Veri Hazırlama | req 1, 3–4, 6 | R4 |
| D-05 | DSM-ADM | Saha Yolu Veri Hazırlama | req 2, 5; req 4'ü kapatır | R5 |
| D-06 | DSM-SMM | Yapısal Model Oluşturma | req 1–9, 15–20 | R2 |
| D-07 | DSM-SMM | Analitik Veri Bağlama | req 10–14 | R5 |
| D-08 | DSM-DVE | Erişim ve Model Kurulum Verisi işlemleri | req 1–8 | R1 |
| D-09 | DSM-DVE | Modelin Oluşturulması ve Görüntülenmesi | req 9, 43 | R2 |
| D-10 | DSM-DVE | Çalışma Modeli Düzenleme ve Bulgular | req 17, 42, 44–47 | R3 |
| D-11 | DSM-DVE | Sentetik Veri Kurulumu ve Takibi | req 10.2, 12–14 | R4 |
| D-12 | DSM-DVE | Saha Verisi Seçimi ve Bağlama Durumu | req 10.1, 11, 16 | R5 |
| D-13 | DSM-DVE | Simülasyon Senaryosu Kaydı | req 48 | R6 |
| D-14 | DSM-DVE | Raporlama ve Otomasyon | req 49–50 | R7 |
| D-15 | DSM-DVE | Yapısal Tasarım Doğrulaması | req 15, 18–30 | R3 |
| D-16 | DSM-DVE | Davranışsal Simülasyon ve Analiz | req 31–41 | R6 |
| D-17 | DSM-DVE | Kurulum Uygunluk Değerlendirmesi | req 51–54 | R7 |

---

## 3. Karar Kulvarı

Her ADR, Eylül 2026 ile Aralık 2027 arasındaki kendi karar tarihine kadar kabul edilir
([ADR Yol Haritası §3](../design/decisions/roadmap.tr.md#3-karar-takvimi)); onu kullanan artım
o tarihe kadar geçici tasarım üzerinde çalışır. İş listesi, ADR'nin kabul edilmesi işini o
artımdan önceki sürümün bir karar kapısı epiğine yerleştirir; doğrudan Artım 0 tarafından
kullanılan ADR-0001 ve ADR-0002 R0'da yer alır. Her ADR'nin güncel durumu
[ADR Yol Haritası Tablo 1](../design/decisions/roadmap.tr.md#2-adr-kataloğu)'de, her birinin
karara bağladığı ertelenmiş maddeler ise
[ADR Yol Haritası §4](../design/decisions/roadmap.tr.md#4-kritik-tasarım-aşaması-kaydı)'te tutulur.

**Tablo 3. Karar Kapıları**

| Kapı epiği | Kabul edilecek ADR'ler | Karar tarihi | Karara bağladıkları |
|---|---|---|---|
| E0.2 | ADR-0001, ADR-0002 | 2026-09-07 (Artım 0) | — |
| E0.2 | ADR-0003, ADR-0004, ADR-0005, ADR-0006 | 2026-12-07 (Artım 1) | DSM-MDG req 3.1, 15; DSM-SMM req 19 |
| E1.3 | ADR-0007 | 2027-03-01 (Artım 2) | — |
| E2.3 | ADR-0008 ve sekiz kural ailesi | 2027-06-01 (Artım 3) | DSM-DVE req 20, 22–26, 30, 42 |
| E3.3 | ADR-0009, ADR-0010 | 2027-09-01 (Artım 4) | DSM-ADM req 4; DSM-FDM req 6; DSM-SCG req 2 |
| E6.5 | ADR-0011 | 2027-12-01 (Artım 7) | DSM-DVE req 49, 52 |
| E10.1 | kayıttaki her madde karara bağlanmış veya devredilmiş | Artım 10 | kaydın tamamı |

R4 ve R5 hiçbir kapı içermez: Artım 5 veya 6 tarafından kullanılan bir ADR yoktur.

---

## 4. Sürümler, Epikler, Hikâyeler

### R0: Proje İskelesi (2026-07-06 → 2026-07-17, 2w)

**Demo:** temiz bir checkout çevrimdışı olarak kurulur, testleri çalışır ve geliştirme veri
kaynakları seçilen bir proje, platform ve sistem sürümünü sunar.

| Epik | Kapsam | İzlenebilirlik |
|---|---|---|
| E0.1 Temel | Depo iskelesi ve geliştirme veri kaynakları | — |
| E0.2 Karar kapısı | ADR-0001, 0002 (R0 için); ADR-0003–0006 (R1 için) | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S0.1-01 | Bir geliştirici olarak, SDP §4'teki depo yerleşiminin belirlenmesini ve ADR-0001 R1'deki dört katmanlı yapının mevcut dağıtımlarda kurulmasını isterim; böylece sonraki her hikâye sabit bir yere yerleşir ve kalan her dağıtım, ona ilk ihtiyaç duyan artım tarafından oluşturulur | — | M | Tamamlandı |
| S0.1-02 | Platform ekibi olarak, bileşenlerin eriştiği harici kaynak türleri için geliştirme veri kaynakları isterim; DSM-MDG req 2'deki her ek kaynak, ona ilk ihtiyaç duyan hikâye tarafından eklenir | — | M | Tamamlandı |
| S0.1-03 | QA olarak, bileşen başına bir pytest paketi ve `dev/bundle.sh` çevrimdışı paketini (ADR-0002) isterim | — | S | Tamamlandı |
| S0.1-04 | Bir bakımcı olarak, doküman setinin (SRS, SDP, ADR yol haritası, iş listesi) SDP takvimi temel çizgiye alınmış olarak yerinde olmasını isterim | — | S | Tamamlandı |
| S0.2-01 | CDR kurulu olarak, ADR-0001 ve ADR-0002'yi kabul ederim | — | M | Tamamlandı |
| S0.2-02 | CDR kurulu olarak, ADR-0003, ADR-0004, ADR-0005 ve ADR-0006'yı kabul ederim | — | L | Başlanmadı |

### R1: Model Kurulum Verisi Üretimi (2026-07-20 → 2026-09-04, 7w), DSM-MDG'yi kapatır

**Demo:** bir operatör oturum açar, geçerli sürüm işaretlenmiş olarak bir proje, platform ve
sistem sürümü seçer, dört harici kaynağın tamamına bağlanır, Model Kurulum Verisi üretimini
başlatıp takip eder, her kaynağın erişilebilirliğini ve her hatayı görür ve seçilen proje,
platform ve sistem sürümüne ait bir Model Kurulum Verisi dosyası elde eder.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E1.1 Model Veri Üretici | D-01 | DSM-MDG req 1–19 |
| E1.2 Erişim ve Model Kurulum Verisi işlemleri | D-08 | DSM-DVE req 1–8 |
| E1.3 Karar kapısı: ADR-0007 (R2 için) | — | — |
| E1.4 ADR uyumu | ADR-0001 ve ADR-0002'nin kodun henüz uymadığı kuralları | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S1.1-01 | Bir operatör olarak, her veri kaynağının türünü, adını, erişim yöntemini, bağlantı adresini ve bağlanmak için gereken kullanıcı bilgilerini tanımlar ve kaydederim | DSM-MDG req 4 | M | Kısmi: kaynak konfigürasyonu oturum bazında tutulmakta, kaydedilmemektedir; kaynak adı ve erişim yöntemi `dve.ini` dosyasından gelmektedir |
| S1.1-02 | Bir operatör olarak, projeleri, platformları ve sistem sürümlerini geçerli sürüm işaretlenmiş olarak konfigürasyon yönetimi veritabanından elde ederim; eksik, erişilemeyen veya hatalı biçimli bir yanıt, edinimi hata durumuyla işaretler | DSM-MDG req 2.1, 5–9, 12 | L | Kısmi: sistem hiyerarşisi verisi olmayan bir birim hata durumuyla işaretlenmemektedir |
| S1.1-03 | Bir operatör olarak, kaynak kodu, kurulum betiklerini ve konfigürasyon dosyalarını kaynak kod deposundan her dosyanın adı, yolu, paketi/sürümü ve güncellenme zamanıyla birlikte elde ederim; eksik bir zorunlu dosya için "eksik veri" durumu verilir ve erişim, yetkilendirme veya bütünlük hataları gösterilir ve kaydedilir | DSM-MDG req 2.2, 13–16 | L | Kısmi: yalnızca zorunlu dosyalar, edinim zamanını taşıyan bir dosya kaydı almakta, hatalı biçimli bir manifest veya çalışmayı durduran bir hata bir dosyaya kaydedilmemektedir |
| S1.1-04 | Bir operatör olarak, Sistem Yazılım Birimleri Paket Deposuna erişirim ve buradan elde edilen veri kontrollü ve izlenebilir biçimde yönetilir | DSM-MDG req 2.3 | M | Başlanmadı |
| S1.1-05 | Bir operatör olarak, ağ topolojisini Sistem Ağ Topolojisi Veri Kaynağından otomatik olarak veya parametrelerini elle girerek elde ederim | DSM-MDG req 2.4, 3 | M | Kısmi: elle giriş yoktur; otomatik yol, Ansible deposunu bilinçli olarak kullanılan yer tutucu ayrıştırıcı (ADR-0005) aracılığıyla okumaktadır |
| S1.1-06 | Bir operatör olarak, seçilen proje, platform ve sistem sürümünün Yazılım Birimi Sürüm Envanterini kaydeder ve değerlendirilmekte olan aday sürümle güncellerim | DSM-MDG req 10–11 | M | Tamamlandı |
| S1.1-07 | Sistem olarak, her hatayı hata nedeni, kaynak adı, kaynak türü, ilişkili proje ve platform ve hata zamanıyla kaydeder, denetimlerden geçen kaynak verisini bir Model Kurulum Verisi dosyası olarak saklarım | DSM-MDG req 1, 18–19 | L | Kısmi: zorunlu alan denetiminden geçemeyen kaynak veri hata olarak kaydedilmekte, ancak yine de dosyaya yazılmaktadır (req 19) |
| S1.1-08 | Sistem olarak, edinilmiş veya elle girilmiş tüm kaynak verilerinde zorunlu alanların bulunduğunu denetlerim | DSM-MDG req 17 | L | Kısmi: denetim yalnızca beş kayıt türünü kapsamaktadır |
| S1.2-01 | Bir operatör olarak, LDAP dizin hizmeti üzerinden oturum açar ve MDG, SCG, ADM ve SMM ile etkileşen bir kullanıcı arayüzü aracılığıyla yalnızca yetkilerimin izin verdiği yerlere erişirim | DSM-DVE req 1–3 | M | Kısmi: dizin hizmeti sabit bir kullanıcı kümesidir, roller uygulanmamaktadır ve etkileşilecek bileşen olarak yalnızca MDG mevcuttur |
| S1.2-02 | Bir operatör olarak, proje, platform ve sistem sürümü seçer ve geçerli sürümü ayırt edici biçimde görürüm | DSM-DVE req 4 | S | Tamamlandı |
| S1.2-03 | Bir operatör olarak, seçilen proje, platform ve sistem sürümüne ait Model Kurulum Verisi dosyalarını listeler ve kullanılacak olanı seçerim | DSM-DVE req 5 | S | Tamamlandı |
| S1.2-04 | Bir operatör olarak, Model Kurulum Verisi üretimini başlatır ve devam ediyor, başarılı veya başarısız olarak takip ederim | DSM-DVE req 6 | M | Tamamlandı |
| S1.2-05 | Bir operatör olarak, kullanımdaki her veri kaynağının erişilebilirlik durumunu sürekli ve izlenebilir biçimde görürüm | DSM-DVE req 7 | M | Kısmi: erişilebilirlik yalnızca bir kaynak bağlandığında denetlenmektedir |
| S1.2-06 | Bir operatör olarak, üretimin eksik veri, erişim, yetkilendirme, biçim ve bütünlük hatalarını görürüm | DSM-DVE req 8 | S | Tamamlandı |
| S1.3-01 | CDR kurulu olarak, ADR-0007'yi (sistem modeli: çizge şeması, çizge deposu ve çalışma modelleri) kabul ederim | — | M | Başlanmadı |
| S1.4-01 | Bir bakım sorumlusu olarak, mevcut bileşenleri kabul edilmiş ADR'lerle uyumlu hâle getiririm: hash ile sabitlenmiş kilit dosyası (ADR-0002 R3), katmanlı konfigürasyonla `$DSM_HOME` (R4–R5), başlangıç denetimiyle tek bir paylaşılan çalışma alanı kökü (R6; bugün varsayılan olarak `mdg` paket dizinindedir), çalıştırma başına günlük (R8), Model Kurulum Verisi dosyasının içinde üretici, üreten çalıştırma ve sözleşme sürümü (ADR-0001 R4), DVE servislerinin MDG'ye bir port üzerinden erişmesi (ADR-0001 R1) ve MDG'nin iç yapısını içe aktarmayan, MDG'nin kurulu olmasını da gerektirmeyen bir DVE test takımı (ADR-0001 R2, R8) | — | L | Başlanmadı |

*DSM-DVE req 2'nin sahibi S1.2-01'dir; ancak tam olarak yalnızca SMM (R2) ile SCG ve ADM
(R4) mevcut olduğunda sınanır.*

### R2: Temel Sistem Modeli Oluşturma (2026-09-07 → 2026-11-06, 9w)

**Demo:** bir operatör, seçilen Model Kurulum Verisi dosyasından bir Temel Sistem Modeli
oluşturur, başarılı olduğunu görür, ardından arama, filtreleme, yakınlaştırma, kaydırma ve
öznitelik okuma işlemlerini yaparken ikinci bir oturum aynı model üzerinde kesintisiz çalışır.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E2.1 Yapısal Model Oluşturma | D-06 | DSM-SMM req 1–9, 15–20 |
| E2.2 Modelin Oluşturulması ve Görüntülenmesi | D-09 | DSM-DVE req 9, 43 |
| E2.3 Karar kapısı: ADR-0008 ve kural aileleri (R3 için) | — | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S2.1-01 | Sistem olarak, Model Kurulum Verisini kabul eder ve oluşturmadan önce biçimini, şemasını, bütünlüğünü ve zorunlu alanlarını denetlerim | DSM-SMM req 1–3 | M | Planlandı |
| S2.1-02 | Sistem olarak, denetlenmiş veriyi proje, platform ve sistem sürümüne bağlı, düğüm-ilişki yapısında bir Temel Sistem Modeline dönüştürürüm | DSM-SMM req 4–5 | L | Planlandı |
| S2.1-03 | Sistem olarak, System, Software Segment, CSCI, CSC, CSU ve Role düğümlerini temsil ederim | DSM-SMM req 6.1–6.6 | M | Planlandı |
| S2.1-04 | Sistem olarak, Topic, Message, Operator Console ve Processor Unit, Network, Middleware Service ve Communication Technology Service düğümlerini temsil ederim | DSM-SMM req 6.7–6.12 | M | Planlandı |
| S2.1-05 | Sistem olarak, üzerinde çalışma, hizmet kullanma, yayınlama, tüketme, bağımlılık ve rol atama ilişkilerini temsil ederim | DSM-SMM req 7.1–7.6 | M | Planlandı |
| S2.1-06 | Sistem olarak, işlemci çekirdeği tahsisini, işletim sistemi ayarlarını ve çalışma zamanı ortamı konfigürasyonunu sorgulanabilir öznitelikler olarak sunarım | DSM-SMM req 8 | M | Planlandı |
| S2.1-07 | Bir operatör olarak, eksik varlık ve geçersiz ilişki hatalarının raporlanmasını ve modelin dosyasının, oluşturulma zamanının, proje, platform ve sistem sürümünün ve model durumunun kaydedilmesini sağlarım | DSM-SMM req 9, 15 | S | Planlandı |
| S2.1-08 | DVE olarak, modelin düğümlerine, ilişkilerine ve bağlı verisine SMM'nin salt okunur portu üzerinden erişirim | DSM-SMM req 16–17 | L | Planlandı |
| S2.1-09 | Sistem olarak, birden çok oturumun eşzamanlı okuma/yazması altında model bütünlüğünü ve sorgu tutarlılığını korurum | DSM-SMM req 18 | L | Planlandı |
| S2.1-10 | Hat (pipeline) olarak, hat, analiz ve simülasyon işlemlerini eşzamanlı ve bağımsız olarak yürütür ve her kurulum uygunluk değerlendirmesi için aday sürümlerle oluşturulmuş ayrı bir model elde ederim | DSM-SMM req 19–20 | L | Planlandı |
| S2.2-01 | Bir operatör olarak, seçilen Model Kurulum Verisinden model oluşturmayı başlatır ve başarılı veya başarısız olduğunu görürüm | DSM-DVE req 9 | S | Planlandı |
| S2.2-02 | Bir operatör olarak, varlıkları ve ilişkileri arar; tür, proje, platform, sistem sürümü veya yazılım birimine göre filtreler; yakınlaştırır, kaydırır, seçer ve öznitelikleri okurum | DSM-DVE req 43 | L | Kısmi: gezinme işlemleri Model Kurulum Verisi dosyası üzerinde mevcuttur; Temel Sistem Modeli ile proje, platform, sistem sürümü ve yazılım birimi filtreleri eksiktir |
| S2.3-01 | CDR kurulu olarak, ADR-0008'i (doğrulama kuralları ve bulgular) kabul ederim | — | M | Planlandı |
| S2.3-02 | CDR kurulu olarak, ADR-0008'in QoS, iletişim, yük dengeleme, CPU tahsisi, işletim sistemi ayarları, bellek, mimari ve sınıflandırma kural ailelerini onaylarım | — | L | Planlandı |

### R3: Yapısal Tasarım Doğrulaması (2026-11-09 → 2027-01-22, 11w)

**Demo:** bir operatör bir çalışma modelini düzenler, onun üzerinde tasarım doğrulaması
çalıştırır ve her biri etkilenen varlığı ve kanıtını belirten, önem derecesine göre
sınıflandırılmış ve sıralanmış bulguları inceler.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E3.1 Yapısal Tasarım Doğrulaması | D-15 | DSM-DVE req 15, 18–30 |
| E3.2 Çalışma Modeli Düzenleme ve Bulgular | D-10 | DSM-DVE req 17, 42, 44–47 |
| E3.3 Karar kapısı: ADR-0009, ADR-0010 (R4 için) | — | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S3.1-01 | Sistem olarak, doğrulama ve analizi modelin düğümlerini ve ilişkilerini değiştirmeden yürütürüm | DSM-DVE req 15 | M | Planlandı |
| S3.1-02 | Bir mimar olarak, yapısal bağımlılıkları, iletişim bağlantılarını ve çalışma zamanı ortamı ilişkilerini Analitik Değerlendirme Verisi olmadan, yalnızca model üzerinde analiz ederim | DSM-DVE req 18–19 | M | Planlandı |
| S3.1-03 | Bir mimar olarak, Durability, Reliability, Lifespan ve Transport Priority konularındaki konu (topic) QoS uyumsuzluklarını tespit ederim (ADR-0008, QoS kural ailesi) | DSM-DVE req 20 | L | Planlandı |
| S3.1-04 | Bir mimar olarak, yayıncısı olmayan, tüketicisi olmayan veya aynı adla farklı içerik tanımlarına sahip konuları tespit ederim | DSM-DVE req 21 | M | Planlandı |
| S3.1-05 | Bir mimar olarak, harici sistemlerden ara katman yazılımına yönelik iletişimlerin kaynak, hedef, mesaj ve yön tutarlılığını doğrularım (ADR-0008, iletişim kural ailesi) | DSM-DVE req 22 | M | Planlandı |
| S3.1-06 | Bir mimar olarak, yük dengeleme, CPU tahsisi, işletim sistemi ayarları ve bellek tahsisi uyumsuzluklarını ve bunlardan kaynaklanan çekişme ve darboğazları tespit ederim (ADR-0008 kural aileleri) | DSM-DVE req 23–27 | L | Planlandı |
| S3.1-07 | Bir mimar olarak, döngüsel bağımlılıkları, kopuk veya eşleşmeyen ilişkileri ve mimari kural ihlallerini tespit ederim (ADR-0008, mimari kural ailesi) | DSM-DVE req 28–30 | M | Planlandı |
| S3.2-01 | Bir operatör olarak, bir çalışma modeline yapısal bütünlüğünü bozmadan düğüm ve ilişki ekler, kaldırır ve öznitelikleri günceller; o modeli doğrular ve analiz ederim | DSM-DVE req 17 | L | Planlandı |
| S3.2-02 | Sistem olarak, sonuçları uyumlu veya uyumsuz olarak sınıflandırırım (ADR-0008, sınıflandırma kural ailesi) | DSM-DVE req 42 | M | Planlandı |
| S3.2-03 | Bir operatör olarak, her bulgunun tanımlayıcısını, türünü, açıklamasını, etkilenen varlığını, kuralını, kanıtını ve önem derecesini görürüm | DSM-DVE req 44 | M | Planlandı |
| S3.2-04 | Bir operatör olarak, bir işleme ait ilişkili bulgular arasındaki neden-sonuç bağlantılarını görürüm | DSM-DVE req 45 | M | Planlandı |
| S3.2-05 | Bir operatör olarak, bulguları işlem türü, sonuç, bulgu türü, önem derecesi, proje, platform, sistem sürümü veya etkilenen düğüme göre sıralar ve filtrelerim | DSM-DVE req 46 | M | Planlandı |
| S3.2-06 | Sistem olarak, kesintiye uğrayan her doğrulama, analiz veya simülasyon işleminin nedenini, aşamasını ve zamanını kaydederim | DSM-DVE req 47 | S | Planlandı |
| S3.3-01 | CDR kurulu olarak, ADR-0009'u (Analitik Değerlendirme Verisi ve saha kayıtları) ve ADR-0010'u (simülasyon ve davranışsal analiz) kabul ederim | — | L | Planlandı |

### R4: Sentetik Veri Hattı (2027-01-25 → 2027-03-12, 7w), DSM-SCG'yi kapatır

**Demo:** bir operatör kaynak olarak sentetik veriyi seçer; kapsamı, türü, zaman aralığını,
yoğunluğu ve veri türlerini belirler; önce sentetik veri, ardından Analitik Değerlendirme
Verisi üretimini başlatıp takip eder ve verinin senaryosu ve girdileriyle ilişkilendirilerek kaydedildiğini görür.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E4.1 Senaryo Üretici | D-02 | DSM-SCG req 1–7 |
| E4.2 Sentetik Yol Veri Hazırlama | D-04 | DSM-ADM req 1, 3, 4 (sentetik yol), 6 |
| E4.3 Sentetik Veri Kurulumu ve Takibi | D-11 | DSM-DVE req 10.2, 12–14 |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S4.1-01 | Bir operatör olarak, senaryo kapsamını, türünü, zaman aralığını, veri yoğunluğunu ve veri türlerini belirlerim | DSM-SCG req 3 | M | Planlandı |
| S4.1-02 | Sistem olarak, saha kayıtları olmadan, konu/mesaj şemasına, alan adlandırmasına ve değer aralıklarına uygun sentetik veri üretirim | DSM-SCG req 1, 4 | L | Planlandı |
| S4.1-03 | Sistem olarak, sentetik veriyi senaryo adı, üretim zamanı, proje, platform ve sistem sürümüyle ve girdileriyle birlikte izlenebilir biçimde kaydederim | DSM-SCG req 5–6 | M | Planlandı |
| S4.1-04 | Sistem olarak, ADR-0010'un tanımladığı simülasyon süreçlerini beslerim | DSM-SCG req 2 | S | Planlandı |
| S4.1-05 | ADM olarak, sentetik veriyi SCG'nin depolama portu üzerinden bir yapıt (artefact) olarak alırım (ADR-0001) | DSM-SCG req 7 | M | Planlandı |
| S4.2-01 | ADM olarak, SCG tarafından üretilen sentetik veriyi elde ederim | DSM-ADM req 3 | M | Planlandı |
| S4.2-02 | Sistem olarak, sentetik veriden ADR-0009 biçiminde Analitik Değerlendirme Verisi üretir ve Temel Sistem Modeline iletirim | DSM-ADM req 1, 4 (sentetik yol) | L | Planlandı |
| S4.2-03 | Bir operatör olarak, sentetik girdide biçim, okunamayan veri ve eksik alan hatalarını alırım | DSM-ADM req 6 | S | Planlandı |
| S4.3-01 | Bir operatör olarak, Analitik Değerlendirme Verisi kaynağı olarak sentetik veriyi seçerim | DSM-DVE req 10.2 | S | Planlandı |
| S4.3-02 | Bir operatör olarak, senaryo girdilerini girerim | DSM-DVE req 12 | S | Planlandı |
| S4.3-03 | Bir operatör olarak, sentetik veri ve Analitik Değerlendirme Verisi üretimini başlatır, takip eder ve hatalarını görürüm | DSM-DVE req 13–14 | M | Planlandı |

### R5: Saha Verisi Hattı (2027-03-15 → 2027-05-14, 9w), DSM-FDM, DSM-ADM, DSM-SMM'yi kapatır

**Demo:** R4'ün sentetik kaynaklı verisi model değiştirilmeden bağlanır; ardından operatör
Sistem Saha Kayıtlarını yükleyip seçer ve saha kaynaklı verinin aynı bağlayıcı üzerinden,
kaynağı ve eşleşme durumuyla birlikte bağlandığını görür.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E5.1 Saha Verisi Yöneticisi | D-03 | DSM-FDM req 1–6 |
| E5.2 Saha Yolu Veri Hazırlama | D-05 | DSM-ADM req 2, 4 (saha yolu), 5 |
| E5.3 Analitik Veri Bağlama | D-07 | DSM-SMM req 10–14 |
| E5.4 Saha Verisi Seçimi ve Bağlama Durumu | D-12 | DSM-DVE req 10.1, 11, 16 |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S5.1-01 | Sistem olarak, Sistem Saha Kayıtlarını merkezi olarak depolar ve yönetirim | DSM-FDM req 1 | M | Planlandı |
| S5.1-02 | Bir operatör olarak, proje, platform ve sistem sürümüne bağlı telemetri ve sistem veri kayıtlarını yüklerim | DSM-FDM req 2 | M | Planlandı |
| S5.1-03 | Sistem olarak, her kaydın kaynağını, yüklenme zamanını ve proje, platform ve sistem sürümünü kaydederim | DSM-FDM req 3 | S | Planlandı |
| S5.1-04 | Bir operatör olarak, kayıtları proje, platform, sistem sürümü, kaynak veya yüklenme zamanına göre listeler, arar ve seçerim | DSM-FDM req 4 | M | Planlandı |
| S5.1-05 | Bir operatör olarak, yükleme sırasında biçim, bütünlük ve eksik alan hatalarını alırım | DSM-FDM req 5 | S | Planlandı |
| S5.1-06 | Platform ekibi olarak, ADR-0009'un karara bağladığı disk kapasitesinde depolama sağlarım | DSM-FDM req 6 | S | Planlandı |
| S5.2-01 | ADM olarak, Sistem Saha Kayıtlarını FDM'den elde eder ve bunlardan Analitik Değerlendirme Verisi üretirim | DSM-ADM req 2, 4 (saha yolu) | M | Planlandı |
| S5.2-02 | Bir operatör olarak, Sistem Saha Kayıtlarında biçim ve okunamayan veri hatalarını alırım | DSM-ADM req 5 | S | Planlandı |
| S5.3-01 | Sistem olarak, Analitik Değerlendirme Verisini kabul eder ve kayıt, telemetri ve sentetik verisini kendi proje, platform ve sistem sürümüne ait modelin eşleşen düğüm ve ilişkilerine bağlarım | DSM-SMM req 10–11 | L | Planlandı |
| S5.3-02 | Sistem olarak, bağlı verinin saha kayıtlarından mı yoksa sentetik veriden mi geldiği bilgisini korurum | DSM-SMM req 12 | S | Planlandı |
| S5.3-03 | Sistem olarak, düğüm ve ilişkileri değiştirmeden bağlar, modeli ve bağlı veriyi ayrılabilir tutarım | DSM-SMM req 13 | L | Planlandı |
| S5.3-04 | Bir operatör olarak, modelin Analitik Değerlendirme Verisinde karşılığı bulunamayan düğüm ve ilişki kayıtlarının raporlanmasını ve kaydedilmesini sağlarım | DSM-SMM req 14 | M | Planlandı |
| S5.4-01 | Bir operatör olarak, Analitik Değerlendirme Verisi kaynağı olarak Sistem Saha Kayıtlarını seçerim | DSM-DVE req 10.1 | S | Planlandı |
| S5.4-02 | Bir operatör olarak, kullanılacak kayıtları seçerim | DSM-DVE req 11 | S | Planlandı |
| S5.4-03 | Bir operatör olarak, bağlı verinin proje, platform ve sistem sürümünü ve düğüm ve ilişki bazında eşleşme durumunu görürüm | DSM-DVE req 16 | M | Planlandı |

### R6: Davranışsal Tasarım Analizi (2027-05-17 → 2027-08-13, 13w)

**Demo:** bir operatör, sentetik kaynaklı veri (akış, etkin olmayan bir düğüm, artan
yoğunluk, hata ve bant genişliği yayılımı) ve saha kaynaklı veri (sağlık, kullanım, hatalar,
gecikme ve mimari sapma (architectural drift)) üzerinde, özet göstergeler ve kaydedilen senaryo ile analiz çalıştırır.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E6.1 Sentetik kaynaklı analiz | D-16 | DSM-DVE req 31–36 |
| E6.2 Saha kaynaklı analiz | D-16 | DSM-DVE req 37–38, 40–41 |
| E6.3 Mimari sapma | D-16 | DSM-DVE req 39 |
| E6.4 Simülasyon Senaryosu Kaydı | D-13 | DSM-DVE req 48 |
| E6.5 Karar kapısı: ADR-0011 (R7 için) | — | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S6.1-01 | Bir analist olarak, sentetik kaynaklı Analitik Değerlendirme Verisi üzerinde analizler çalıştırırım | DSM-DVE req 31 | M | Planlandı |
| S6.1-02 | Bir analist olarak, mesaj akış yönünü, sayısını, hacmini ve sıklığını ve bir düğüm veya ilişkinin etkin olmaktan çıkmasının etkisini analiz ederim | DSM-DVE req 32–33 | L | Planlandı |
| S6.1-03 | Bir analist olarak, artan konu/mesaj yoğunluğu ve değişen yayınlama/tüketme davranışı için trafik analizi çalıştırırım | DSM-DVE req 34 | L | Planlandı |
| S6.1-04 | Bir analist olarak, hata, yük, kesinti ve bant genişliği yayılımını izlenen yolla birlikte etkilenen düğüm ve ilişkilere kadar izlerim | DSM-DVE req 35 | L | Planlandı |
| S6.1-05 | Bir analist olarak, en çok kaynak kullanan ve en çok mesajlaşan varlıkları bir simülasyonun özet göstergeleri olarak görürüm | DSM-DVE req 36 | M | Planlandı |
| S6.2-01 | Bir analist olarak, saha kaynaklı işletim ve sağlık durumunu ve işlemci, bellek, depolama ve ağ kullanımını analiz ederim | DSM-DVE req 37, 38.1–38.2 | L | Planlandı |
| S6.2-02 | Bir analist olarak, hata, uyarı, yeniden başlatma ve zaman aşımı bilgilerini analiz ederim | DSM-DVE req 38.3 | M | Planlandı |
| S6.2-03 | Bir analist olarak, mesaj akışını, gecikmeyi, kaybı, başarı oranlarını ve yayınlama/tüketme etkinliğini analiz ederim | DSM-DVE req 38.4–38.6 | L | Planlandı |
| S6.2-04 | Bir analist olarak, bağlı olay kayıtlarını analiz eder ve saha kaynaklı en yüksek kullanım özet göstergelerini görürüm | DSM-DVE req 40–41 | M | Planlandı |
| S6.3-01 | Bir analist olarak, Model Kurulum Verisinde bulunup çalışma zamanında gözlemlenmeyen, çalışma zamanında gözlemlenip Model Kurulum Verisinde bulunmayan veya ikisi arasında uyumsuz olan varlık ve ilişkileri tespit ederim | DSM-DVE req 39 | L | Planlandı |
| S6.4-01 | Sistem olarak, senaryo adını, girdileri, üretim zamanını, proje, platform ve sistem sürümünü simülasyon sonuçlarıyla birlikte kaydederim | DSM-DVE req 48 | M | Planlandı |
| S6.5-01 | CDR kurulu olarak, ADR-0011'i (kurulum uygunluk değerlendirmesi, raporlar ve otomasyon) kabul ederim | — | M | Planlandı |

### R7: Kurulum Uygunluk Değerlendirmesi (2027-08-16 → 2027-10-08, 8w), DSM-DVE'yi kapatır

**Demo:** bir otomasyon istemcisi bir veya daha fazla aday birim için bir değerlendirme
gönderir ve birim başına puanı, puan sınıfını, engelleyici bulguları ve kurulum kararını,
toplu sonuçla birlikte makine tarafından okunabilir biçimde ve ayrıntılı raporu alır.

| Epik | Teslimat Kalemi | İzlenebilirlik |
|---|---|---|
| E7.1 Kurulum Uygunluk Değerlendirmesi | D-17 | DSM-DVE req 51–54 |
| E7.2 Raporlama ve Otomasyon | D-14 | DSM-DVE req 49–50 |
| E7.3 Sürüm kapanışı | — | R1–R6 regresyonu |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S7.1-01 | Sistem olarak, her kontrol kuralını tanımlayıcı, başlık, önem derecesi, ağırlık, kabul kriteri ve engelleme durumuyla tutar, sonuçları ADR-0011'e göre puanlar ve sınıflandırırım | DSM-DVE req 52 | L | Planlandı |
| S7.1-02 | Sistem olarak, bir aday birimin yapısal ve mimari uygunluğunu değerlendiririm | DSM-DVE req 51.1 | M | Planlandı |
| S7.1-03 | Sistem olarak, arayüz, konu ve iletişim uygunluğunu değerlendiririm | DSM-DVE req 51.2 | M | Planlandı |
| S7.1-04 | Sistem olarak, bağımlılık ve entegrasyon uygunluğunu değerlendiririm | DSM-DVE req 51.3 | M | Planlandı |
| S7.1-05 | Sistem olarak, kaynak ve performans yeterliliğini değerlendiririm | DSM-DVE req 51.4 | M | Planlandı |
| S7.1-06 | Hat olarak, kritik veya engelleyici bir bulgu olduğunda, puan ne olursa olsun dağıtımı (deployment) durduran "uygun değil" kararı alırım | DSM-DVE req 53 | M | Planlandı |
| S7.1-07 | Bir otomasyon istemcisi olarak, birden çok birimi bağımsız işlem tanımlayıcılarıyla değerlendirir ve birim bazında ve toplu sonuçları makine tarafından işlenebilir bir biçimde alırım | DSM-DVE req 54 | L | Planlandı |
| S7.2-01 | Bir otomasyon istemcisi olarak, bir derleme aracından veya komut satırından analiz istekleri gönderir, durumlarını takip eder ve bunları eşzamanlı ve bağımsız olarak çalıştırırım | DSM-DVE req 50 | L | Kısmi: web API ve durum raporlamalı, eşzamanlı ve bağımsız çalışan işlemler Model Kurulum Verisi üretimi üzerinde mevcuttur; `dsm` komutu yalnızca sunucuyu başlatır; komut satırı istekleri, derleme aracı giriş noktası ve analiz istekleri eksiktir |
| S7.2-02 | Bir operatör olarak, özet veya ayrıntılı raporları req 49'daki her kalemle birlikte ADR-0011 biçiminde dışa aktarırım | DSM-DVE req 49 | L | Planlandı |
| S7.3-01 | QA olarak, altı bileşenin tamamını kapsayan tam yığın kabul demosunu çalıştırırım | — | L | Planlandı |

### R8: Entegrasyon Sağlamlaştırma ve Kapasite Doğrulama (2027-10-11 → 2028-01-28, 16w)

**Demo:** R1–R7'nin her yeteneği, tek bir sistem üzerinde, eşzamanlı çok oturumlu yük altında
uzun süre boyunca çalışır. Yeni gereksinim yoktur.

| Epik | Kapsam | İzlenebilirlik |
|---|---|---|
| E8.1 Entegrasyon sağlamlaştırma | SDP Artım 8 | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S8.1-01 | QA olarak, her artım gösterimini tek bir sistem üzerinde eşzamanlı oturumlar altında yeniden çalıştırırım | — | L | Planlandı |
| S8.1-02 | Platform ekibi olarak, DSM-SMM req 18–19'u karara bağlanan kullanıcı sayısında ve DSM-FDM req 6'yı karara bağlanan kapasitede yük altında doğrularım | — | L | Planlandı |
| S8.1-03 | Güvenlik sorumlusu olarak, DSM-DVE req 3'ü ve req 7'deki erişilebilirlik gösterimini, otomasyon giriş noktası dahil her giriş noktasında doğrularım | — | M | Planlandı |
| S8.1-04 | İşletim ekibi olarak, kesintiye uğrayan ve sürdürülen işlemleri DSM-DVE req 47'ye göre sağlamlaştırır ve planlanan uzunlukta kesintisiz bir çalıştırmayı tamamlayarak R9 için kalan kalemleri kaydederim | — | L | Planlandı |

### R9: Pilot İşletim, Eğitim ve Dokümantasyon (2028-01-31 → 2028-05-05, 14w)

**Demo:** pilot operatörler, ekipten destek almadan Model Kurulum Verisi üretiminden komut
satırı üzerinden yapılan bir kurulum uygunluk değerlendirmesine kadar ilerler. Yeni gereksinim yoktur.

| Epik | Kapsam | İzlenebilirlik |
|---|---|---|
| E9.1 Pilot ve yetkinlik kazandırma | SDP Artım 9 | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S9.1-01 | Bir pilot operatör olarak, her pilot senaryoyu kurumsal veri üzerinde yardım almadan gerçekleştiririm | — | L | Planlandı |
| S9.1-02 | Ekip olarak, pilot kullanılabilirlik listesini kapatırız; her değişiklik dokunduğu gereksinimleri yeniden gösterir | — | L | Planlandı |
| S9.1-03 | Ekip olarak, operatör dokümantasyonunu ve eğitim materyalini yayımlarız | — | M | Planlandı |
| S9.1-04 | Bir operatör olarak, DSM-DVE req 49 raporunu kurumsal veri üzerinde ve çevrimdışı kurulumu pilot ortamında doğrularım | — | M | Planlandı |

### R10: Kabul ve Üretime Devir (2028-05-08 → 2028-06-30, 8w)

**Demo:** Model Kurulum Verisi üretimi, model oluşturma, yapısal doğrulama, sentetik ve saha
Analitik Değerlendirme Verisi, davranışsal analiz ve komut satırı üzerinden bir değerlendirme,
uçtan uca. Yeni gereksinim yoktur.

| Epik | Kapsam | İzlenebilirlik |
|---|---|---|
| E10.1 Kabul ve devir | SDP Artım 10 | — |

| Hikâye | Başlık | İzlenebilirlik | Büyüklük | Durum |
|---|---|---|---|---|
| S10.1-01 | Kabul kurulu olarak, kabul çalıştırmasının 112 gereksinimin tamamını artım gösterimleri aracılığıyla yeniden gerçekleştirdiğini görürüm | — | L | Planlandı |
| S10.1-02 | CDR kurulu olarak, ADR Yol Haritası §4 kaydındaki her maddenin karara bağlandığını veya kaydedilmiş bir gerekçeyle devredildiğini ve SRS ile SDP'nin temel çizgiye alındığını görürüm | — | M | Planlandı |
| S10.1-03 | İşletim ekibi olarak, bir geri alma tatbikatı ve kapanış raporuyla birlikte üretime devri teslim alırım | — | M | Planlandı |

---

## 5. Gereksinim Kapsamı

**Tablo 4. SRS Gereksinimleri → Sürüm**

| Bileşen | Aralık | R1 | R2 | R3 | R4 | R5 | R6 | R7 |
|---|---|---|---|---|---|---|---|---|
| DSM-MDG | req 1–19 | 1–19 | | | | | | |
| DSM-SCG | req 1–7 | | | | 1–7 | | | |
| DSM-FDM | req 1–6 | | | | | 1–6 | | |
| DSM-ADM | req 1–6 | | | | 1, 3, 4 (sentetik), 6 | 2, 4 (saha), 5 | | |
| DSM-SMM | req 1–20 | | 1–9, 15–20 | | | 10–14 | | |
| DSM-DVE | req 1–54 | 1–8 | 9, 43 | 15, 17–30, 42, 44–47 | 10.2, 12–14 | 10.1, 11, 16 | 31–41, 48 | 49–54 |

**Toplamlar:** 112 SRS gereksiniminin tamamı, her biri bir hikâyeye ait olmak üzere; `DSM-DVE req 10`
ve `DSM-ADM req 4` §1'de belirtildiği gibi bölünmüştür. 11 sürüm, 30 epik, 109 hikâye: bunlardan 85'i
gereksinimlere izlenir ve R1–R7'de yer alır; 24'ü temel, karar kapısı ve kapanış hikâyeleridir.
Bu, [SDP Tablo 2](SDP.tr.md#2-artımlı-geliştirme-planı) ile artım artım örtüşmektedir.

---

## 6. Durum

**Tablo 5. Sürüm Durumu (2026-12-22)**

| Sürüm | Durum | Açık |
|---|---|---|
| R0 | Tamamlandı | S0.2-02 (ADR-0003–0006, 2026-12-07'den beri gecikmiş) |
| R1 | Devam Ediyor | S1.1-01 ile S1.1-05 arası, S1.1-07, S1.1-08, S1.2-01, S1.2-05, S1.3-01 (ADR-0007, son tarih 2027-03-01), S1.4-01 |
| R2 | Planlandı | S2.2-02 (gezinme işlemleri erken, R1'de gerçekleşti) |
| R3 | Planlandı | — |
| R4 | Planlandı | — |
| R5 | Planlandı | — |
| R6 | Planlandı | — |
| R7 | Planlandı | S7.2-01 (web API ve eşzamanlılık erken, R1'de gerçekleşti) |
| R8 | Planlandı | — |
| R9 | Planlandı | — |
| R10 | Planlandı | — |

§4'teki planlanan tarihler değişmemiştir. 2026-12-22 itibarıyla R1 bitiş tarihini geçmiştir ve hâlâ
devam etmektedir; R2'nin tarihleri geçmiştir, R3'ün takvim dönemi ise sürmektedir; ikisi de henüz başlamamıştır.

Sürüm durumu, artımın
[SDP Tablo 2](SDP.tr.md#2-artımlı-geliştirme-planı)'deki durumudur; bir hikâyenin **Durum** değeri
kodu takip eder. **Açık** sütunu, sürümün hâlâ borçlu olduğu işleri hikâye veya ADR bazında listeler;
sürüm başlamadan önce `—` gösterir. İşinin vadesi daha sonraki bir artıma düşen bir hikâye,
onu barındıran sürümün altında listelenmeye devam eder.

---

## 7. Bu İş Listesinin Güncel Tutulması

1. Bir hikâyeyi teslim eden veya kısmen teslim eden pull request, onun **Durum** değerini
   ve sürümün durumu değiştiğinde §6'daki sürüm satırını ve artımın
   [SDP Tablo 2](SDP.tr.md#2-artımlı-geliştirme-planı)'deki Durum değerini günceller.
2. SRS bir gereksinimi yeniden numaralandırdığında veya SDP bir artımın kapsamını, adını
   ya da tarihlerini değiştirdiğinde, bu iş listesi aynı pull request içinde güncellenir.
3. Bir ADR kabul edildiğinde veya yol haritasının karar takvimi değiştiğinde, §3 ve §4'teki
   karar kapısı hikâyesi, yol haritasıyla aynı pull request içinde güncellenir.
4. Yeni bir hikâye, kendi epiğindeki bir sonraki boş numarayı alır; bir hikâye hiçbir zaman
   yeniden numaralandırılmaz ve çıkarılan bir hikâye, izlenebilirlikleri aynı pull request
   içinde başka bir hikâyeye taşınarak kaldırılır.
5. Bir hikâyenin **Durum** değerini güncelleyen pull request, o hikâyenin sahibi olduğu
   gereksinim satırlarını ve gereksinim durumu anlık görüntüsünün özet tablosunu da günceller:
   [STATUS.tr.md](../requirements/STATUS.tr.md).
