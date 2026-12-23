🇬🇧 [English](STATUS.md)

# SRS Gereksinim Durumu

**Tanım:** Bu doküman, [SRS.tr.md](SRS.tr.md) dokümanındaki her gereksinimin uygulama durumunun
tarihli bir anlık görüntüsüdür; her gereksinim 🟢 **Tamamlandı**, 🟡 **Kısmi** (bir notla) veya
⚪ **Uygulanmadı** olarak işaretlenmiştir. *Gereksinim* sütunu SRS metnini eksiksiz alıntılar. Maddeli bir
gereksinimin maddeleri, maddelerin kendi durumlarını taşıdığı durum (DSM-MDG req 2) dışında,
gereksinimin altında satır içine yerleştirilir: bu durumda üst satır yalnızca giriş cümlesini korur ve her madde bir alt satırdır.
*Not* sütunu, **Kısmi** bir gereksinimde neyin hâlâ eksik olduğunu belirtir veya **Tamamlandı** satırına açıklama ekler.

**Anlık görüntü tarihi:** 2026-12-24 · **Esas kaynak:** [BACKLOG.tr.md](../plan/BACKLOG.tr.md)
hikâye durumları ve gereksinim izleri (§4–§6); Tamamlandı olarak işaretlenen her gereksinim için `mdg/` ve `dve/`
koduyla çapraz kontrol edilmiştir; kasıtlı bir yer tutucu adaptörden (aşağıda) gelen içerik bir eksiklik
değildir ve bir gereksinimin durumunu düşürmez. İş listesi, sürümü başlamamış işler için `Planned`
ve `Not started` durumlarını kullanır; her ikisi de burada tek bir **Uygulanmadı** durumudur.

**Türetme:** Tamamlandı olarak işaretlenen bir hikâye, sahip olduğu her gereksinimi Tamamlandı olarak işaretler;
Kısmi olarak işaretlenen bir hikâye, notunu notun ilgili olduğu gereksinim(ler)e atfeder ve notun ilgilendirmediği
gereksinimler Tamamlandı olur. Alt gereksinimlerinin durumu farklılık gösteren bir üst gereksinim
(DSM-MDG req 2) yalnızca tümü Tamamlandı ise Tamamlandı, hiçbiri başlamamışsa Uygulanmadı,
aksi hâlde Kısmi olur. Her satır, gereksinimin sahibi olan hikâyeyi belirtir; böylece her durum
denetlenebilir.

**Yer tutucu adaptörler:** Artım 1'e ait dört MDG adaptörü, canlı bir harici kaynak yerine geliştirme
tohum verisinden yanıt verir — `mdg/src/mdg/adapters/source_data/` altındaki `ansible_repo_parser.py`, `system_repo_parser.py`,
`message_file_parser.py` ve `type_support_parser.py` —
ve model çizgesi üretilmiş dört öznitelik ekler: her uygulamada `priority` ve `hotstandby`
(`mdg/src/mdg/domain/model_setup_data_graph.py`), her konuda (topic) ise QoS değerlerinden geçici bir
formülle türetilen `frequency` ve `criticality` (`mdg/src/mdg/domain/source_data.py`). Yerine geçtikleri maddeler
ADR-0005'i beklerken amaçlanan uygulama budur; dolayısıyla içeriği bir yer tutucudan geldiği için hiçbir gereksinim
açık tutulmaz; bu tür bir **Tamamlandı** satırı, *Not* sütununda kısa bir
yer tutucu açıklaması taşır. LDAP dizin servisi
(`dve/src/dve/adapters/ldap_directory_service.py`) tek istisnadır: DSM-DVE req 3, kapsamı belirlenmiş yetkilendirmelere
sahip tanımlı bir LDAP dizin servisi istemektedir; bu nedenle servisin sabit kullanıcı kümesi
ve uygulanmayan rolleri bir yer tutucu değil, açık bir eksikliktir.

**Tablo 1. Durum Özeti**

| Bileşen | 🟢 Tamamlandı | 🟡 Kısmi | ⚪ Uygulanmadı | Toplam |
|---|---:|---:|---:|---:|
| DSM-MDG | 11 | 8 | 1 | 20 |
| DSM-SCG | 0 | 0 | 7 | 7 |
| DSM-FDM | 0 | 0 | 6 | 6 |
| DSM-ADM | 0 | 0 | 6 | 6 |
| DSM-SMM | 0 | 0 | 20 | 20 |
| DSM-DVE | 4 | 6 | 44 | 54 |
| **TOPLAM** | **15** | **14** | **84** | **113** |

---

