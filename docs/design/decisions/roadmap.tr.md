🇬🇧 [English](roadmap.md)

# Mimari Karar Kaydı Yol Haritası

**Tanım:** Mimari Karar Kaydı (ADR), Dijital Sistem Modeli'nin (DSM) mimari açıdan
önemli tek bir kararını kayıt altına alan kısa ve sürümlendirilmiş bir Markdown
belgesidir: kararın yanıtladığı problem, tartılan seçenekler, seçilen seçenek ve bu
seçeneğin sonuçları.

**Kapsam:** Bu yol haritası, DSM Bilgisayar Yazılım Konfigürasyon Biriminin (CSCI)
mimari kararlarını gereksinim mutabakatı olan [SRS.tr.md](../../requirements/SRS.tr.md)
ve geliştirme planı olan [SDP.tr.md](../../plan/SDP.tr.md) esas alınarak planlar:

* **§1, Kurallar.** ADR'lerin nasıl yazıldığı, numaralandırıldığı ve izlendiği.
* **§2, ADR Kataloğu.** Planlanan her ADR, yanıtladığı soru, kapsadığı gereksinimler ve ne zaman karara bağlanacağı.
* **§3, Karar Takvimi.** Her ADR'nin kabul edilmesi gereken SDP artımı.
* **§4, Kritik Tasarım Aşaması Kaydı.** "Kritik tasarım aşamasına" ertelenen her SRS maddesi ve bu maddeyi karara bağlayan ADR.
* **§5, Gereksinim Kapsamı.** Her SRS gereksiniminin, onu yöneten ADR'lerle eşlemesi.
* **§6, Bu Yol Haritasının Güncel Tutulması.** Bu belgenin nasıl güncel tutulduğu.

**Atıf:** Gereksinimlere SRS'teki numaralandırmayla atıf yapılır: `DSM-MDG req 4`; bir
gereksinimin bir alt maddesine `DSM-MDG req 2.1` biçiminde atıf yapılır ve numaralandırma
her SRS bölümünde 1'den yeniden başlar.

---

## 1. Kurallar

* **Konum ve biçim:** her ADR, [İngilizce şablondan](template.md) MADR biçiminde yazılan
  tek bir `docs/design/decisions/NNNN-kebab-case-title.md` dosyasıdır. Esas metin İngilizce
  dosyadır. Türkçe çevirisi olan `NNNN-kebab-case-title.tr.md`, [Türkçe şablondan](template.tr.md)
  yazılır ve İngilizce dosyadaki her değişiklikle aynı pull request içinde eklenir veya
  güncellenir.
* **Numaralandırma:** numaralar boşluksuzdur ve sırayla atanır. §2'deki on bir karar
  0001–0011 numaralarını taşır; yeni bir karar bir sonraki boş numarayı (0012 ve
  sonrası) alır ve aynı pull request içinde bu yol haritasına eklenir.
* **Tanımlayıcılar:** ADR'ler SRS Tablo 1'deki bileşen kısaltmalarını (`DSM-MDG`,
  `DSM-SCG`, `DSM-FDM`, `DSM-ADM`, `DSM-SMM`, `DSM-DVE`) ve yukarıdaki atıf kuralını kullanır.
* **Seçenekler:** SDP §5'te listelenen tercihler ve bir bileşen paketinde hâlihazırda
  bulunan her uygulama, karara bağlanmış kararlar olarak değil, ADR'nin kendi içinde aday
  seçenekler olarak tartılır; bir tercih ancak ADR'si `Accepted` olduğunda bağlayıcı hâle gelir.
* **Durum yaşam döngüsü:**

  | Durum | Anlamı |
  |---|---|
  | `Planned` | Bu yol haritasında listelenmiştir; henüz dosyası yoktur |
  | `Proposed` | ADR dosyası bir pull request içinde incelemeye açılmıştır |
  | `Accepted` | Onaylanmıştır; bundan sonra yalnızca yerini alan bir ADR ile değiştirilir |
  | `Rejected` | İncelenmiş ve benimsenmemiştir; dosya saklanır |
  | `Superseded by ADR-NNNN` | Daha sonraki bir ADR ile değiştirilmiştir |

---

## 2. ADR Kataloğu

**Karara Bağladıkları**, ADR'nin kapattığı ve kritik tasarım aşamasına ertelenmiş SRS
maddelerini belirtir (§4). **Karar Tarihi**, ADR'nin kabul edilmesi gereken tarihtir ve
ADR'yi kullanan SDP artımıyla birlikte verilir (§3). Her Sorunun altındaki **İş kapsamı**, ADR'nin kapsadığı işleri listeler.

**Tablo 1. ADR Kataloğu**

