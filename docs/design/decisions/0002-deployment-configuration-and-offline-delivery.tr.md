🇬🇧 [English](0002-deployment-configuration-and-offline-delivery.md)

# ADR-0002: Dağıtım, konfigürasyon ve çevrimdışı teslim

| Alan | Değer |
|---|---|
| Durum | Kabul Edildi |
| Tarih | 2026-12-07 |
| Karar Verenler | — |
| Danışılanlar | — |
| İzlenebilirlik | DSM-MDG req 4; her bileşenin dağıtımını (deployment), konfigürasyonunu, çevrimdışı teslimini ve kayıt tutmasını ve tek çalışma alanı kökünü kesen [ADR-0001 R4, R7](0001-component-architecture-and-integration.tr.md); SDP §4, §5 ([ADR Yol Haritası §2](roadmap.tr.md#2-adr-kataloğu)) |
| Çözdüğü Maddeler | — |
| Son Karar Tarihi | 2026-09-07, Artım 0 ([ADR Yol Haritası §3](roadmap.tr.md#3-karar-takvimi)) |
| Yerine Geçtiği | — |

<!-- Esas metin İngilizce dosyadır; Türkçe çevirisi aynı klasördeki NNNN-title.tr.md dosyasıdır ve aynı pull request içinde güncellenir. Gereksinimlere SRS'teki numaralandırmayla atıf yapılır: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Bağlam ve Problem Tanımı

Altı bileşen, çalışma zamanında hiçbir paket dizinine, aracıya veya servis kayıt defterine
erişilemeyen bir sunucuda tek bir çevrimdışı teslimat olarak sunulur
([SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını)).
[SDP §4](../../plan/SDP.tr.md#4-proje-yapısı), her birinin kendi wheelhouse'u bulunan ve
`dev/bundle.sh` tarafından bir depo tar arşivine paketlenen altı Python dağıtım paketini sabitler;
[SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını) ise bileşen başına paketlenmiş bir `.ini` belirtir ve
sunucunun bunu nasıl geçersiz kılacağını açık bırakır. ADR-0001 iki konuyu bilinçli olarak açık bıraktı: R7'sinin
izin verdiği süreç ayak izi, "Bir işlemin nerede ve nasıl çalışacağı ADR-0002'nin ve ADR-0006'nın kararıdır"
([ADR-0001 R7](0001-component-architecture-and-integration.tr.md)), ve R4'ünün varsaydığı tek çalışma
alanı kökü, "ADR-0002'ye ait bir konfigürasyon satırıdır". Bunların hiçbiri bugün kodda çözülmüş değildir:
her bileşen çalışma alanını varsayılan olarak kendi paket dizini altında konumlandırır ve konfigürasyon
yükleyicisi, sunucu katmanı olmaksızın yalnızca paketlenmiş `.ini` dosyasını okur.

**Soru:** DSM çevrimdışı bir hedef sunucuda nasıl kurulmalı, yapılandırılmalı, başlatılmalı ve kayıtları
nasıl tutulmalıdır; altı bileşen paylaştıkları çalışma alanı üzerinde nasıl uzlaşmalıdır?

## Karar Etkenleri

* Çevrimdışı bir hedef sunucu: çalışma zamanında hiçbir paket dizinine, mesaj aracısına, servis kayıt
  defterine veya süpervizöre erişilemez ([SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını)).
* Her artım için temiz kurulmuş bir sistem üzerinde gösterilebilir tek bir sistem; Artım 0 wheelhouse'lardan
  çevrimdışı kurulmalı ve her test takımını çalıştırmalıdır ([SDP §2](../../plan/SDP.tr.md#2-artımlı-geliştirme-planı)).
* Bileşen başına dağıtım paketleri ve wheelhouse'lar; dolayısıyla her bileşene eklenen bir bağımlılık, her
  bileşene eklenen bir teslim yüküdür ([SDP §4](../../plan/SDP.tr.md#4-proje-yapısı); ADR-0001).
* Altı bileşenin paylaştığı çalışma alanı, yeniden kurulumlardan etkilenmeyen ve izlenebilirlik
  gereksinimlerinin istediği saklanan yapıtları (artefact) barındıran, sunucu tarafından seçilmiş tek bir
  köke çözümlenmelidir (ADR-0001 R4; DSM-MDG req 19; DSM-SMM req 15).
* Veri kaynağı ayarları "kullanıcı tarafından tanımlanabilir ve kaydedilebilir konfigürasyon bilgisi"dir (DSM-MDG req 4).
* Çevrimdışı teslim tekrarlanabilir olmalıdır: aynı commit'in iki paketi aynı sürümleri kurmalıdır.
* Yürütme modeli, eşzamanlılığı ve işlem, bulgu ve köken (provenance) kayıtları bu ADR'nin değil,
  ADR-0006'nın konusudur (ADR-0001 R7).

## Değerlendirilen Seçenekler

* Tek sunucuda tek sistem: tek bir ortama altı çevrimdışı wheel kurulumu, paketlenmiş `.ini` varsayılanları
  üzerinde bir DSM ana dizini konfigürasyon ağacı, tek bir `dsm` komutu, paylaşılan tek bir çalışma alanı
  kökü, her biri dondurulmuş bir kilit dosyasına sahip bileşen başına wheelhouse'lar.
* Kendi kendine yeten tek bir cihaz (appliance) imajı: gömülü yorumlayıcıya sahip, her şeyin içine
  yerleştirildiği dondurulmuş bir kurucu.
* Orkestre edilen bileşen başına servisler: sunucuda altı systemd birimi veya bir compose dosyası; her
  birinin kendi konfigürasyonu, ortamı ve deposu.
* Taşınabilir bileşen başına paketler: her bileşen kendi virtualenv'ini ve kendi çalışma alanını getirir;
  paylaşılan kök ve tek bir komut yoktur.

## Karar Sonucu

Seçilen seçenek: "Tek sunucuda tek sistem", çünkü SDP §4'ün bileşen başına wheelhouse'larını ve SDP §5'in
paketlenmiş `.ini` artı sunucu dosyası konfigürasyonunu çevrimdışı tek bir sunucuda koruyan, ADR-0001'in
paylaşılan tek çalışma alanı kökünü kurulu paketlerin dışında yaşayan ve sunucuya ait tek bir değer olarak
çözen, tüm CSCI'yi Artım 0'ın gösterdiği tek `dsm` komutuyla başlatan ve ADR-0006'ya ait olan yürütme
modeline karar vermeden ADR-0001 R7'nin izin verdiği ayak izini sabitleyen tek seçenektir.

### Kurallar

Kurallar, herhangi bir bileşene değil, teslim edildiği hâliyle DSM CSCI'ye yönelik yükümlülüklerdir ve
sistem nerede çalışırsa çalışsın geçerlidir.

* **R1 Çevrimdışı teslimat.** Altı dağıtım paketi, kurulum veya çalışma zamanında hiçbir paket dizinine
  erişilmeden, tek bir CSCI teslimatı olarak tek bir Python ortamına çevrimdışı kurulmalıdır. Geliştirme
  ortamındaki Docker Compose MySQL ve Gitea, dört harici kaynak için geliştirici makinesindeki yer
  tutucu adaptörlerdir (DSM-MDG req 2, 4); teslim edilen paketin parçası değildir ve hedef sunucu gerçek
  kaynaklarına erişir.
* **R2 Tek kurulum.** Altı dağıtım paketinin tamamı, wheelhouse'ları okuyan tek bir çevrimdışı komutla,
  bağımlılık sırasına göre birlikte kurulmalıdır. Hiçbir bileşen, başka bir bileşenin bir dizinden çekmesi
  gereken bir bağımlılık getirmez ([SDP §4](../../plan/SDP.tr.md#4-proje-yapısı); ADR-0001).
* **R3 Dondurulmuş teslim.** `dev/bundle.sh`, hedef platform (CPython 3.9, manylinux x86_64) için bileşen
  başına bir wheelhouse doldurmalı ve o bileşen için özet (hash) ile sabitlenmiş bir gereksinim kilidini
  wheelhouse'a yazmalıdır. Çevrimdışı kurulum bu kilidi `--no-index` ile yeniden uygular; böylece bir paket
  her seferinde aynı sürümleri kurar ve bir gözden geçiricinin denetlediği wheel listesi kurulan wheel
  listesinin ta kendisidir.
* **R4 DSM ana dizini.** Sunucunun konfigürasyonu tek bir dizin altında, ortamdan alınan `$DSM_HOME`
  altında, yoksa `/etc/dsm`, o da yoksa `~/.dsm` altında yer almalıdır. Bu dizin paylaşılan `dsm.ini`
  dosyasını, bileşen başına isteğe bağlı bir `<component>.ini` geçersiz kılma dosyasını ve çalışma alanını
  barındırır. Kurulu paketlerin dışında bulunur; böylece bir yeniden kurulum hiçbir sunucu ayarını veya
  yapıtı asla taşımaz.
* **R5 Konfigürasyon katmanlama.** Bir bileşenin etkin konfigürasyonu, en düşükten en yükseğe doğru,
  paketlenmiş `<component>.ini` dosyası, bunu geçersiz kılan `$DSM_HOME/dsm.ini` ve onu geçersiz kılan
  `$DSM_HOME/<component>.ini` dosyasından oluşmalıdır; eksik bir dosya veya seçenek alttaki katmanın
  değerini verir; konfigürasyon süreç başına bir kez okunur.
  Kimlik bilgileri — LDAP bağlanma, veritabanı ve depo parolaları — bu dosyalarda saklanmaz; bunların
  saklanması ADR-0004'ün kararıdır.
* **R6 Tek çalışma alanı kökü.** `dsm.ini`, her bileşenin okuduğu tek mutlak çalışma alanı kökünü
  belirtmelidir; varsayılan değer `$DSM_HOME/workspace` olup ADR-0001 R4'ün yapıt depoları bunun altında
  yer alır (DSM-MDG req 19). Yapılandırılmış göreli bir yol, asla bir paket dizinine göre değil, DSM ana
  dizinine göre çözümlenir. Bir bileşen başka bir bileşenin yapıtlarına bu köke doğrudan uzanarak değil,
  yalnızca o bileşenin depo portu üzerinden erişir (ADR-0001 R4, R5).
* **R7 Tek giriş noktası.** Teslim edilen sistem, API'yi yapılandırılmış sunucu adresi ve port üzerinde
  sunan ve üretim çalıştırmalarının süreç ağacına sahip olan tek `dsm` komutuyla başlatılmalıdır;
  böylece onu durdurmak çalıştırmaları da durdurur (DSM-DVE req 6). Bu çalıştırmaların nasıl yürütüleceği,
  kaçının aynı anda çalışacağı ve işlem, bulgu ve köken kayıtlarının nerede tutulacağı bu ADR'nin değil,
  ADR-0006'nın konusudur (ADR-0001 R7).
* **R8 İşletimsel kayıt tutma.** Kayıt tutma, süreç başına tek bir yerde yapılandırılmalıdır: DSM
  kaydedici ağaçlarının standart hata çıktısında, yapılandırılmış düzeyde bir konsol işleyicisi; kök
  kaydedici uygulama düzeyinin üzerinde bırakılır, böylece üçüncü taraf bir kayıt asla oluşturulmaz;
  her üretim çalıştırması ayrıca, açıkladığı yapıtların yanında, kendi çalışma alanı çalıştırma dizinine
  kalıcı bir kayıt dosyası yazar. Bunlar operatöre yönelik kayıtlardır; işlem, bulgu ve köken kayıtları
  ADR-0006'nın konusudur.
* **R9 Kaynak konfigürasyonu veridir.** Bir veri kaynağının tipi, adı, erişim yöntemi, adresi ve
  kullanıcısı (DSM-MDG req 4), kullanıcının arayüz veya geçersiz kılma dosyası aracılığıyla belirlediği
  konfigürasyondur. Aynı yapı, geliştirme ortamındaki yer tutucu adaptörlere ve hedefin gerçek
  konfigürasyon yönetimi veritabanına, kaynak kod deposuna, ağ topolojisi kaynağına ve dizin servisine
  hizmet eder; yalnızca adresler ve kimlik bilgileri farklıdır.

**Tablo 1. Sunucu konuları, nerede bulundukları ve içeriklerine kimin karar verdiği**

| Konu | Bulunduğu yer | Üzerine / yanına katmanlandığı | İçeriğe karar veren |
|---|---|---|---|
| paketlenmiş varsayılanlar | her wheel'in `<component>.ini` dosyası | — | ilgili bileşenin ADR'si |
| paylaşılan çalışma alanı kökü | `$DSM_HOME/dsm.ini` | paketlenmiş `[workspace]` | bu ADR (R6) |
| bileşen başına geçersiz kılma | `$DSM_HOME/<component>.ini` | paketlenmiş varsayılanlar | ilgili bileşen |
| veri kaynakları (DSM-MDG req 4) | `dsm.ini` / kaydedilmiş konfigürasyon | paketlenmiş varsayılanlar | ADR-0005 (ürettikleri Model Kurulum Verisi) |
| kimlik bilgileri | — (asla bir `.ini` içinde değil) | konfigürasyonda referans verilir | ADR-0004 |
| API bağlama, oturum, yükleme, kayıt düzeyi | `<component>.ini [api]` | paketlenmiş varsayılanlar | ADR-0003 (sundukları arayüz) |
| wheelhouse'lar ve bileşen başına kilit | `dev/bundle.sh` → `<component>/wheelhouse` | `setup.py` | bu ADR (R3) |
| yürütme, eşzamanlılık, kayıtlar | — | — | ADR-0006 |

### Sonuçlar

* İyi, çünkü yapıtlar ve sunucu ayarları `site-packages` dışında bulunur; böylece bir `pip` yeniden
  kurulumu onları asla taşımaz (R4, R6).
* İyi, çünkü dondurulmuş kilit, Artım 0'ın "çevrimdışı kurulur ve kendi test takımını çalıştırır"
  ölçütünü tekrarlanabilir ve denetlenebilir kılar (R3).
* İyi, çünkü altı bileşen tek bir çalışma alanı kökünü okur; bu, ADR-0001 R4'ün gerektirdiği ve
  ertelediği konfigürasyon satırıdır (R6).
* İyi, çünkü geliştirme ve hedef ortam tek bir konfigürasyon yapısını paylaşır — yalnızca adresler ve
  kimlik bilgileri farklıdır —; böylece Compose yer tutucu adaptörlerine karşı kanıtlanmış bir yol, teslim
  edilen yolun ta kendisidir (R9).
* Kötü, çünkü DSM ana dizini tek bir entegrasyon noktasıdır: hatalı bir çalışma alanı satırı her
  bileşenin yapıtlarını ortada bırakır — ADR-0001'in çekindiği hatanın ta kendisi —; bu nedenle sistem
  kökü denetlemeli ve hatalı bir kökle başlamayı reddetmelidir (R6).
* Kötü, çünkü dondurulmuş bir kilit, her bağımlılık güncellemesini o bileşenin wheelhouse'unun yeniden
  paketlenmesine dönüştürür (R3).
* Kötü, çünkü çalışma alanı altındaki çalıştırma başına kayıtlar konsolu tekrarlar ve çalıştırmalarla
  birlikte büyür; bunların saklanması ADR-0006'nın kayıt saklama kararına dahil olur (R8).
* Kötü, çünkü tek sunucudaki tek komut tek bir hata noktasıdır; hiçbir gereksinim yüksek erişilebilirlik
  istemez, ancak Artım 8 ve 9 tek bir süreç ağacıyla yetinmek zorundadır.
* Kötü, çünkü konfigürasyon paketlenmiş varsayılanlar, `dsm.ini`, bir geçersiz kılma dosyası ve başka
  bir yerde tutulan kimlik bilgileri arasında bölünmüştür; bu nedenle bir yanlış yapılandırma bir öncelik
  hatası olabilir; katmanlı yükleyici, etkin yanıtın oluşturulduğu tek yerdir (R5).

**Takip çalışması.** Her bileşen bir sonraki değişikliğinden itibaren uyumlu olmalıdır: konfigürasyon
yükleyicisi R5'in katmanlı kuralı üzerinden okur ve çalışma alanı kökünü R6'nın paylaşılan mutlak kökü
olarak çözümler; `dev/bundle.sh` ise R3'ün bileşen başına kilidini yazar ve her dağıtım paketinin
wheelhouse'unu o paket oluşturuldukça doldurur. Artım 0'ın kabul ölçütleri bu yapıyı denetler — her
dağıtım paketi kendi wheelhouse'undan çevrimdışı kurulur, her test takımı çalışır ve geliştirme kaynakları
seçilen bir bağlama hizmet verir — ve Artım 0 bununla kapanır.
[SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını) genel teknoloji tercihlerinin kısa bir listesi olarak
kalır; bu nedenle R3–R6'nın işleyişi burada kaydedilir ve orada tekrarlanmaz. Bu ADR kritik tasarım
aşamasına ertelenmiş hiçbir maddeyi çözmez; dolayısıyla
[ADR Yol Haritası §4](roadmap.tr.md#4-kritik-tasarım-aşaması-kaydı) içinde hiçbir şey çözüldü olarak işaretlenmez.

### Doğrulama

Çalışma alanı kökünün mutlak, mevcut ve yazılabilir olduğunu denetleyen bir başlangıç doğrulaması ve
konfigürasyon, bir dosya sistemi kökü veya bir kayıt hedefi ekleyen her pull request için bir gözden
geçirme kontrol listesi maddesi:

* yeni bir ayar, asla doğrudan dosya okumasıyla değil, R5'in katmanlı yükleyicisi üzerinden okunur;
* bir dosya sistemi köküne ihtiyaç duyan bir bileşen, asla kendi paket dizinini değil, R6'nın paylaşılan
  çalışma alanı kökünü okur;
* hiçbir kimlik bilgisi bir `.ini` dosyasına yazılmaz (R5; ADR-0004);
* yeni bir kalıcı kayıt, çalıştırmanın kendi dizini altına yazılır (R8);
* R1–R3'ün çevrimdışı kurulum yolu, Artım 0'ın Demo'sunda temiz kurulmuş bir sistem üzerinde işletilir.

## Seçeneklerin Artıları ve Eksileri

### Tek sunucuda tek sistem

Tek bir ortama altı çevrimdışı wheel kurulumu, paketlenmiş `.ini` varsayılanları üzerinde bir DSM ana dizini
konfigürasyon ağacı, tek bir `dsm` komutu, paylaşılan tek bir çalışma alanı kökü ve her biri dondurulmuş
bir kilit dosyasına sahip bileşen başına bir wheelhouse.

* İyi, çünkü SDP §4 ve §5'in zaten tarif ettiği yapıdır; dolayısıyla teslim edilen sistem, çalışma alanı
  kökü, kilit ve sunucu katmanı dışında yeni bir teslim veya konfigürasyon mekanizmasına ihtiyaç duymaz.
* İyi, çünkü her aktarım, tek bir kök altında operatörün okuyabileceği, saklayabileceği ve yeniden
  oynatabileceği bir dosya olarak kalır; izlenebilirlik gereksinimleri üreten çalıştırmadan sonra bu
  şekilde karşılanır (ADR-0001 R4).
* İyi, çünkü altı dağıtım paketi birlikte kurulsa da altı test takımı bağımsız kalır (ADR-0001 R8).
* Nötr, çünkü yapıtların yine de kendi sözleşme sürümlerine ihtiyacı vardır; paylaşılan bir kök bir
  sürüm değil, bir konumdur.
* Kötü, çünkü tek sunucu ve tek süreç ağacıdır; dolayısıyla bağımsız ölçeklenme sunmaz; bu bugün bir
  gereksinim değil, bir yeniden ele alma koşuludur.

### Kendi kendine yeten tek bir cihaz imajı

Gömülü bir CPython yorumlayıcısına ve içine dondurulmuş tüm bağımlılıklara sahip tek bir kurucu; böylece
hedefin ne bir sistem Python'una ne de pip'e ihtiyacı olur.

* İyi, çünkü sunucunun Python'una ilişkin hiçbir şey önem taşımaz ve yorumlayıcı sürümü kayamaz — R3'ün
  3.9 sabitlemesi yapısı gereği korunur.
* İyi, çünkü tek bir dosya kopyalanır ve tek bir komutla açılır; kurulum bir wheelhouse'u atlayamaz.
* Nötr, çünkü wheelhouse'lar derleme zamanında yine de vardır, yalnızca imajın içindedir.
* Kötü, çünkü SDP §4'ün bileşen başına dağıtım paketlerinden ve wheelhouse'larından ve ADR-0001 R8'in
  koruduğu altı bağımsız test takımından vazgeçilir: bileşenler ayrı ayrı kurulabilir olmaktan çıkar.
* Kötü, çünkü tek bir bağımlılık CVE'si, tek bir bileşen için yeniden paketlenmek yerine bütünüyle yeni
  bir imaj olarak yeniden gönderilir; bu, R3'ün bileşen başına kilidinden daha ağırdır.
* Kötü, çünkü gömülü yorumlayıcı, güncelleme çekemeyen çevrimdışı bir sunucuda yamalı tutulması gereken
  ikinci bir Python'dur.

### Orkestre edilen bileşen başına servisler

Her biri bir systemd birimi veya bir compose servisi olan, her birinin kendi konfigürasyonu, ortamı ve
deposu bulunan ve sunucu içi uç noktalar üzerinden erişilen altı uzun ömürlü servis.

* İyi, çünkü her bileşen kendi başına yerleştirilir, yeniden başlatılır ve ölçeklenir.
* İyi, çünkü bileşen başına süreç yalıtımı açıktır.
* Kötü, çünkü çevrimdışı bir sunucuda bir süpervizör ve her sınır için bir erişilebilirlik bağımlılığı ve
  bir ağ kenarı eklenir — ADR-0001'in zaten tartıp bir kenara koyduğu dağıtım modeli ve burada değil,
  ADR-0001 ile ADR-0006'nın sahip olduğu bir ayak izi sorusu.
* Kötü, çünkü R6'nın tek çalışma alanı kökü altı depoya dönüşür; ADR-0001 R4'ün karşı çıktığı bağlaşım
  tam olarak budur.
* Kötü, çünkü kimlik doğrulama bu durumda arayüzün yanı sıra altı servis sınırına da uygulanır
  (DSM-DVE req 3); bu da bir gereksinimi gereksiz yere genişletir.

### Taşınabilir bileşen başına paketler

Her bileşen kendi virtualenv'ini ve kendi çalışma alanını getirir; paylaşılan bir kök ve tek bir komut
yoktur.

* İyi, çünkü her bileşen tamamen kendi kendine yeter ve kendi başına taşınabilir.
* Nötr, çünkü çevrimdışı teslim yine de çalışır — altı kez.
* Kötü, çünkü tek bir giriş noktası olmadığından Artım 0'ın tek `dsm` gösteriminin çalıştıracağı bir şey yoktur.
* Kötü, çünkü çalışma alanı altıya bölünür; dolayısıyla MDG'nin yazdığı bir Model Kurulum Verisi dosyası,
  SMM'nin baktığı yerde değildir — ADR-0001 R4'ün ortadan kaldırdığı bağlaşım.
* Kötü, çünkü altısının da paylaştığı bir bağımlılık altı kez teslim edilir ve sürümlenir.

## Ek Bilgiler

* [ADR Yol Haritası](roadmap.tr.md): bu kayıt için §2, kararın verildiği artım için §3, izlediği
  gereksinimler için §5; bu ADR kesişen (cross-cutting) bir karardır ve §5'te belirtildiği gibi §5'e satır eklemez.
* Kaynak konfigürasyonu için [SRS](../../requirements/SRS.tr.md) DSM-MDG req 4 ve çalışma alanının
  barındırdığı yapıtlar için DSM-MDG req 2, 19 ve DSM-SMM req 15;
  bu kuralların dayandığı proje yapısı için [SDP](../../plan/SDP.tr.md) §4 ve teknoloji yığını için
  §5.
* İlgili ADR'ler: R4 çalışma alanı kökünü ve R7 ayak izini bu ADR'nin tamamladığı ADR-0001; bu ADR'nin
  referans verdiği ancak asla saklamadığı kimlik bilgilerini tutan ADR-0004; giriş noktasının sunduğu API
  olan ADR-0003; yapılandırılmış kaynakların ürettiği Model Kurulum Verisi olan ADR-0005; işlem, bulgu ve
  köken kayıtlarının ve kayıt saklamanın sahibi olan yürütme, eşzamanlılık ve kayıtlar kararı ADR-0006.
* Şu durumlarda yeniden ele alınmalıdır: DSM'nin birden fazla sunucuda çalışması veya bir bileşenin kendi
  sunucusuna yerleştirilmesi gerektiğinde (bu, R7'nin ayak izini değiştirir ve ADR-0001 R7'yi yeniden açar);
  çalışma zamanında bir paket dizini veya yapıt deposu erişilebilir hâle geldiğinde (bu, R1 ve R3'ü gevşetir);
  konfigürasyonun birçok sunucu genelinde merkezi olarak yönetilmesi gerektiğinde (bu, R4'ün tek `dsm.ini`
  dosyasını aşar); kayıt hacmi R8'in çalıştırma başına dosyalarının ötesinde döndürme (rotation) gerektirdiğinde;
  ya da hedef manylinux x86_64 üzerinde CPython 3.9 olmadığında (bu, R3'ün wheelhouse etiketlerini değiştirir).