## 1. Model Veri Üretici (DSM-MDG)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, Dijital Sistem Modelinin oluşturulmasına esas teşkil eden verinin kontrollü, izlenebilir, doğrulanabilir biçimde üretilmesini ve model oluşturma süreçlerine aktarılabilmesini sağlayan bir Model Veri Üretici (DSM-MDG) bileşenine sahip olmalıdır. | 🟢 Tamamlandı | Yer tutucu ayrıştırıcı içeriği ve üretilmiş öznitelikler kasıtlıdır. | S1.1-07 |
| 2 | DSM-MDG, Model Kurulum Verisi üretimi amacıyla en az aşağıdaki harici veri kaynaklarına erişebilmeli ve bu kaynaklardan elde edilen veriyi kontrollü, izlenebilir biçimde yönetmelidir: *aşağıdaki 2.1–2.4 maddeleri*. | 🟡 Kısmi | 2.3 uygulanmadı; 2.1, 2.2 ve 2.4 tamamlandı. | S1.1-02 – S1.1-05 |
| 2.1 | Sistem konfigürasyon yönetimi veritabanı. | 🟢 Tamamlandı | — | S1.1-02 |
| 2.2 | Sistem yazılım birimleri ve kurulum betikleri kaynak kod deposu. | 🟢 Tamamlandı | — | S1.1-03 |
| 2.3 | Sistem Yazılım Birimleri Paket Deposu. | ⚪ Uygulanmadı | — | S1.1-04 |
| 2.4 | Sistem Ağ Topolojisi Veri Kaynağı. | 🟢 Tamamlandı | Ansible deposu ayrıştırıcısı kasıtlı yer tutucudur; hangi dosyaların nasıl okunacağı ADR-0005'i beklemektedir. | S1.1-05 |
| 3 | DSM-MDG, sistem ağ topolojisi verisini aşağıdaki yöntemlerden biriyle elde edebilmelidir:<br>1. Kaynak kod deposunda bulunan Ansible deposundan otomatik olarak,<br>2. Ağ topolojisini tanımlayan bir dosyanın kullanıcı tarafından yüklenmesi yoluyla. | 🟡 Kısmi | Topoloji dosyası yükleme yok; otomatik yol kasıtlı yer tutucudur (ADR-0005). | S1.1-05 |
| 4 | DSM-MDG, her veri kaynağı için kaynak türünün, kaynak adının, erişim yönteminin, bağlantı adresinin ve bağlantı için gereken kullanıcı bilgilerinin kullanıcı tarafından tanımlanmasını veya seçilmesini sağlamalıdır. | 🟡 Kısmi | Kullanıcı yalnızca adresleri ve kimlik bilgilerini tanımlar; kaynak adı ve erişim yöntemi `dve.ini` dosyasından gelir. | S1.1-01 |
| 5 | DSM-MDG, kullanıcı tarafından tanımlanan veya seçilen veri kaynağı bağlantı konfigürasyonlarını kaydetmelidir. | ⚪ Uygulanmadı | Kaynak konfigürasyonu kaydedilmez, oturum bazında tutulur. | S1.1-01 |
| 6 | DSM-MDG, veri edinim işlemlerini proje bilgisi, platform bilgisi ve sistem sürüm numarası ile ilişkilendirerek yürütmelidir. | 🟢 Tamamlandı | — | S1.1-02 |
| 7 | DSM-MDG, güncel proje bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir. | 🟢 Tamamlandı | — | S1.1-02 |
| 8 | DSM-MDG, seçilen projeye ait platform bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir. | 🟢 Tamamlandı | — | S1.1-02 |
| 9 | DSM-MDG, seçilen proje ve platforma ait sistem sürüm bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir. | 🟢 Tamamlandı | — | S1.1-02 |
| 10 | DSM-MDG, konfigürasyon yönetimi veritabanından elde edilen sistem sürüm bilgileri içinde hâlihazırda yürürlükte olan sürüm bilgisini işaretlemelidir. | 🟢 Tamamlandı | — | S1.1-02 |
| 11 | DSM-MDG, seçilen proje, platform ve sürüm bilgisine göre sistem ortamında çalışacak yazılım birimlerinin ad ve sürüm bilgisini "Yazılım Birimi Sürüm Envanteri" olarak kaydetmelidir. | 🟢 Tamamlandı | — | S1.1-06 |
| 12 | DSM-MDG, hedef ortama kurulum için değerlendirilen yazılım biriminin aday sürümünü, seçilen sistem sürümünde tanımlı diğer yazılım birimi sürümleriyle birlikte kullanarak Yazılım Birimi Sürüm Envanterini güncellemeli ve kaydetmelidir. | 🟢 Tamamlandı | — | S1.1-06 |
| 13 | DSM-MDG, konfigürasyon yönetimi veritabanından elde edilen veride eksiklik, erişim hatası veya format uyumsuzluğu tespit ettiğinde veri edinim sürecini hata durumuyla işaretlemelidir. | 🟡 Kısmi | Sistem hiyerarşisi verisi olmayan bir birim hata durumuyla işaretlenmez. | S1.1-02 |
| 14 | DSM-MDG, Yazılım Birimi Sürüm Envanteri kapsamındaki yazılım birimlerinin kaynak kodlarına, kurulum betiklerine ve konfigürasyon dosyalarına kaynak kod deposu aracılığıyla erişmeli ve bunları sisteme aktarmalıdır. | 🟢 Tamamlandı | Edinilecek birimler, sistem deposunun düğümlere atadığı birimlerdir; bir kütüphane modele onu kullanan uygulamalar üzerinden girer. | S1.1-03 |
| 15 | DSM-MDG, kaynak kod deposundan elde edilen her dosya için dosya adını, dosya yolunu, paket/sürüm bilgisini ve güncelleme zaman damgasını kaydetmelidir. | 🟡 Kısmi | Dosya kaydı yalnızca zorunlu dosyalar için tutulur ve zaman damgası dosyanın güncellenme zamanı değil, edinim zamanıdır. | S1.1-03 |
| 16 | DSM-MDG, kaynak kod deposundan elde edilmesi zorunlu olan dosyalardan herhangi birinin eksik olması durumunda veri edinim sürecini "eksik veri" durumuyla raporlamalıdır. | 🟢 Tamamlandı | Zorunlu dosya kümesi (birim başına bir `Makefile` ve bir konu manifestosu) ADR-0005'e kadar geçicidir. | S1.1-03 |
| 17 | DSM-MDG, kaynak kod deposundan elde edilen dosyalarda erişim, yetkilendirme veya bütünlük hatası oluşması durumunda ilgili hatayı görüntülemeli ve kaydetmelidir. | 🟡 Kısmi | Hatalı biçimlendirilmiş bir manifest veya çalıştırmayı durduran bir hata dosyaya kaydedilmez. | S1.1-03 |
| 18 | DSM-MDG, alınan veya kullanıcı tarafından yüklenen tüm kaynak veriler için model oluşturma kapsamında zorunlu alan varlığı kontrolü gerçekleştirmelidir. | 🟡 Kısmi | Kontrol yalnızca beş kayıt türünü kapsar. | S1.1-08 |
| 19 | DSM-MDG, kontrolden geçemeyen her veri için hata nedenini, kaynak adını, kaynak türünü, ilişkili proje/platform bilgisini ve hata zamanını kaydetmelidir. | 🟢 Tamamlandı | — | S1.1-07 |
| 20 | DSM-MDG, doğrulama kontrollerinden geçen kaynak veriyi model oluşturma sürecine aktarılmak üzere hazırlamalı ve Model Kurulum Verisi dosyası olarak kaydetmelidir. | 🟡 Kısmi | Zorunlu alan kontrolünden geçemeyen kaynak veri hata olarak kaydedilir, ancak yine de dosyaya yazılır; yer tutucu ayrıştırıcı içeriği ve üretilmiş öznitelikler kasıtlıdır. | S1.1-07 |