| ID | Başlık | Karara Bağladıkları | Karar Tarihi | Durum |
|---|---|---|---|---|
| [ADR-0001](0001-component-architecture-and-integration.tr.md) | Bileşen mimarisi ve entegrasyon | — | 2026-09-07 (Artım 0) | Kabul Edildi |
| [ADR-0002](0002-deployment-configuration-and-offline-delivery.tr.md) | Dağıtım, konfigürasyon ve çevrimdışı teslim | — | 2026-09-07 (Artım 0) | Kabul Edildi |
| ADR-0003 | Web API ve kullanıcı arayüzü | — | 2026-12-31 (Artım 1) | Planlandı |
| ADR-0004 | Güvenlik: kimlik doğrulama, yetkilendirme ve kimlik bilgileri | — | 2026-12-31 (Artım 8) | Planlandı |
| ADR-0005 | Model veri edinimi ve Model Kurulum Verisi dosyası | DSM-MDG req 3.1, 16 | 2026-12-31 (Artım 1) | Planlandı |
| ADR-0006 | İşletim: yürütme, eşzamanlılık ve kayıtlar | DSM-SMM req 19 | 2026-12-31 (Artım 8) | Planlandı |
| ADR-0007 | Sistem modeli: çizge şeması, çizge deposu ve çalışma modelleri | — | 2027-03-01 (Artım 2) | Planlandı |
| ADR-0008 | Doğrulama kuralları ve bulgular | DSM-DVE req 20, 22–26, 30, 42 | 2027-06-01 (Artım 3) | Planlandı |
| ADR-0009 | Simülasyon ve davranışsal analiz | DSM-SCG req 2 | 2027-09-01 (Artım 4) | Planlandı |
| ADR-0010 | Analitik Değerlendirme Verisi ve saha kayıtları | DSM-ADM req 4; DSM-FDM req 6 | 2027-09-01 (Artım 4) | Planlandı |
| ADR-0011 | Kurulum uygunluk değerlendirmesi, raporlar ve otomasyon | DSM-DVE req 49, 52 | 2027-12-01 (Artım 7) | Planlandı |

### ADR-0001: Bileşen mimarisi ve entegrasyon

| Bileşen | Gereksinimler |
|---|---|
| Tümü | DSM-MDG req 1; DSM-SCG req 7; DSM-ADM req 2–3; DSM-SMM req 16–17; DSM-DVE req 1–2 |

**Soru:** Her bileşen kendi içinde nasıl yapılandırılır ve bileşenler birbirlerine veriyi
nasıl aktarır?

> **İş kapsamı**
>
> - CSCI'yi, her biri bir bileşim kökü (composition root) ile bağlanan ve içe doğru yönelen
>   dört katmana (alan, portlar, servisler, adaptörler) sahip altı dağıtım paketine ayırmak
> - Her bileşene tek içe aktarma yüzeyi olarak bir cephe (façade) vermek
> - Her yapıtın (artefact) veya okuma yüzeyinin üreticisini kendi sözleşmesinin sahibi
>   yapmak; bağımlılıkların aşağı akışa yönelmesini ve döngü içermemesini sağlamak
> - Veriyi aşağı akışa, üreticinin depo portu üzerinden okunan, bir kez yazılan ve kendini
>   tanımlayan yapıtlar olarak aktarmak
> - Temel Sistem Modelini DVE'ye yalnızca salt okunur bir SMM portu üzerinden açmak
>   (DSM-SMM req 16–17)
> - Hataları sınırlar boyunca bildirilmiş hata türleri veya hata kayıtları olarak taşımak
>   ve her bileşenin test takımını kendi portlarının sahte uygulamalarına karşı çalıştırılabilir tutmak

**Karara Bağladıkları:** —

**Karar Tarihi:** 2026-09-07 (Artım 0)

### ADR-0002: Dağıtım, konfigürasyon ve çevrimdışı teslim

| Bileşen | Gereksinimler |
|---|---|
| Tümü | DSM-MDG req 4–5; SDP §4, §5 çalışma ortamı ve paketleme |

**Soru:** DSM, çevrimdışı bir hedef makinede nasıl kurulur, yapılandırılır, çalıştırılır
ve kayıt altına alınır?

> **İş kapsamı**
>
> - Altı dağıtım paketini tek bir komutla, çevrimdışı olarak tek bir Python ortamına kurmak
> - Her wheelhouse'u `dev/bundle.sh` tarafından yazılan, özet değerleri sabitlenmiş bir kilit dosyasıyla dondurmak
> - Makine ayarlarını, her bileşenin paketlenmiş `.ini` dosyasının üzerine katmanlanacak biçimde `$DSM_HOME` altında tutmak
> - Her bileşenin okuduğu tek bir ortak çalışma alanı kökünü çözümlemek
> - Tüm sistemi konsol ve çalıştırma başına kayıt tutma ile tek `dsm` komutuyla başlatmak
> - Veri kaynağı ayarlarını kullanıcı tarafından belirlenen konfigürasyon verisi olarak ele almak (DSM-MDG req 4–5)

