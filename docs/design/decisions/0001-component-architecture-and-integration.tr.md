🇬🇧 [English](0001-component-architecture-and-integration.md)

# ADR-0001: Bileşen mimarisi ve entegrasyon

| Alan | Değer |
|---|---|
| Durum | Kabul Edildi |
| Tarih | 2026-12-07 |
| Karar Verenler | — |
| Danışılanlar | — |
| İzlenebilirlik | DSM-MDG req 1; DSM-SCG req 7; DSM-ADM req 2–3; DSM-SMM req 16–17; DSM-DVE req 1–2; tüm bileşen sınırlarını kesen ([ADR Yol Haritası §5](roadmap.tr.md#5-gereksinim-kapsamı)) |
| Çözdüğü Maddeler | — |
| Son Karar Tarihi | 2026-09-07, Artım 0 ([ADR Yol Haritası §3](roadmap.tr.md#3-karar-takvimi)) |
| Yerine Geçtiği | — |

<!-- Esas metin İngilizce dosyadır; Türkçe çevirisi aynı klasördeki NNNN-title.tr.md dosyasıdır ve aynı pull request içinde güncellenir. Gereksinimlere SRS'teki numaralandırmayla atıf yapılır: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Bağlam ve Problem Tanımı

DSM CSCI, tek bir çevrimdışı teslimat olarak sunulan altı bileşenden oluşur ([SRS Tablo 1](../../requirements/SRS.tr.md)).
SRS, bileşenler arasındaki her aktarımı bir gereksinim olarak tanımlar — MDG model oluşturmaya
aktarılabilecek veri üretir (DSM-MDG req 1), SCG ADM'ye aktarılmak üzere sentetik veri hazırlar
(DSM-SCG req 7), ADM girdilerini FDM'den ve SCG'den alır (DSM-ADM req 2–3), SMM Temel Sistem
Modelini ve ona bağlı Analitik Değerlendirme Verisini DVE'nin kullanımına sunar
(DSM-SMM req 16–17) ve DVE altı bileşenden dördüyle etkileşir (DSM-DVE req 1–2) — ancak bir
bileşenin iç yapısının nasıl olacağını ya da bir sınırın nasıl aşılacağını belirtmez. Artım 1'den
itibaren her artım bu sorunun cevabı üzerine inşa edilir.

**Soru:** her bileşenin iç yapısı nasıl olmalıdır ve bileşenler birbirlerine veriyi nasıl
aktarmalıdır?

## Karar Etkenleri

* Çevrimdışı bir hedef sunucu: çalışma zamanında hiçbir paket dizinine, mesaj aracısına, servis
  kayıt defterine veya servis ağına (service mesh) erişilemez ([SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını)).
* Her artım için temiz kurulmuş bir sistem üzerinde gösterilen, gösterilebilir tek bir sistem
  ([SDP §2](../../plan/SDP.tr.md#2-artımlı-geliştirme-planı)).
* Her yapıtın (artefact) projesine, platformuna ve sistem sürümüne kadar izlenebilir olması ve onu
  üreten çalıştırmadan çok sonra da okunabilmesi (DSM-MDG req 14, 19; DSM-SMM req 15; DSM-SCG req 5).
* Analitik Değerlendirme Verisinin Temel Sistem Modelinden ayrılabilir tutulması (DSM-SMM req 13)
  ve modelin doğrulama ve analiz tarafından değiştirilmeden bırakılması (DSM-DVE req 15).
* Her biri diğer beş bileşen kurulu olmadan ve hiçbir harici kaynağa erişilmeden test
  edilebilmesi gereken altı gereksinim kümesi ([SDP §5](../../plan/SDP.tr.md#5-teknoloji-yığını)).
* Kullanıcı arayüzü kadar bir derleme aracının veya komut satırının da sürebileceği, çalıştırmaların
  birbirinden bağımsız olduğu bir sınır (DSM-DVE req 50, 54).
* Bileşen başına bir dağıtım paketi (distribution) ve bir çevrimdışı wheelhouse
  ([SDP §4](../../plan/SDP.tr.md#4-proje-yapısı)); dolayısıyla her bileşene eklenen bir bağımlılık,
  her bileşene eklenen bir teslim yüküdür.

## Değerlendirilen Seçenekler

* Katmanlı bileşenler, her biri ayrı bir dağıtım paketi, cepheler (façade) ve sürümlü yapıtlar üzerinden entegrasyon.
* Bileşenlerin dahili modül sınırları olduğu tek bir yekpare derleme.
* Bileşen başına bir servis, her sınırın bir ağ API çağrısı olması.
* Paylaşılan bir çekirdek dağıtım paketi ve bileşenler arasında olayları taşıyan bir mesaj aracısı.

## Karar Sonucu

Seçilen seçenek: "Katmanlı bileşenler, her biri ayrı bir dağıtım paketi, cepheler ve sürümlü
yapıtlar üzerinden entegrasyon", çünkü SDP §4'teki bileşen başına teslimi ve altı bağımsız test
takımını çevrimdışı tek bir sunucu üzerinde koruyan, her aktarımı bir operatörün okuyabileceği,
saklayabileceği ve yeniden oynatabileceği bir yapıt olarak tutan — izlenebilirlik gereksinimlerinin
aktarımlardan istediği de tam olarak budur — ve her sınır için tam olarak tek bir sözleşme
belirlerken süreç yerleşimini açık bırakan tek seçenektir.

### Kurallar

Kurallar, herhangi birine değil CSCI'nin tüm bileşenlerine yönelik yükümlülüklerdir ve bir
bileşen nerede çalışırsa çalışsın geçerlidir.

* **R1 Katmanlama.** Her bileşen, bağımlılıkları içe doğru yönelen dört katmana sahip olmalıdır:
  `adapters` katmanı `ports` katmanını gerçekleştirir, `services` yalnızca `ports` katmanına bağımlıdır
  ve `domain` kendisi dışındaki hiçbir şeye bağımlı değildir. Bir kompozisyon kökü adaptörleri
  servislere bağlar ve hiçbir katman dışa doğru uzanmaz ([SDP §4](../../plan/SDP.tr.md#4-proje-yapısı)).
* **R2 Genel yüzey.** Bir bileşen tek bir cephe sunmalıdır: yayımlanan işlemleri, yayımladıklarının
  sözleşme tipleri ve konfigürasyonu. Bileşen dışındaki hiçbir şey onun iç yapısını içe aktarmaz
  veya nesnelerini oluşturmaz; bunu kompozisyon kökü yapar.
* **R3 Sözleşme sahipliği.** Bir yapıtın veya bir okuma yüzeyinin üreticisi onun sözleşmesinin —
  şema, tipler ve beyan edilen hatalar — sahibidir ve her tüketici bunu üreticinin cephesinden alır.
  Paylaşılan bir sözleşme paketi yoktur: iki bileşenin ihtiyaç duyduğu bir tip, onu üreten bileşene
  aittir. Bağımlılıklar veri akışı boyunca aşağı yönde ilerler, DVE herhangi bir bileşene erişebilir
  ve hiçbir bağımlılık döngüsüne izin verilmez.
* **R4 Yapıt aktarımı.** Her aşağı yönlü sınır, bir kez yazılan, asla yerinde düzenlenmeyen ve
  değiştirilmek yerine yeni bir çalıştırmayla geçersiz kılınan bir yapıt aktarmalıdır. Yapıt kendini
  tanımlar: üreticisini, üreten çalıştırmayı, ait olduğu proje, platform ve sistem sürümünü, üretim
  zamanını ve uyduğu sözleşmenin sürümünü belirtir
  (DSM-MDG req 19; DSM-SMM req 15; DSM-SCG req 5; DSM-FDM req 3). Yapıt, bu bağlam ve bu çalıştırma
  ile adreslenen bir çalışma alanı altında saklanır ve tüketici ona yalnızca üreticinin depo portu
  üzerinden erişir; kullanmadan önce onu — bağlam eşleşmesi dahil — sözleşmeye göre denetler
  (DSM-SMM req 3; DSM-FDM req 5; DSM-ADM req 5–6).
* **R5 Okuma yüzeyleri.** Bir tüketicinin aktarım olmaksızın okuması gereken şey, üretici üzerinde
  salt okunur bir porttur ve bu port ona giden tek yoldur: DVE, Temel Sistem Modeline ve ona bağlı
  Analitik Değerlendirme Verisine SMM'nin depolaması üzerinden değil, her zaman SMM'nin portu
  üzerinden erişir (DSM-SMM req 16–17). Doğrulama ve analiz modele hiçbir şey yazmaz (DSM-DVE req 15),
  analitik veri modelden ayrılabilir kalır (DSM-SMM req 13) ve kullanıcının yapısal değişiklikleri
  modelden türetilen bir çalışma modeline uygulanır (DSM-DVE req 17).
* **R6 Hata sözleşmesi.** Bir hata, bir sınırı ya üreticinin beyan ettiği hata tiplerinden biri
  olarak ya da yapıtın içinde, nedeni, kaynağı ve üreticinin onu gözlemlediği zamanı taşıyan bir hata
  kaydı olarak geçmelidir (DSM-MDG req 12, 16, 18). Tüketici aldığını kendi kaydedilen veya
  kullanıcıya görünen yanıtına çevirir (DSM-DVE req 8, 47); bir hatayı teşhis etmek için üreticinin
  iç yapısını incelemez.
* **R7 Yerleşim.** Bir sınırın sözleşmesi bir süreç değil, onun cephesi ve yapıt deposudur.
  Yayımlanan bir işlem, serileştirilebilir girdi alan ve bir sonuç ile ilerleme bilgisi döndüren tek
  bir çağrı olarak tanımlanır; böylece aynı sınır tek bir süreçte, çağıranın başlattığı bir süreçte
  veya sunucu içi (host-local) bir sınır üzerinden karşılanır. Bir işlemin nerede ve nasıl çalışacağı
  ADR-0002'nin ve ADR-0006'nın kararıdır.
* **R8 Test sınırı.** Her bileşenin test takımı, başka hiçbir bileşen kurulu olmadan ve hiçbir harici
  kaynağa erişilmeden, kendi servislerini kendi portlarının sahteleri (fake) üzerinde çalıştırmalıdır;
  böylece başarısız olan bir takım kendi bileşenini işaret eder.
* **R9 Adlandırma.** "Bileşen", SRS Tablo 1'deki altı derleme bileşeninden biri anlamına gelir.
  DSM-SMM req 6.4'teki Bilgisayar Yazılım Bileşeni, modelde bir *CSC düğümüdür*: bir derleme bileşeni
  asla doğruladığı modelde bir düğüm değildir.

**Tablo 1. Bileşen sınırları**

| Sınır | Yayımlanan | Erişim biçimi | Sözleşme sahibi | İçeriğe karar veren |
|---|---|---|---|---|
| dört harici kaynak → MDG | harici sistem | portunun arkasındaki MDG adaptörü (DSM-MDG req 2) | MDG | ADR-0005 |
| MDG → SMM | Model Kurulum Verisi | MDG'nin depo portu üzerinden yapıt (DSM-MDG req 19; DSM-SMM req 2) | MDG | ADR-0005 |
| SCG → ADM | sentetik veri | SCG'nin depo portu üzerinden yapıt (DSM-SCG req 7; DSM-ADM req 3) | SCG | ADR-0010 |
| FDM → ADM | Sistem Saha Kayıtları | FDM'nin depo portu üzerinden yapıt (DSM-ADM req 2) | FDM | ADR-0009 |
| ADM → SMM | Analitik Değerlendirme Verisi | ADM'nin depo portu üzerinden yapıt (DSM-ADM req 4; DSM-SMM req 10) | ADM | ADR-0009 |
| SMM → DVE | ona bağlı veriyle birlikte Temel Sistem Modeli | SMM üzerinde salt okunur port (DSM-SMM req 16–17) | SMM | ADR-0007 |
| her bileşen → DVE | yayımlanan işlemler ve konfigürasyon | bileşenin cephesi (DSM-DVE req 1–2) | ilgili bileşen | ADR-0003 |

### Sonuçlar

* İyi, çünkü bir bileşenin iç yapısı bir uyumluluk yüzeyi değildir: R1 ve R2 korunduğu sürece bir
  bileşen cephesinin arkasında değiştirilebilir.
* İyi, çünkü her aktarım bir operatörün okuyabileceği, saklayabileceği ve yeniden oynatabileceği bir
  dosyadır; izlenebilirlik gereksinimleri, üreten çalıştırma sona erdikten sonra bu şekilde karşılanır.
* İyi, çünkü altı test takımı bağımsız kalır; böylece bir artımdaki başarısızlık kendi bileşenini
  işaret eder.
* İyi, çünkü R7 süreç yerleşimini, sunucu düzenini ve işçi sayısını değişmeye açık bırakır:
  ADR-0002 ve ADR-0006 kararları hiçbir sınıra dokunmaz.
* Kötü, çünkü bileşenler tek bir çalışma alanını paylaşır; dolayısıyla sunucu altısı için de tek bir
  kök çözümlemelidir — bu, ADR-0002'ye ait bir konfigürasyon satırıdır.
* Kötü, çünkü bir dosya yazıldıktan çok sonra okunur; dolayısıyla her yapıt sözleşmesi, yapıtın
  içinde kendine ait bir sürüm taşır (R4).
* Kötü, çünkü sözleşmenin üreticiye ait olması, bir sözleşme değişikliğini üreticinin ve onu içe
  aktaran her tüketicinin koordineli bir sürümü hâline getirir (R3).
* Kötü, çünkü bir yapıt bildirim taşımaz: tamamlanma ve durum, ADR-0006'nın DSM-DVE req 6, 13–14 ve
  50'ye karşı borçlu olduğu başka bir mekanizmanın işidir.
* Kötü, çünkü R5, SMM'yi DVE'nin kritik yolunda tutar: model portu olmadan DVE'nin doğrulama
  yapacağı hiçbir şey yoktur.

**Takip çalışması.** Her bileşen ilk commit'inden itibaren uyumlu olmalıdır ve uyum, ilgili artımın
Tasarım paragrafında ([SDP §2](../../plan/SDP.tr.md#2-artımlı-geliştirme-planı)) denetlenir. SDP
§4'ün düzen paragrafı R1 ve R2'den ayrışırsa, SDP bu ADR'nin kabulüyle aynı pull request içinde
düzeltilir. Bu ADR kritik tasarım aşamasına ertelenmiş hiçbir maddeyi çözmez; dolayısıyla
[ADR Yol Haritası §4](roadmap.tr.md#4-kritik-tasarım-aşaması-kaydı) içinde hiçbir şey çözüldü olarak işaretlenmez.

### Doğrulama

Bileşenler arası bir içe aktarma veya yeni bir sınır ekleyen her pull request için bir gözden
geçirme kontrol listesi maddesi:

* içe aktarma yalnızca diğer bileşenin cephesine erişir (R2);
* bağımlılık aşağı yönlüdür ve döngü oluşturmaz (R3);
* her sözleşme tipi kendi üreticisinde bulunur (R3);
* yeni bir yapıt sınırı bir depo portu üzerinden yazılır ve okunur, yapıt ise bağlamını, üreticisini,
  üreten çalıştırmayı ve sözleşme sürümünü belirtir (R4);
* bir okuma yüzeyi bir porttur, asla depolama erişimi değildir (R5).

Artım 0'ın kabul ölçütleri aynı yapıyı diğer taraftan tamamlar: SDP §4'te adı geçen her dağıtım
paketi, ona ilk ihtiyaç duyan artım tarafından oluşturulur ve var olduğu andan itibaren çevrimdışı
kurulur ve kendi test takımını çalıştırır.

## Seçeneklerin Artıları ve Eksileri

### Katmanlı bileşenler, her biri ayrı bir dağıtım paketi, cepheler ve sürümlü yapıtlar üzerinden entegrasyon

SDP §4'ün dört katmanında bileşen başına bir dağıtım paketi, tek içe aktarma yüzeyi olarak bir cephe,
aşağı yönde yapıt dosyaları ve canlı okunması gereken her şey için salt okunur bir port.

* İyi, çünkü her sınırın tam olarak tek bir adlandırılmış sözleşmesi vardır ve onun sahibi üreticidir.
* İyi, çünkü çevrimdışı teslim SDP §5'in tarif ettiği gibi kalır: bileşen başına bir wheelhouse ve
  hedef sunucuda çalıştırılacak hiçbir aracı, kayıt defteri veya süpervizör yoktur.
* İyi, çünkü bir yapıt, bir operatör ve çalıştırma sırasında orada bulunmayan bir gözden geçirici
  tarafından okunabilen, saklanmış bir kanıttır.
* Nötr, çünkü yapıtların yine de bir sürüme ihtiyacı vardır ve sürüm, dosya sisteminin sağladığı bir
  şey değil, içerikle ilgili bir kuraldır.
* Kötü, çünkü hiçbir sınır bildirim yapmaz: bir tüketici bir aktarımın tamamlandığını ya kendisine
  söylenerek ya da yeniden sorarak öğrenir (ADR-0006).

### Bileşenlerin dahili modül sınırları olduğu tek bir yekpare derleme

Altı bileşenin tek bir dağıtım paketinin altı paketi olarak yer alması, her aktarımın bir fonksiyon çağrısı olması.

* İyi, çünkü tek bir derleme, tek bir wheelhouse vardır ve sınırda serileştirme yoktur.
* Nötr, çünkü altı SRS bileşeni paketler olarak ayırt edilebilir kalır; böylece gereksinim
  yapısı korunur.
* Kötü, çünkü SDP §4'ün bileşen başına dağıtım paketinden ve wheelhouse'undan ve R8'in istediği altı
  bağımsız test takımından vazgeçilir.
* Kötü, çünkü dahili bir içe aktarma bir sözleşme değildir: hiçbir şey bir bileşenin diğerinin iç
  yapısını okumasını engellemez; dolayısıyla R3'ün bağlanacağı bir yüzey yoktur.

### Bileşen başına bir servis, her sınırın bir ağ API çağrısı olması

Altı yerel uç noktada altı süreç; her aktarım bir istek, her okuma yüzeyi bir rota.

* İyi, çünkü her bileşen kendi başına yerleştirilebilir, yeniden başlatılabilir ve ölçeklenebilir.
* İyi, çünkü bir sınır açıktır ve ağ üzerinde gözlemlenebilir.
* Kötü, çünkü çevrimdışı sunucu, DSM-DVE req 7'nin kullanıcıya zaten borçlu olduğu erişilebilirlik
  ekranına ek olarak bir süpervizör, altı port ve her kenar için bir erişilebilirlik bağımlılığı kazanır.
* Kötü, çünkü izlenebilirlik gereksinimlerinin dayandığı saklanan yapıtlar yanıtlara dönüşür:
  operatörün okuyabileceği dosyanın yerini başarılı olması gereken bir çağrı alır.
* Kötü, çünkü kimlik doğrulama ve yetkilendirme bu durumda kullanıcı arayüzünün yanı sıra altı servis
  sınırına da uygulanır; bu da DSM-DVE req 3'ü hiçbir gereksinim gerektirmediği hâlde genişletir.

### Paylaşılan bir çekirdek ve bir mesaj aracısı

Paylaşılan tipleri ve şemaları barındıran ortak bir dağıtım paketi ve bileşenler arasındaki olayların
bir aracı üzerinden iletilmesi.

* İyi, çünkü bileşenlerin birbirlerinin cephelerini bilmesi gerekmez ve bir üretici tek bir yayınla
  birden fazla tüketiciye ulaşabilir.
* Nötr, çünkü çalışma alanı yapıtları, olayı tüketen bileşen hangisiyse onun tarafından yine de
  yazılabilir.
* Kötü, çünkü aracı, hiçbir gereksinimin istemediği bir bileşen ve çevrimdışı bir sunucuda teslim
  edilecek, yapılandırılacak ve çalıştırılacak bir şey daha demektir.
* Kötü, çünkü paylaşılan bir çekirdek, her bileşeni hiçbir bileşenin sahibi olmadığı bir sürüme
  bağımlı kılar; R3'ün ortadan kaldırdığı bağlaşım tam olarak budur.
* Kötü, çünkü bir olay saklanan bir kayıt taşımaz: gereksinimlerin istediği bağlam ve kanıtın yine de
  bir yere yazılması gerekir.

## Ek Bilgiler

* [ADR Yol Haritası](roadmap.tr.md): bu kayıt için §2, kararın verildiği artım için §3, çözmediği
  ertelenmiş maddeler için §4, izlediği gereksinimler için §5.
* İzlenen gereksinimler için [SRS](../../requirements/SRS.tr.md) §1–§6;
  bu kuralların dayandığı proje yapısı için [SDP](../../plan/SDP.tr.md) §4 ve teknoloji yığını
  için §5.
* İlgili ADR'ler, dosyaları oluşturulana kadar tanımlayıcılarıyla anılır: R4'ün varsaydığı tek çalışma
  alanı kökünün sahibi ADR-0002; Tablo 1'in son satırının DVE tarafı ADR-0003; Model Kurulum Verisi
  dosyasının içeriği ADR-0005; tamamlanma ve durumu borçlu olan yürütme, eşzamanlılık ve kayıtlar
  ADR-0006; çizge şeması, depo ve R5'in model portu ADR-0007; Analitik Değerlendirme Verisi ve Sistem
  Saha Kayıtları ADR-0009; sentetik verinin içeriği ADR-0010.
* Şu durumlarda yeniden ele alınmalıdır: bir bileşenin kendi sunucusunda çalışması veya diğerlerinden
  bağımsız ölçeklenmesi gerektiğinde (bu, R5'in portunu R7'nin zaten izin verdiği bir sınırın ötesine
  taşır); DSM-FDM req 6 ile belirlenen kapasitede yapıt hacmi veya boyutu dosya aktarımını darboğaz
  hâline getirdiğinde; yedinci bir bileşen ortaya çıktığında (bu, R3'ün paylaşılan çekirdek olmaması
  kuralını yeniden açar); ya da harici bir sistemin bir yapıtı doğrudan tüketmesi gerektiğinde (bu,
  yapıtın üreticisinin şemayı DSM dışında yayımlamasını gerektirir).