## 2. Senaryo Üretici (DSM-SCG)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, saha kayıtlarına ihtiyaç duymadan, kullanıcı tarafından belirlenen senaryo girdilerine dayalı olarak sentetik veri üretebilen bir Senaryo Üretici (DSM-SCG) bileşenine sahip olmalıdır. | ⚪ Uygulanmadı | — | S4.1-02 |
| 2 | DSM-SCG, ayrıntıları kritik tasarım aşamasında belirlenecek sistem genelindeki tüm simülasyon süreçleri için veri kaynağı görevi görmeli ve simülasyon süreçlerinde kullanılacak sentetik veriyi üretmelidir. | ⚪ Uygulanmadı | — | S4.1-04 |
| 3 | DSM-SCG, senaryo üretimi için gerekli olan senaryo kapsamının, senaryo türünün, zaman aralığının, veri yoğunluğunun ve üretilecek veri türlerinin kullanıcı tarafından belirlenmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S4.1-01 |
| 4 | DSM-SCG, kullanıcı girdilerine dayalı olarak, yazılım birimlerinin kullandığı konu/mesaj veri şemasına, alan adlandırmasına ve değer aralığı kısıtlarına uygun, eşdeğer yapıda sentetik veri üretebilmelidir. | ⚪ Uygulanmadı | — | S4.1-02 |
| 5 | DSM-SCG, üretilen sentetik veriyi senaryo adı, üretim zamanı, ilişkili proje bilgisi, platform bilgisi ve sistem sürüm numarası ile birlikte kaydetmelidir. | ⚪ Uygulanmadı | — | S4.1-03 |
| 6 | DSM-SCG, sentetik verinin üretiminde kullanılan kullanıcı girdilerini izlenebilir biçimde kaydetmelidir. | ⚪ Uygulanmadı | — | S4.1-03 |
| 7 | DSM-SCG, üretilen sentetik veriyi Analitik Veri Yöneticisi bileşenine aktarılmak üzere hazırlamalıdır. | ⚪ Uygulanmadı | — | S4.1-05 |

## 3. Saha Verisi Yöneticisi (DSM-FDM)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, sistemin kurulu olduğu platformlardan sistem veri kayıt mekanizması aracılığıyla elde edilen sistem veri kayıtlarını ve telemetri verisini "Sistem Saha Kayıtları" olarak merkezi biçimde depolamak ve yönetmek amacıyla bir Saha Verisi Yöneticisine (DSM-FDM) sahip olmalıdır. | ⚪ Uygulanmadı | — | S5.1-01 |
| 2 | DSM-FDM, sistem saha ortamından elde edilen telemetri ve sistem veri kayıtlarının kullanıcı tarafından Saha Verisi Yöneticisine kontrollü, izlenebilir biçimde yüklenmesini sağlamalı; yüklenen kayıtları ilgili proje bilgisi, platform bilgisi ve sistem sürüm numarası ile ilişkilendirerek kaydetmelidir. | ⚪ Uygulanmadı | — | S5.1-02 |
| 3 | DSM-FDM, yüklenen Sistem Saha Kayıtlarını kayıt kaynağı, yükleme zamanı ve ilişkili proje, platform ve sistem sürüm bilgisi ile birlikte izlenebilir biçimde kaydetmelidir. | ⚪ Uygulanmadı | — | S5.1-03 |
| 4 | DSM-FDM, mevcut Sistem Saha Kayıtlarının kullanıcı tarafından proje, platform, sistem sürümü, kayıt kaynağı veya yükleme zamanı gibi ölçütlere göre listelenmesini, aranmasını ve seçilmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S5.1-04 |
| 5 | DSM-FDM, yükleme sırasında tespit edilen format uyumsuzluğu, bütünlük hatası veya eksik alan durumlarını raporlamalı ve kaydetmelidir. | ⚪ Uygulanmadı | — | S5.1-05 |
| 6 | DSM-FDM, ayrıntıları kritik tasarım aşamasında belirlenecek disk kapasitesine sahip depolama donanımı üzerinde çalışmalıdır. | ⚪ Uygulanmadı | — | S5.1-06 |

## 4. Analitik Veri Yöneticisi (DSM-ADM)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, analiz, doğrulama ve simülasyon süreçlerinde kullanılacak Analitik Değerlendirme Verisinin kontrollü, izlenebilir, doğrulanabilir biçimde hazırlanmasını ve Temel Sistem Modeline aktarılabilmesini sağlayan bir Analitik Veri Yöneticisi (DSM-ADM) bileşenine sahip olmalıdır. | ⚪ Uygulanmadı | — | S4.2-02 |
| 2 | DSM-ADM, Analitik Değerlendirme Verisinin hazırlanmasında kullanılacak Sistem Saha Kayıtlarını Saha Verisi Yöneticisinden elde edebilmelidir. | ⚪ Uygulanmadı | — | S5.2-01 |
| 3 | DSM-ADM, Senaryo Üretici tarafından üretilen sentetik veriyi Analitik Değerlendirme Verisinin oluşturulması için gerekli veri olarak elde edebilmelidir. | ⚪ Uygulanmadı | — | S4.2-01 |
| 4 | DSM-ADM, Sistem Saha Kayıtlarını veya Senaryo Üretici tarafından sağlanan sentetik veriyi işlemeli, uygun biçimde ilişkilendirmeli ve ayrıntıları kritik tasarım aşamasında belirlenecek Analitik Değerlendirme Verisini üretmeli; bu veri ardından Temel Sistem Modeline iletilmelidir. | ⚪ Uygulanmadı | Sentetik yol R4'te, saha yolu R5'te. | S4.2-02, S5.2-01 |
| 5 | DSM-ADM, Sistem Saha Kayıtlarında format uyumsuzluğu veya okunamayan veri tespit edilmesini raporlamalı ve kaydetmelidir. | ⚪ Uygulanmadı | — | S5.2-02 |
| 6 | DSM-ADM, Senaryo Üretici tarafından sağlanan sentetik veride format uyumsuzluğu, okunamayan veri veya eksik alan tespit edilmesini raporlamalı ve kaydetmelidir. | ⚪ Uygulanmadı | — | S4.2-03 |