**Karara Bağladıkları:** —

**Karar Tarihi:** 2026-09-07 (Artım 0)

### ADR-0003: Web API ve kullanıcı arayüzü

| Bileşen | Gereksinimler |
|---|---|
| DSM-DVE | req 1–2, 4–5, 7, 9, 43 |

**Soru:** Düğüm-ilişki görünümü dâhil DSM kullanıcı arayüzüne hangi web çatısı, API yapısı
ve ön yüz teknolojisi hizmet eder?

> **İş kapsamı**
>
> - Seçilen web çatısını (Flask, SDP §5) kayıt altına almak ve API stilini, rotaları ve hata
>   yanıtlarını belirlemek
> - DVE'nin her bileşenin cephesine nasıl eriştiğini tanımlamak (DSM-DVE req 1–2)
> - Seçilen ön yüz teknolojilerini ve düğüm-ilişki görünümünü (AntV G6) kayıt altına almak: arama,
>   filtreleme, yakınlaştırma, kaydırma, seçim ve öznitelikler (DSM-DVE req 43)
> - Bağlam seçimi, Model Kurulum Verisi dosya listesi ve kaynak erişilebilirliği
>   ekranlarını tanımlamak (DSM-DVE req 4–5, 7)
> - Kullanıcının model oluşturmayı nasıl başlattığını ve izlediğini tanımlamak (DSM-DVE req 9)
> - `dve.ini [api]` içindeki API bağlama, oturum ve yükleme ayarlarını belirlemek

**Karara Bağladıkları:** —

**Karar Tarihi:** 2026-12-31 (Artım 1)

**Mevcut durum (2026-12-24):** Teknolojiler seçilmiştir ve geliştirme bu teknolojiler üzerine
yapılmıştır: `/api` altında JSON API sunan Flask, Flask-WTF, düğüm-ilişki görünümü için AntV G6 ve
3B gemi görünümü için Three.js ([SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını)). ADR bu
seçimleri kayıt altına alır.

### ADR-0004: Güvenlik: kimlik doğrulama, yetkilendirme ve kimlik bilgileri

| Bileşen | Gereksinimler |
|---|---|
| DSM-DVE | req 3 |
| DSM-MDG | req 4–5 |

**Soru:** Kullanıcıların kimliği LDAP'a karşı nasıl doğrulanır, kullanıcılar hangi
yetkilere sahiptir, oturumlar nasıl korunur ve veri kaynağı kimlik bilgileri nasıl saklanır?

> **İş kapsamı**
>
> - Sabit geliştirme kullanıcı kümesini, tanımlı LDAP dizin hizmetine karşı kimlik
>   doğrulama ile değiştirmek (DSM-DVE req 3)
> - Rolleri ve yetkileri tanımlamak ve bunları her kullanıcı arayüzü, API ve
>   komut satırı giriş noktasında uygulamak
> - Oturum korumasına karar vermek: çerez ayarları, zaman aşımı ve istek sahteciliğine karşı koruma
> - Otomasyon istemcilerinin (komut satırı, Jenkins) kimliğinin nasıl doğrulanacağına karar vermek
> - Veri kaynağı kimlik bilgilerinin nerede saklanacağına karar vermek; hiçbir zaman bir `.ini` dosyasında değil
>   (DSM-MDG req 4–5; ADR-0002 R5)

**Karara Bağladıkları:** —

**Karar Tarihi:** 2026-12-31 (Artım 8)

**Uygulama:** Geliştirme yapılan son artım olan Artım 8. O zamana kadar sabit geliştirme
kullanıcı kümesi kullanılmaya devam eder.

### ADR-0005: Model veri edinimi ve Model Kurulum Verisi dosyası

| Bileşen | Gereksinimler |
|---|---|
| DSM-MDG | req 1–20 |
| DSM-SMM | req 2–3 |
| DSM-DVE | req 4–8 |

**Soru:** MDG dört harici kaynağına nasıl erişir, ağ topolojisini nasıl elde eder, hangi
dosyaların zorunlu olduğuna nasıl karar verir ve Model Kurulum Verisi dosyasının içeriği
nedir?