## 5. Sistem Modeli Yöneticisi (DSM-SMM)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, Model Kurulum Verisini kullanarak sistemin yapısal ve ilişkisel gösterimini düğüm-ilişki yapısında oluşturan; Analitik Değerlendirme Verisini modeldeki ilgili sistem varlıkları ve bunlar arasındaki bağlantılarla eşleştirerek statik analiz, doğrulama ve simülasyon süreçlerinde kullanılabilir hâle getiren bir Sistem Modeli Yöneticisi (DSM-SMM) bileşenine sahip olmalıdır. | ⚪ Uygulanmadı | — | S2.1-01 |
| 2 | DSM-SMM, Model Veri Üretici bileşeni tarafından üretilen Model Kurulum Verisini girdi olarak kabul edebilmelidir. | ⚪ Uygulanmadı | — | S2.1-01 |
| 3 | DSM-SMM, Temel Sistem Modelinin oluşturulmasından önce Model Kurulum Verisi üzerinde format, şema, bütünlük ve zorunlu alan kontrolleri gerçekleştirmelidir. | ⚪ Uygulanmadı | — | S2.1-01 |
| 4 | DSM-SMM, kontrollerden geçen Model Kurulum Verisini düğüm-ilişki tabanlı bir Temel Sistem Modeline dönüştürmelidir. | ⚪ Uygulanmadı | — | S2.1-02 |
| 5 | DSM-SMM, Temel Sistem Modelini ilgili proje, platform ve sistem sürüm bilgisi ile ilişkilendirerek oluşturmalıdır. | ⚪ Uygulanmadı | — | S2.1-02 |
| 6 | DSM-SMM, Model Kurulum Verisinde bulunan en az aşağıdaki yapısal sistem varlıklarını düğüm-ilişki yapısında düğüm olarak temsil etmelidir:<br>1. Sistem,<br>2. Yazılım Segmenti,<br>3. Bilgisayar Yazılım Konfigürasyon Birimi (CSCI),<br>4. Bilgisayar Yazılım Bileşeni (CSC),<br>5. Bilgisayar Yazılım Birimi (CSU),<br>6. Rol,<br>7. Konu,<br>8. Mesaj,<br>9. Operatör Konsolu ve İşlemci Birimleri,<br>10. Ağ bileşenleri,<br>11. Ara Katman Yazılımı Servisleri,<br>12. Haberleşme Teknolojilerine ait Servisler. | ⚪ Uygulanmadı | — | S2.1-03, S2.1-04 |
| 7 | DSM-SMM, yapısal sistem varlıkları arasındaki en az aşağıdaki ilişki türlerini düğüm-ilişki yapısında ilişki olarak temsil etmelidir:<br>1. Operatör Konsolu ve İşlemci Birimleri üzerinde çalışma,<br>2. Ara Katman Yazılımı ve Haberleşme Servislerini kullanma,<br>3. Veri yayınlama,<br>4. Veri tüketme,<br>5. Bir kütüphaneye veya yazılım birimine bağımlı olma,<br>6. Bir yazılım biriminin bir role atanması. | ⚪ Uygulanmadı | — | S2.1-05 |
| 8 | DSM-SMM, sistemin yazılım birimlerine ait işlemci çekirdeği tahsisini (CPU tahsisi), işletim sistemi ayarlarını ve çalışma zamanı ortamı konfigürasyonlarını (JVM vb.) düğüm-ilişki yapısı üzerinde sorgulanabilir öznitelikler olarak temsil etmelidir. | ⚪ Uygulanmadı | — | S2.1-06 |
| 9 | DSM-SMM, Temel Sistem Modelinin oluşturulması sırasında tespit edilen eksik varlık ve geçersiz ilişki hatalarını raporlamalı ve kaydetmelidir. | ⚪ Uygulanmadı | — | S2.1-07 |
| 10 | DSM-SMM, Analitik Veri Yöneticisi bileşeni tarafından üretilen Analitik Değerlendirme Verisini girdi olarak kabul edebilmelidir. | ⚪ Uygulanmadı | — | S5.3-01 |
| 11 | DSM-SMM, Analitik Değerlendirme Verisini ilgili proje, platform, sistem sürümü ve Temel Sistem Modeli ile ilişkilendirmeli; verideki kayıt, telemetri ve sentetik veriyi ilgili düğüm ve ilişkilerle eşleştirmeli ve düğüm-ilişki yapısına bağlamalıdır. | ⚪ Uygulanmadı | — | S5.3-01 |
| 12 | DSM-SMM, Analitik Değerlendirme Verisinin Sistem Saha Kayıtları kullanılarak mı yoksa Senaryo Üretici tarafından sağlanan sentetik veri kullanılarak mı üretildiğine ilişkin bilgiyi korumalıdır. | ⚪ Uygulanmadı | — | S5.3-02 |
| 13 | DSM-SMM, Analitik Değerlendirme Verisini Temel Sistem Modelindeki düğüm ve ilişkileri değiştirmeden modele bağlamalı ve Temel Sistem Modeli verisi ile Analitik Değerlendirme Verisinin birbirinden ayrılabilir kalacak biçimde yönetilmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S5.3-03 |
| 14 | DSM-SMM, Analitik Değerlendirme Verisinde karşılığı bulunamayan düğüm veya ilişki kayıtlarını raporlamalı ve kaydetmelidir. | ⚪ Uygulanmadı | — | S5.3-04 |
| 15 | DSM-SMM, oluşturulan Temel Sistem Modeli için kullanılan Model Kurulum Verisi dosyasını, model oluşturma zamanını, proje bilgisini, platform bilgisini, sistem sürüm numarasını ve model durumunu kaydetmelidir. | ⚪ Uygulanmadı | — | S2.1-07 |
| 16 | DSM-SMM, Temel Sistem Modelini Tasarım Doğrulama Motoru bileşeninin kullanımına sunmalıdır. | ⚪ Uygulanmadı | — | S2.1-08 |
| 17 | DSM-SMM, Tasarım Doğrulama Motoru bileşeninin düğümlere, ilişkilere ve bunlarla ilişkilendirilmiş Analitik Değerlendirme Verisine erişmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S2.1-08 |
| 18 | DSM-SMM, aynı Temel Sistem Modeli üzerinde birden fazla kullanıcı oturumu tarafından eşzamanlı olarak gerçekleştirilen okuma/yazma işlemlerini model bütünlüğünü veya sorgu sonuçlarının tutarlılığını bozmadan ele almalıdır. | ⚪ Uygulanmadı | — | S2.1-09 |
| 19 | DSM-SMM, üretim dağıtım hattındaki işlemleri ve sayısı kritik tasarım aşamasında belirlenecek kullanıcıların analiz ve simülasyon işlemlerini, işlemlerin birbirini etkilemesini önleyerek eşzamanlı ve birbirinden bağımsız olarak yürütmelidir. | ⚪ Uygulanmadı | — | S2.1-10 |
| 20 | DSM-SMM, hedef ortama kurulum için değerlendirilen yazılım biriminin aday sürümünü hedef sistem sürümündeki diğer yazılım birimleriyle birlikte kullanarak işleme özgü yeni bir Temel Sistem Modeli oluşturmalıdır. | ⚪ Uygulanmadı | — | S2.1-10 |