> **İş kapsamı**
>
> - Ağ topolojisinin Ansible deposundaki hangi dosyalardan ve nasıl okunacağını (yer tutucu
>   ayrıştırıcının yerini alacak biçimde) ve kullanıcının yüklediği topoloji dosyasının biçimini
>   karara bağlamak (DSM-MDG req 3)
> - Kaynak kod deposunun zorunlu dosya kümesini karara bağlamak (DSM-MDG req 16); kod,
>   geçici olarak her birim için bir `Makefile` ve bir konu (topic) bildirimi gerektirmektedir. Bu ADR'yi kabul eden
>   pull request, karara bağlanan dosyaları DSM-MDG req 16'da listeler
> - Paket deposu dâhil dört harici kaynağın tamamına erişimi tanımlamak
>   (DSM-MDG req 2)
> - Kaynak konfigürasyonunun nasıl kaydedileceğini tanımlamak (DSM-MDG req 5)
> - Model Kurulum Verisi dosyasının içeriğini, şemasını ve sözleşme sürümünü ve her kayıt
>   türü üzerindeki zorunlu alan denetimini belirlemek (DSM-MDG req 18, 20; DSM-SMM req 2–3)
> - Hata, eksik veri ve dosya kayıtlarını tanımlamak (DSM-MDG req 13, 15, 17, 19)

**Karara Bağladıkları:** DSM-MDG req 3.1, DSM-MDG req 16

**Karar Tarihi:** 2026-12-31 (Artım 1)

**Mevcut durum (2026-12-24):** Bu ADR'nin gereksinimlerini karşılamak üzere geliştirme yapılmıştır
ve MDG, Model Kurulum Verisi dosyasını üretmektedir. ADR bu uygulamayı kayıt altına alır ve
[STATUS.tr.md](../../requirements/STATUS.tr.md) dosyasında hâlâ açık olarak listelenen noktaları
karara bağlar: DSM-MDG req 2–5, 13, 15, 17–18, 20 ve DSM-DVE req 7.

### ADR-0006: İşletim: yürütme, eşzamanlılık ve kayıtlar

| Bileşen | Gereksinimler |
|---|---|
| DSM-SMM | req 18–20 |
| DSM-DVE | req 6, 8, 13–14, 47–48, 50, 54 |

**Soru:** Uzun süren işlemler nasıl çalışır, aynı anda kaç tanesi çalışır, birbirlerinden
nasıl yalıtılır ve işlem, bulgu ve köken (provenance) kayıtları nerede
saklanır?

> **İş kapsamı**
>
> - Uzun süren işlemlerin `dsm` süreç ağacı altında nasıl yürütüleceğine karar vermek
> - Eşzamanlı kullanıcı sayısını ve bu kullanıcıların işlemlerinin nasıl yalıtılacağını karara bağlamak
>   (DSM-SMM req 19)
> - İşlem tanımlayıcılarını, durum yaşam döngüsünü ve kullanıcı arayüzü ile otomasyon
>   istemcilerinin durumu nasıl okuyacağını tanımlamak (DSM-DVE req 6, 13–14, 50, 54)
> - İşlem, hata, bulgu ve köken kayıtlarının nerede ve ne kadar süreyle saklanacağını
>   tanımlamak (DSM-DVE req 47–48); ADR-0002 R8'in açık bıraktığı kayıt saklama süresi de buna dâhildir

**Karara Bağladıkları:** DSM-SMM req 19

**Karar Tarihi:** 2026-12-31 (Artım 8)

**Uygulama:** Geliştirme yapılan son artım olan Artım 8. O zamana kadar işlemler, onları teslim
eden artımın geçici tasarımı üzerinde çalışır.

### ADR-0007: Sistem modeli: çizge şeması, çizge deposu ve çalışma modelleri

| Bileşen | Gereksinimler |
|---|---|
| DSM-SMM | req 1, 4–9, 15–20 |
| DSM-DVE | req 9, 15, 17, 43 |

**Soru:** Temel Sistem Modelini hangi düğüm ve ilişki şeması temsil eder, onu hangi depo
tutar ve sürece özgü modeller ile kullanıcı tarafından düzenlenen çalışma modelleri, Temel
Sistem Modeli değiştirilmeden ondan nasıl türetilir?

> **İş kapsamı**
>
> - On iki varlık türü için düğüm şemasını ve altı ilişki türü için ilişki şemasını
>   tanımlamak (DSM-SMM req 6–7)
> - CPU tahsisini, işletim sistemi ayarlarını ve çalışma zamanı konfigürasyonlarını
>   sorgulanabilir öznitelikler olarak tanımlamak (DSM-SMM req 8)
> - Eşzamanlı okuma/yazma altında bütünlüğü sağlayacak biçimde çizge deposunu ve salt okunur
>   model portunu seçmek (DSM-SMM req 18)
> - Model kaydını tanımlamak: kaynak dosya, oluşturulma zamanı, bağlam ve durum
>   (DSM-SMM req 15)
> - Sürece özgü modellerin ve kullanıcı çalışma modellerinin Temel Sistem Modeli
>   değiştirilmeden ondan nasıl türetileceğini tanımlamak (DSM-SMM req 20; DSM-DVE req 15, 17)
> - Arama ve filtrelemenin arkasındaki sorgu yüzeyini tanımlamak (DSM-DVE req 43)

**Karara Bağladıkları:** —

**Karar Tarihi:** 2027-03-01 (Artım 2)

### ADR-0008: Doğrulama kuralları ve bulgular

| Bileşen | Gereksinimler |
|---|---|
| DSM-DVE | req 18–30, 42, 44–47 |

**Soru:** Doğrulama kuralları nasıl ifade edilir, sürümlendirilir, onaylanır ve Temel Sistem
Modeline karşı çalıştırılır; bulgular nasıl sınıflandırılır ve kaydedilir?

> **İş kapsamı**
>
> - Kuralların nasıl ifade edileceğini ve Temel Sistem Modeline veya bir çalışma
>   modeline karşı nasıl çalıştırılacağını seçmek
> - Kural sürümlendirmesini ve onay iş akışını tanımlamak
> - Her kural ailesini onaya getirmek: QoS, iletişim, yük dengeleme, CPU
>   tahsisi, işletim sistemi ayarları, bellek, mimari ve sınıflandırma
>   (DSM-DVE req 20, 22–26, 30, 42)
> - Sabit denetimleri kapsamak: yayıncı/tüketici eşleşmeleri, çekişme, döngüsel bağımlılıklar
>   ve kopuk ilişkiler (DSM-DVE req 21, 27–29)
> - Bulgu kaydını, önem derecesi ölçeğini, neden-sonuç bağlantılarını, sıralama ve
>   filtrelemeyi tanımlamak (DSM-DVE req 44–46)
> - Uygun/uygun değil sonucunu ve kesintiye uğrayan işlem kaydını tanımlamak
>   (DSM-DVE req 42, 47)

**Karara Bağladıkları:** DSM-DVE req 20, 22–26, 30, 42; her biri onaylanmış kendi kural ailesi aracılığıyla (§4)

**Karar Tarihi:** 2027-06-01 (Artım 3)

### ADR-0009: Simülasyon ve davranışsal analiz

| Bileşen | Gereksinimler |
|---|---|
| DSM-SCG | req 1–6 |
| DSM-DVE | req 10–14, 31–41, 48 |

**Soru:** Sentetik veri hangi simülasyon süreçlerini besler, sentetik veri nasıl üretilir
ve yayılım, trafik ve mimari sapma (architectural drift) model üzerinde nasıl
hesaplanır?

> **İş kapsamı**
>
> - Sentetik verinin beslediği sistem genelindeki simülasyon süreçlerini karara bağlamak (DSM-SCG req 2)
> - Senaryo girdilerini ve şemaya uygun sentetik verinin nasıl üretilip
>   kaydedileceğini tanımlamak (DSM-SCG req 3–6; DSM-DVE req 12, 48)
> - Etkin olmayan varlıklar, arızalar, yük, kesinti ve bant genişliği için yayılım
>   analizini, yayılım yoluyla birlikte tanımlamak (DSM-DVE req 33, 35)
> - Trafik ve mesaj akışı analizlerini ve özet göstergeleri tanımlamak
>   (DSM-DVE req 32, 34, 36, 41)
> - Saha verisi analizlerini ve mimari sapma tespitini tanımlamak
>   (DSM-DVE req 37–40)

**Karara Bağladıkları:** DSM-SCG req 2

**Karar Tarihi:** 2027-09-01 (Artım 4)

### ADR-0010: Analitik Değerlendirme Verisi ve saha kayıtları

| Bileşen | Gereksinimler |
|---|---|
| DSM-FDM | req 1–6 |
| DSM-ADM | req 1–6 |
| DSM-SMM | req 10–14 |
| DSM-SCG | req 4, 7 |
| DSM-DVE | req 10–14, 16 |

**Soru:** Analitik Değerlendirme Verisinin biçimi ve içeriği nedir, bu veri Temel Sistem
Modelinden ayrılabilir tutularak ona nasıl bağlanır ve Sistem Saha Kayıtları nasıl
yüklenir, saklanır ve boyutlandırılır?

> **İş kapsamı**
>
> - Sentetik ve saha yolları için Analitik Değerlendirme Verisinin biçimini ve içeriğini
>   karara bağlamak (DSM-ADM req 4)
> - ADM'nin Sistem Saha Kayıtlarını ve sentetik veriyi nasıl aldığını ve hatalı biçimli
>   girdiyi nasıl raporladığını tanımlamak (DSM-ADM req 2–3, 5–6)
> - SMM'nin veriyi düğümlere ve ilişkilere nasıl bağladığını, ayrılabilir tuttuğunu,
>   kaynağını koruduğunu ve eşleşmeyen kayıtları raporladığını tanımlamak (DSM-SMM req 10–14)
> - Sistem Saha Kayıtlarının yüklenmesini, kaydedilmesini, listelenmesini ve aranmasını tanımlamak
>   (DSM-FDM req 1–5)
> - FDM depolama donanımının disk kapasitesini karara bağlamak (DSM-FDM req 6)