## 6. Tasarım Doğrulama Motoru (DSM-DVE)

| No | Gereksinim | Durum | Not | Hikâye |
|---|---|---|---|---|
| 1 | DSM, kullanıcının sistem bileşenleriyle doğrudan etkileşime girmesini ve model üzerinde tasarım doğrulama, statik analiz ve değerlendirme işlemleri gerçekleştirmesini sağlayan bir Tasarım Doğrulama Motoru (DSM-DVE) bileşenine sahip olmalıdır. | 🟡 Kısmi | Bileşen, Model Kurulum Verisi işlemleri üzerinde bir kullanıcı arayüzü ve API'dir; doğrulama ve analiz R2–R7 ile gelir. | S1.2-01 |
| 2 | DSM-DVE, Model Veri Üretici, Senaryo Üretici, Analitik Veri Yöneticisi ve Sistem Modeli Yöneticisi bileşenleriyle etkileşime girebilmelidir. | 🟡 Kısmi | Etkileşime girilebilecek yalnızca MDG mevcuttur; SMM R2'de, SCG ve ADM R4–R5'te gelir. | S1.2-01 |
| 3 | DSM-DVE, sisteme erişmek isteyen kullanıcıların kullanıcı adı ve parola bilgilerini tanımlı bir LDAP dizin servisi aracılığıyla doğrulamalı ve yalnızca kimlik doğrulamasını başarıyla tamamlayan kullanıcıların yetkileri kapsamında sisteme erişmesine izin vermelidir. | 🟡 Kısmi | Dizin servisi tanımlı bir LDAP değil, sabit bir kullanıcı kümesidir; roller uygulanmaz. | S1.2-01 |
| 4 | DSM-DVE, işlem yapılacak proje, platform ve sistem sürümünün kullanıcı tarafından seçilmesini sağlamalı ve proje ve platform için hâlihazırda yürürlükte olan sistem sürümünü ayırt edici biçimde görüntülemelidir. | 🟢 Tamamlandı | — | S1.2-02 |
| 5 | DSM-DVE, seçilen proje, platform ve sistem sürümüne ait Model Kurulum Verisi dosyalarını kullanıcıya listelemeli ve kullanılacak dosyanın kullanıcı tarafından seçilmesini sağlamalıdır. | 🟢 Tamamlandı | — | S1.2-03 |
| 6 | DSM-DVE, kullanıcının Model Kurulum Verisi üretim sürecini başlatmasını ve sürecin durumunu devam ediyor, başarılı veya başarısız durumlarından biri olarak izlemesini sağlamalıdır. | 🟢 Tamamlandı | — | S1.2-04 |
| 7 | DSM-DVE, kullanılan tüm veri kaynaklarının erişilebilirlik durumunu kullanıcıya sürekli ve izlenebilir biçimde görüntülemelidir. | 🟡 Kısmi | Erişilebilirlik sürekli değil, yalnızca bir kaynak bağlandığında kontrol edilir. | S1.2-05 |
| 8 | DSM-DVE, Model Kurulum Verisi üretimi sırasında tespit edilen eksik veri, erişim, yetkilendirme, format veya bütünlük hatalarını kullanıcıya görüntülemelidir. | 🟢 Tamamlandı | — | S1.2-06 |
| 9 | DSM-DVE, kullanıcının seçilen Model Kurulum Verisini kullanarak Temel Sistem Modelini oluşturma sürecini başlatmasını ve işlemin sonucunu başarılı veya başarısız durumlarından biri olarak izlemesini sağlamalıdır. | ⚪ Uygulanmadı | — | S2.2-01 |
| 10 | DSM-DVE, Analitik Değerlendirme Verisinin oluşturulmasında kullanılacak veri kaynağının kullanıcı tarafından aşağıdaki seçeneklerden biri olarak belirlenmesini sağlamalıdır:<br>1. Sistem Saha Kayıtları,<br>2. Senaryo Üretici tarafından sağlanan sentetik veri. | ⚪ Uygulanmadı | R4'te req 10.2 ve R5'te req 10.1 olarak bölünmüştür. | S4.3-01, S5.4-01 |
| 11 | DSM-DVE, Sistem Saha Kayıtlarının kullanılacağı durumda kullanılacak kayıtların kullanıcı tarafından seçilmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S5.4-02 |
| 12 | DSM-DVE, sentetik verinin kullanılacağı durumda senaryo kapsamı, senaryo türü, zaman aralığı, veri yoğunluğu ve üretilecek veri türlerine ilişkin girdilerin kullanıcı tarafından belirlenmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S4.3-02 |
| 13 | DSM-DVE, kullanıcının sentetik veri üretim sürecini başlatmasını ve takip etmesini ve üretim sırasında oluşan hataları görüntülemesini sağlamalıdır. | ⚪ Uygulanmadı | — | S4.3-03 |
| 14 | DSM-DVE, kullanıcının Analitik Değerlendirme Verisi üretim sürecini başlatmasını ve takip etmesini ve üretim sırasında oluşan hataları görüntülemesini sağlamalıdır. | ⚪ Uygulanmadı | — | S4.3-03 |
| 15 | DSM-DVE, tasarım doğrulama ve analiz işlemlerini Temel Sistem Modelindeki düğüm ve ilişkileri değiştirmeden gerçekleştirmelidir. | ⚪ Uygulanmadı | — | S3.1-01 |
| 16 | DSM-DVE, Temel Sistem Modeline bağlanan Analitik Değerlendirme Verisi ile ilişkili proje, platform ve sistem sürüm bilgisini kullanıcıya görüntülemeli ve verideki kayıt, telemetri ve sentetik verinin düğüm ve ilişkilerle eşleşme durumunu raporlamalıdır. | ⚪ Uygulanmadı | — | S5.4-03 |
| 17 | DSM-DVE, kullanıcının Temel Sistem Modelinden türetilen bir çalışma modeli üzerinde, yapısal bütünlüğünü bozmadan, düğüm ekleme/çıkarma, ilişki ekleme/çıkarma ve düğüm/ilişki özniteliklerini güncelleme gibi yapısal değişiklikler gerçekleştirmesini sağlamalı ve güncellenen çalışma modeli üzerinde tasarım doğrulama ve analiz işlemlerinin yürütülmesini sağlamalıdır. | ⚪ Uygulanmadı | — | S3.2-01 |
| 18 | DSM-DVE, Analitik Değerlendirme Verisi kullanmadan yalnızca Temel Sistem Modeli üzerinde analiz gerçekleştirebilmelidir. | ⚪ Uygulanmadı | — | S3.1-02 |
| 19 | DSM-DVE, Temel Sistem Modeli üzerinde sistem varlıkları arasındaki yapısal bağımlılıkların, haberleşme bağlantılarının ve çalışma zamanı ortamı ilişkilerinin analizini gerçekleştirebilmelidir. | ⚪ Uygulanmadı | — | S3.1-02 |
| 20 | DSM-DVE, Temel Sistem Modeli üzerinde konu veri iletimi hizmet kalitesi parametrelerinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalı ve en az aşağıdaki parametrelere ilişkin uyumsuzlukları tespit etmelidir:<br>1. Kalıcılık (Durability),<br>2. Güvenilirlik (Reliability),<br>3. Yaşam Süresi (Lifespan),<br>4. İletim Önceliği (Transport Priority). | ⚪ Uygulanmadı | — | S3.1-03 |
| 21 | DSM-DVE, Temel Sistem Modeli üzerinde konu veri yayıncısı ve veri tüketicisi eşleşmelerini doğrulamalı ve en az aşağıdaki uyumsuzlukları tespit etmelidir:<br>1. Veri yayıncısı olmayan bir konu,<br>2. Veri tüketicisi olmayan bir konu,<br>3. Aynı adla tanımlanmış olup içerik tanımları birbirinden farklı olan konular. | ⚪ Uygulanmadı | — | S3.1-04 |
| 22 | DSM-DVE, Temel Sistem Modeli üzerinde, kritik tasarım aşamasında belirlenecek haberleşme servisleri aracılığıyla yürütülen ara katman yazılımı dışı haberleşmelerde kaynak, hedef, mesaj ve haberleşme yönü bilgilerinin karşılıklı tutarlılığını doğrulamalıdır. | ⚪ Uygulanmadı | — | S3.1-05 |
| 23 | DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerinin Operatör Konsolu ve İşlemci Birimleri arasındaki dağılımının kritik tasarım aşamasında belirlenecek yük dengeleme kurallarına uygunluğunu analiz etmelidir. | ⚪ Uygulanmadı | — | S3.1-06 |
| 24 | DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerine yapılan işlemci çekirdeği tahsisinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalı ve en az aşağıdaki uyumsuzlukları tespit etmelidir:<br>1. Bir İşlemci Birimi üzerinde tahsis edilen toplam çekirdek sayısının mevcut çekirdek kapasitesini aşması,<br>2. Aynı çekirdeklerin birden fazla uygulamaya çakışacak biçimde tahsis edilmesi,<br>3. Yüksek performansla çalışması gereken uygulamalara ayrılmış çekirdek tahsis edilmemesi. | ⚪ Uygulanmadı | — | S3.1-06 |
| 25 | DSM-DVE, Temel Sistem Modeli üzerinde işlemci/konsol birimlerinde çalışan işletim sistemi ayarlarının kritik tasarım aşamasında belirlenecek kurallara ve yapılan işlemci çekirdeği tahsisine uygunluğunu denetlemelidir. | ⚪ Uygulanmadı | — | S3.1-06 |
| 26 | DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerinin çalışma zamanı ortamı konfigürasyonlarındaki bellek tahsis parametrelerinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalıdır. | ⚪ Uygulanmadı | — | S3.1-06 |
| 27 | DSM-DVE, Temel Sistem Modeli üzerinde işlemci çekirdeği tahsisi, işletim sistemi ayarları ve çalışma zamanı ortamı konfigürasyonları arasındaki tutarsızlıklardan kaynaklanan, kaynak çekişmesine ve darboğazlara yol açabilecek durumları tespit etmelidir. | ⚪ Uygulanmadı | — | S3.1-06 |
| 28 | DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimleri arasındaki döngüsel bağımlılıkları tespit etmelidir. | ⚪ Uygulanmadı | — | S3.1-07 |
| 29 | DSM-DVE, Temel Sistem Modeli üzerinde Temel Sistem Modeli içindeki düğümler arasındaki kopuk, eksik, geçersiz veya eşleşmemiş yapısal ilişkileri tespit etmelidir. | ⚪ Uygulanmadı | — | S3.1-07 |
| 30 | DSM-DVE, Temel Sistem Modeli üzerinde kritik tasarım aşamasında belirlenecek mimari kuralları ihlal eden tasarım örüntülerini tespit etmelidir. | ⚪ Uygulanmadı | — | S3.1-07 |
| 31 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak analiz gerçekleştirebilmelidir. | ⚪ Uygulanmadı | — | S6.1-01 |
| 32 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak düğümler arasındaki mesaj akış yönünü, mesaj sayısını, veri hacmini ve mesajlaşma sıklığını analiz etmelidir. | ⚪ Uygulanmadı | — | S6.1-02 |
| 33 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak bir düğümün veya ilişkinin devre dışı kalmasının Temel Sistem Modeli üzerindeki etkilerini değerlendirebilmelidir. | ⚪ Uygulanmadı | — | S6.1-02 |
| 34 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak tasarım zamanı trafik analizi gerçekleştirebilmeli ve simülasyon içinde oluşturulan yük koşullarının sistem varlıkları ve ilişkiler üzerindeki etkileri kapsamında en az aşağıdaki durumları değerlendirebilmelidir:<br>1. Konu/Mesaj yoğunluğunda artış,<br>2. Konu/Mesaj yayınlama veya tüketme davranışında değişiklik. | ⚪ Uygulanmadı | — | S6.1-03 |
| 35 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak simülasyon içinde oluşturulan arıza, yük, haberleşme kesintisi veya bant genişliği daralması koşullarının bağımlı düğümlere yayılımını belirlemeli; doğrudan veya dolaylı olarak etkilenen düğümleri/ilişkileri ve etkinin izlediği yayılım yolunu tespit etmelidir. | ⚪ Uygulanmadı | — | S6.1-04 |
| 36 | DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak, gerçekleştirilecek simülasyon sonucunda en yüksek kaynak kullanımına veya en yoğun mesajlaşmaya sahip sistem varlıklarını belirlemeli ve bunları kullanıcıya özet değerlendirme göstergeleri olarak sunmalıdır. | ⚪ Uygulanmadı | — | S6.1-05 |
| 37 | DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak analiz gerçekleştirebilmelidir. | ⚪ Uygulanmadı | — | S6.2-01 |
| 38 | DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak Temel Sistem Modeli üzerinde özellikle en az aşağıdaki konularda analiz gerçekleştirebilmelidir:<br>1. Çalışma ve sağlık durumu,<br>2. İşlemci, bellek, depolama ve ağ kullanım değerleri,<br>3. Hata, uyarı, yeniden başlatma ve zaman aşımı bilgileri,<br>4. Mesaj akış yönü, mesaj sayısı, veri hacmi ve mesajlaşma sıklığı,<br>5. Haberleşme gecikmesi, mesaj kaybı ve başarılı iletim oranları,<br>6. Konu yayınlama ve tüketme faaliyetleri. | ⚪ Uygulanmadı | — | S6.2-01 – S6.2-03 |
| 39 | DSM-DVE, Model Kurulum Verisindeki düğüm ve ilişkileri, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisinde gözlemlenen çalışma zamanı sistem varlıkları ve ilişkileriyle karşılaştırmalı ve en az aşağıdaki durumları tespit etmelidir:<br>1. Model Kurulum Verisinde bulunan ancak çalışma zamanı verisinde gözlemlenmeyen sistem varlıkları ve ilişkiler,<br>2. Model Kurulum Verisinde bulunmayan ancak çalışma zamanı verisinde gözlemlenen sistem varlıkları ve ilişkiler,<br>3. Model Kurulum Verisi ile çalışma zamanı verisi arasında uyumsuzluk gösteren sistem varlıkları ve ilişkiler. | ⚪ Uygulanmadı | — | S6.3-01 |
| 40 | DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisinde bulunan düğüm ve ilişkilerle ilişkili olay kayıtlarını analiz etmelidir. | ⚪ Uygulanmadı | — | S6.2-04 |
| 41 | DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak, analiz sonucunda en yüksek kaynak kullanımına veya en yoğun mesajlaşmaya sahip sistem varlıklarını belirlemeli ve bunları kullanıcıya özet değerlendirme göstergeleri olarak sunmalıdır. | ⚪ Uygulanmadı | — | S6.2-04 |
| 42 | DSM-DVE, tasarım doğrulama ve analiz sonuçlarını kritik tasarım aşamasında belirlenecek kurallara/metriklere göre "uygun" veya "uygun değil" sınıflarından biri olarak sınıflandırmalıdır. | ⚪ Uygulanmadı | — | S3.2-02 |
| 43 | DSM-DVE, kullanıcının düğüm-ilişki yapısı üzerinde bir sistem varlığını veya ilişkiyi aramasını; sonuçları tür, proje, platform, sistem sürümü veya yazılım birimi bilgisine göre filtrelemesini; görsel yakınlaştırma, uzaklaştırma, kaydırma ve düğüm/ilişki seçimi ile öznitelik görüntüleme işlemlerini gerçekleştirmesini sağlamalıdır. | 🟡 Kısmi | Gezinme işlemleri Model Kurulum Verisi dosyası üzerinde mevcuttur; Temel Sistem Modeli ve filtreleri eksiktir. | S2.2-02 |
| 44 | DSM-DVE, analiz sonuçlarında tespit edilen her bulguyu kullanıcıya en az aşağıdaki bilgilerle birlikte sunmalıdır:<br>1. Bulgu tanımlayıcısı,<br>2. Bulgu türü,<br>3. Bulgu açıklaması,<br>4. Etkilenen sistem varlığı veya ilişki,<br>5. İlgili doğrulama kuralı veya kabul ölçütü,<br>6. Bulguyu destekleyen veri veya kanıt,<br>7. Bilgilendirme, düşük, orta, yüksek veya kritik seviyelerinden biri olarak ifade edilen bulgu önem seviyesi. | ⚪ Uygulanmadı | — | S3.2-03 |
| 45 | DSM-DVE, aynı işlem kapsamında tespit edilen ilişkili bulgular arasındaki neden-sonuç ilişkisini kaydetmeli ve kullanıcıya görüntülemelidir. | ⚪ Uygulanmadı | — | S3.2-04 |
| 46 | DSM-DVE, kullanıcının bulguları işlem türüne, değerlendirme sonucuna, bulgu türüne, önem seviyesine, projeye, platforma, sistem sürümüne veya etkilenen düğümlere göre sıralamasını ve filtrelemesini sağlamalıdır. | ⚪ Uygulanmadı | — | S3.2-05 |
| 47 | DSM-DVE, bir tasarım doğrulama, analiz veya simülasyon işlemi sırasında oluşan hata nedenini, işlemin kesintiye uğradığı aşamayı ve hata zamanını kaydetmelidir. | ⚪ Uygulanmadı | — | S3.2-06 |
| 48 | DSM-DVE, simülasyon işlemlerinde kullanılan senaryo adını, senaryo girdilerini, veri üretim zamanını ve ilişkili proje, platform ve sistem sürüm bilgisini kaydedebilmelidir. | ⚪ Uygulanmadı | — | S6.4-01 |
| 49 | DSM-DVE, tasarım doğrulama, analiz ve simülasyon sonuçlarına ilişkin özet veya ayrıntılı sistem raporunu ayrıntıları kritik tasarım aşamasında belirlenecek dışa aktarılabilir bir dosya formatında üretmeli ve raporların en az aşağıdaki bilgileri içermesini sağlamalıdır:<br>1. Proje bilgisi,<br>2. Platform bilgisi,<br>3. Sistem sürüm bilgisi,<br>4. Kullanılan Temel Sistem Modeli,<br>5. Kullanılan Analitik Değerlendirme Verisi ve veri kaynağı,<br>6. İşlem tanımlayıcısı ve işlem türü,<br>7. İşlem başlangıç ve bitiş zamanı,<br>8. Değerlendirme sonucu,<br>9. Tespit edilen bulgular,<br>10. Etkilenen düğümler ve ilişkiler,<br>11. Önem seviyeleri,<br>12. Bulgulara ilişkin ek bilgiler. | ⚪ Uygulanmadı | — | S7.2-02 |
| 50 | DSM-DVE, kullanıcı arayüzleri aracılığıyla yapılan analiz taleplerini Derleme Otomasyon Araçları ve Komut Satırı Arayüzü (CLI) aracılığıyla da kabul etmeli; devam eden işlemlere ilişkin durum bilgisini sisteme erişen kullanıcılara ve otomasyon istemcilerine (ör. Jenkins) sunmalı ve analiz işlemlerinin eşzamanlı ve birbirinden bağımsız olarak yürütülmesini sağlamalıdır. | 🟡 Kısmi | Web API'si ve durumu izlenen, eşzamanlı çalışan, bağımsız olarak takip edilen işlemler Model Kurulum Verisi üretimi üzerinde mevcuttur; `dsm` komutu yalnızca sunucuyu başlatır; komut satırından yapılan talepler, derleme aracı giriş noktası ve analiz talepleri eksiktir. | S7.2-01 |
| 51 | DSM-DVE, bir yazılım biriminin hedef ortama kurulum uygunluğunu en az aşağıdaki değerlendirme başlıkları altında analiz etmelidir:<br>1. Yapısal ve mimari uygunluk,<br>2. Arayüz, konu ve haberleşme uygunluğu,<br>3. Bağımlılık ve entegrasyon uygunluğu,<br>4. Kaynak ve performans yeterliliği. | ⚪ Uygulanmadı | — | S7.1-02 – S7.1-05 |
| 52 | DSM-DVE, kurulum uygunluk değerlendirmesinde kullanılan her kontrol kuralını kural tanımlayıcısı, değerlendirme başlığı, önem seviyesi, ağırlık değeri, kabul ölçütü ve engelleme durumu ile tanımlamalı; kural sonuçlarına ait uygunluk kategorilerini ve puanlama yöntemini ayrıntıları kritik tasarım aşamasında belirlenecek biçimde sınıflandırmalı ve puanlamalıdır. | ⚪ Uygulanmadı | — | S7.1-01 |
| 53 | DSM-DVE, kritik önem seviyesine sahip bir bulgu veya değerlendirme profilinde engelleyici olarak tanımlanmış bir kontrol kuralının ihlalini tespit ettiğinde, hedef ortam için kurulum sonucunu genel uygunluk puanından bağımsız olarak "uygun değil" olarak belirlemeli ve üretim dağıtım hattının devam etmesini engelleyen karar bilgisini otomasyon istemcisine iletmelidir. | ⚪ Uygulanmadı | — | S7.1-06 |
| 54 | DSM-DVE, üretim dağıtım hattı kapsamında bir veya daha fazla yazılım birimi için başlatılan kurulum uygunluk değerlendirmelerini birbirinden bağımsız işlem tanımlayıcıları kullanarak yürütmeli; her yazılım birimi için ayrı uygunluk puanını, puan sınıfını, engelleyici bulguları ve kurulum kararını ve ayrıca toplu işlem sonucunu otomasyon istemcisine makine tarafından işlenebilir bir formatta sunmalıdır. | ⚪ Uygulanmadı | — | S7.1-07 |

---

## Bu Anlık Görüntünün Güncel Tutulması

Bir hikâyenin **Durum** bilgisini
[BACKLOG.tr.md §4](../plan/BACKLOG.tr.md) içinde güncelleyen pull request, sahip olduğu gereksinim satırlarını ve buradaki özet
tablosunu [BACKLOG.tr.md §7](../plan/BACKLOG.tr.md) uyarınca günceller. Anlık görüntü tarihi ve kod
çapraz kontrol notu, her sürüm durumu değişikliğinde yenilenir
([BACKLOG.tr.md §6](../plan/BACKLOG.tr.md)).