**Karara Bağladıkları:** DSM-ADM req 4, DSM-FDM req 6

**Karar Tarihi:** 2027-09-01 (Artım 4)

### ADR-0011: Kurulum uygunluk değerlendirmesi, raporlar ve otomasyon

| Bileşen | Gereksinimler |
|---|---|
| DSM-DVE | req 49–54 |

**Soru:** Kontrol kuralları nasıl puanlanır ve sınıflandırılır, kritik veya engelleyici bir
bulgu puanı nasıl geçersiz kılar, raporlar hangi biçimde dışa aktarılır ve komut satırı ile
otomasyon istemcileri hangi sözleşmeyi kullanır?

> **İş kapsamı**
>
> - Dört değerlendirme başlığı altında değerlendirme profilini tanımlamak (DSM-DVE req 51)
> - Kontrol kurallarının uygunluk kategorilerini, ağırlıklarını ve puanlama yöntemini karara bağlamak
>   (DSM-DVE req 52)
> - Engelleyici geçersiz kılmayı tanımlamak: kritik veya engelleyici bir bulgu, puan ne olursa
>   olsun sonucu uygun değil yapar (DSM-DVE req 53)
> - Dışa aktarılabilir rapor biçimini ve rapordaki özet ile ayrıntılı içeriği karara bağlamak
>   (DSM-DVE req 49)
> - Komut satırı ve derleme aracı sözleşmesini tanımlamak: gönderim, durum, birim başına
>   makine tarafından okunabilir sonuç ve hattı engelleme kararı (DSM-DVE req 50, 54)

**Karara Bağladıkları:** DSM-DVE req 49, DSM-DVE req 52

**Karar Tarihi:** 2027-12-01 (Artım 7)

---

## 3. Karar Takvimi

ADR'ler Eylül 2026 ile Aralık 2027 arasında, her biri kendi tarihinde karara bağlanır.
Bir ADR'yi kullanan SDP artımı, ADR `Accepted` olana kadar, ADR'de bir seçenek olarak
tartılan (§1) geçici tasarım üzerinde çalışır; bu çalışma daha sonra karara uygun hâle
getirilir. Artım başlangıç tarihleri SDP Tablo 3'teki tarihlerdir.

**Tablo 2. Karar Takvimi**

| ADR grubu | Karar Tarihi | Kullanan artım | Artım başlangıcı |
|---|---|---|---|
| ADR-0001, ADR-0002 | 2026-09-07 | 0 — Proje İskelesi | 2026-07-06 |
| ADR-0003, ADR-0005 | 2026-12-31 | 1 — Model Kurulum Verisi Üretimi | 2026-07-20 |
| ADR-0004, ADR-0006 | 2026-12-31 | 8 — Entegrasyon Sağlamlaştırma ve Kapasite Doğrulama | 2027-10-11 |
| ADR-0007 | 2027-03-01 | 2 — Temel Sistem Modeli Oluşturma | 2026-09-07 |
| ADR-0008 | 2027-06-01 | 3 — Yapısal Tasarım Doğrulaması | 2026-11-09 |
| ADR-0009, ADR-0010 | 2027-09-01 | 4 — Sentetik Veri Hattı | 2027-01-25 |
| ADR-0011 | 2027-12-01 | 7 — Kurulum Uygunluk Değerlendirmesi | 2027-08-16 |

Artım 5 ve 6 yeni bir ADR kullanmaz. Artım 8–10 sırasında (2027-10-11'den itibaren)
ortaya çıkan bir karar bir sonraki boş numarayı alır (§6).

ADR-0004 ve ADR-0006, ADR-0003 ve ADR-0005 ile birlikte karara bağlanır ancak Artım 8'de uygulanır.
Bu ADR'lerin gereksinimlerine dokunan önceki artımlar geçici tasarımlarını korur; Artım 8 bu
çalışmayı iki karara uygun hâle getirir.

**Yeniden planlandı (2026-12-24):** ADR-0003, ADR-0004, ADR-0005 ve ADR-0006'nın karar tarihi
2026-12-07'den 2026-12-31'e alınmıştır.

**Şekil 1. DSM Geliştirme Takviminde ADR Kararları**

```mermaid
%%{init: { 'themeVariables': { 'excludeBkgColor': 'rgba(128,128,128,0.08)' } } }%%
gantt
    title DSM Geliştirme Takviminde ADR Kararları
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    excludes weekends

    section Artımlar
    0 Proje İskelesi                      :inc0, 2026-07-06, 2026-07-17
    1 Model Kurulum Verisi Üretimi        :inc1, 2026-07-20, 2026-09-04
    2 Temel Sistem Modeli Oluşturma       :inc2, 2026-09-07, 2026-11-06
    3 Yapısal Tasarım Doğrulaması         :inc3, 2026-11-09, 2027-01-22
    4 Sentetik Veri Hattı                 :inc4, 2027-01-25, 2027-03-12
    5 Saha Verisi Hattı                   :inc5, 2027-03-15, 2027-05-14
    6 Davranışsal Tasarım Analizi         :inc6, 2027-05-17, 2027-08-13
    7 Kurulum Uygunluk Değerlendirmesi    :inc7, 2027-08-16, 2027-10-08
    8–10 Sağlamlaştırma, Pilot, Kabul     :inc8, 2027-10-11, 2028-06-30

    section ADR kararları
    ADR-0001, 0002                        :milestone, 2026-09-07, 0d
    ADR-0003 – 0006                       :milestone, 2026-12-31, 0d
    ADR-0007                              :milestone, 2027-03-01, 0d
    ADR-0008                              :milestone, 2027-06-01, 0d
    ADR-0009, 0010                        :milestone, 2027-09-01, 0d
    ADR-0011                              :milestone, 2027-12-01, 0d
```

---

## 4. Kritik Tasarım Aşaması Kaydı

SRS, on dört maddeyi "kritik tasarım aşamasına" erteler. DSM-MDG req 3.1 ve 16 artık bu ifadeyi
taşımaz, ancak ayrıntıları hâlâ ADR-0005'i beklediğinden tablo on altı maddenin tamamını tutar. Tablo, her madde için maddenin karara
bağlandığı SDP artımını (artımın Tasarım paragrafı) ve maddeyi karara bağlayan ADR'yi
listeler. Bu liste, SDP Artım 10'un kabulde kapattığı listenin aynısıdır.

**Tablo 3. Kritik Tasarım Aşaması Kaydı**

| Madde | SRS'in ertelediği konu | Karara bağlandığı yer | Karara bağlayan |
|---|---|---|---|
| DSM-MDG req 3.1 | Ansible deposundan otomatik ağ topolojisi ediniminin dosyaları ve yöntemi | Artım 1 | ADR-0005 |
| DSM-MDG req 16 | Kaynak kod deposundan elde edilmesi zorunlu dosyalar | Artım 1 | ADR-0005 |
| DSM-SMM req 19 | İşlemleri eşzamanlı ve bağımsız olarak çalışan kullanıcı sayısı | Artım 2 | ADR-0006 |
| DSM-DVE req 20 | Konu (topic) QoS uygunluk kuralları (Durability, Reliability, Lifespan, Transport Priority) | Artım 3 | ADR-0008, QoS kural ailesi |
| DSM-DVE req 22 | Ara katman yazılımı dışı ile ara katman yazılımı arasındaki tutarlılık doğrulamasına tabi iletişim hizmetleri | Artım 3 | ADR-0008, iletişim kural ailesi |
| DSM-DVE req 23 | Yazılım birimlerinin Operatör Konsolu ve İşlemci Birimleri arasında yük dengeleme kuralları | Artım 3 | ADR-0008, yük dengeleme kural ailesi |
| DSM-DVE req 24 | İşlemci çekirdeği tahsis kuralları | Artım 3 | ADR-0008, CPU tahsisi kural ailesi |
| DSM-DVE req 25 | İşletim sistemi ayarları kuralları | Artım 3 | ADR-0008, işletim sistemi ayarları kural ailesi |
| DSM-DVE req 26 | Çalışma ortamı bellek tahsis kuralları | Artım 3 | ADR-0008, bellek kural ailesi |
| DSM-DVE req 30 | Tasarım örüntüsü ihlallerinin tespiti için mimari kurallar | Artım 3 | ADR-0008, mimari kural ailesi |
| DSM-DVE req 42 | Uygun / uygun değil sınıflandırmasının kuralları ve metrikleri | Artım 3 | ADR-0008, sınıflandırma kural ailesi |
| DSM-SCG req 2 | Sentetik verinin beslediği sistem genelindeki simülasyon süreçleri | Artım 4 | ADR-0009 |
| DSM-ADM req 4 | Analitik Değerlendirme Verisinin biçimi ve içeriği | Artım 4 (sentetik yol), Artım 5'te kapatılır | ADR-0010 |
| DSM-FDM req 6 | Saha Verisi Yöneticisi depolama donanımının disk kapasitesi | Artım 5 | ADR-0010 |
| DSM-DVE req 49 | Dışa aktarılabilir rapor dosyası biçimi | Artım 7 | ADR-0011 |
| DSM-DVE req 52 | Kontrol kurallarının uygunluk kategorileri, sınıflandırması ve puanlama yöntemi | Artım 7 | ADR-0011 |

**Çözüm kuralı:**
- Bir madde, *Karara bağlayan* sütunundaki ADR `Accepted` olduğunda karara bağlanmış sayılır.
- DSM-DVE req 20, 22–26, 30 ve 42 ancak ADR-0008 `Accepted` olduğunda **ve**
  ADR kataloğunda adı geçen kural ailesi, maddenin tamamını kapsayan kurallarla
  onaylandığında karara bağlanmış sayılır.
- Kendi artımında karara bağlanmayan bir madde, SDP kabul kriterlerinin izin verdiği
  şekilde kayıt altına alınmış bir gerekçeyle devredilir ve karara bağlanana kadar bu tabloda kalır.
- ADR'si (§3), *Karara bağlandığı yer* artımının bitiminden sonra karara bağlanan bir madde,
  ADR'nin karar tarihi kayıtlı gerekçe olarak gösterilerek o artım tarafından devredilir.

---

## 5. Gereksinim Kapsamı

113 SRS gereksiniminin her biri tam olarak bir satırda yer alır ve kendisini öncelikli
olarak yöneten ADR'lerle eşlenir. Her bileşen sınırı üzerindeki ADR-0001 veya her uzun süren
işlem üzerindeki ADR-0006 gibi kesişen izler, her ADR'nin kendi başlık bölümünde belirtilir.

**Tablo 4. SRS Gereksinimleri → ADR**

| Bileşen | Gereksinimler | ADR'ler |
|---|---|---|
| DSM-MDG | req 1 | 0001, 0005 |
| DSM-MDG | req 2–3, 6–20 | 0005 |
| DSM-MDG | req 4–5 | 0004, 0005 |
| DSM-SCG | req 1–3, 5–6 | 0009 |
| DSM-SCG | req 4 | 0009, 0010 |
| DSM-SCG | req 7 | 0001, 0010 |
| DSM-FDM | req 1–6 | 0010 |
| DSM-ADM | req 1, 4–6 | 0010 |
| DSM-ADM | req 2–3 | 0001, 0010 |
| DSM-SMM | req 1, 4–9, 15 | 0007 |
| DSM-SMM | req 2–3 | 0005, 0007 |
| DSM-SMM | req 10–14 | 0010 |
| DSM-SMM | req 16–17 | 0001, 0007 |
| DSM-SMM | req 18–20 | 0006, 0007 |
| DSM-DVE | req 1–2 | 0001, 0003 |
| DSM-DVE | req 3 | 0004 |
| DSM-DVE | req 4–5, 7 | 0003, 0005 |
| DSM-DVE | req 6, 8 | 0005, 0006 |
| DSM-DVE | req 9, 43 | 0003, 0007 |
| DSM-DVE | req 10–12 | 0009, 0010 |
| DSM-DVE | req 13–14 | 0006, 0009, 0010 |
| DSM-DVE | req 15, 17 | 0007 |
| DSM-DVE | req 16 | 0010 |
| DSM-DVE | req 18–30, 42, 44–46 | 0008 |
| DSM-DVE | req 31–41 | 0009 |
| DSM-DVE | req 47 | 0006, 0008 |
| DSM-DVE | req 48 | 0006, 0009 |
| DSM-DVE | req 49, 51–53 | 0011 |
| DSM-DVE | req 50, 54 | 0006, 0011 |

SRS ayrı bir işlevsel olmayan gereksinimler bölümü içermez; işlevsel olmayan kararlar,
ihtiyacı taşıyan gereksinimlere izlenir: güvenlik DSM-DVE req 3 ve DSM-MDG req 4–5'e,
eşzamanlılık DSM-SMM req 18–19 ve DSM-DVE req 50, 54'e, kapasite DSM-FDM req 6'ya.

---

## 6. Bu Yol Haritasının Güncel Tutulması

1. Bir ADR'yi açan, kabul eden, reddeden veya yerine yenisini koyan pull request, ADR'nin
   Tablo 1'deki **Durum** bilgisini (her kararın ilerlemesinin kaydedildiği yer) günceller
   ve ADR ID'sini dosyasına bağlar.
2. Bir ADR'yi kabul eden (veya bir ADR-0008 kural ailesini onaylayan) pull request, ADR'nin
   karara bağladığı maddeleri Tablo 3'te işaretler; SDP artımının "karara bağlanmış veya
   kayıtlı bir gerekçeyle devredilmiş" kabul kriteri bu tabloya göre denetlenir.
3. Uygulama sırasında ortaya çıkan bir karar bir sonraki boş numarayı alır ve aynı pull
   request içinde §2, §3 ve §5'e, ertelenmiş bir maddeyi karara bağlıyorsa §4'e de eklenir.
4. SRS veya SDP bir gereksinim numarasını, ertelenmiş bir maddeyi veya bir artım tarihini
   değiştirdiğinde, bu yol haritası aynı pull request içinde güncellenir.
