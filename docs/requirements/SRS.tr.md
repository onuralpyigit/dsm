🇬🇧 [English](SRS.md)

# Yazılım Gereksinimleri Spesifikasyonu (SRS)

**Tanım:** Dijital Sistem Modeli; sistem uygulamalarını fiilen çalıştırmadan, sistemin yapısal ve ilişkisel mimarisini düğüm-ilişki gösterimiyle modelleyen, mimari dijital ikiz yaklaşımıyla geliştirilmiş statik bir dijital sistem modelidir. Bu modelde yazılım birimleri, ara katman yazılımı ve haberleşme servisleri, işlemci/konsol birimleri, konular ve mesajlar gibi sistem varlıkları düğüm olarak; bunlar arasındaki bağımlılık, yayınlama ve tüketme ilişkileri ise ilişki olarak temsil edilir. Modelin davranışsal analiz boyutu, bileşenlerin çalıştırılmasıyla değil; saha kayıtlarından veya senaryo üreticiden türetilen Analitik Değerlendirme Verisinin bu model üzerine bindirilmesiyle sağlanır.

**Tablo 1. SRS Gereksinim Dağılımı**

| No | Bileşen | Kısaltma | Gereksinim Sayısı |
|---|---|---|---|
| 1 | Model Veri Üretici | DSM-MDG | 20 |
| 2 | Senaryo Üretici | DSM-SCG | 7 |
| 3 | Saha Verisi Yöneticisi | DSM-FDM | 6 |
| 4 | Analitik Veri Yöneticisi | DSM-ADM | 6 |
| 5 | Sistem Modeli Yöneticisi | DSM-SMM | 20 |
| 6 | Tasarım Doğrulama Motoru | DSM-DVE | 54 |
| **TOPLAM** | | | **113** |

**Amaç:** Modelin temel amacı mimari doğrulamadır. Bu kapsamda yapısal/döngüsel bağımlılıklar, yayıncı/tüketici eşleşmeleri, konu hizmet kalitesi (QoS) parametrelerinin uygunluğu, sistemde bulunan donanımın kapasite uygunluğu (CPU çekirdek sayısı, RAM boyutu, ağ bant genişliği vb.) ve mimari kuralları ihlal eden tasarım örüntüleri tasarım aşamasında statik olarak denetlenir. Mimari doğrulama, tasarımda öngörülen mimari ile saha verisinde gözlemlenen çalışma zamanı yapısı arasındaki sapmaların (mimari sapma (architectural drift)) tespit edilmesini de kapsar. Mimari doğrulamaya ek olarak model, varsayımsal senaryo analizlerine de olanak tanır; kullanıcı, yapısal bütünlüğü bozmadan düğüm/ilişki ekleyerek/çıkararak veya öznitelikleri değiştirerek deneysel tasarım yapıları oluşturabilir. Bu varsayımsal senaryolarda bir varlığın devre dışı kalması, mesaj yoğunluğunun artması veya bant genişliğinin daralması gibi durumların bağımlı varlıklara yayılımı ve mimari üzerindeki etkileri analitik olarak değerlendirilir. Böylece Dijital Sistem Modeli, tasarım kararlarının ve değişikliklerin mimari sonuçlarını, yazılım birimleri hedef ortama kurulmadan önce öngörmeyi amaçlayan tekrarlanabilir bir doğrulama ortamı sağlar.

---

## 1. Model Veri Üretici

1. DSM, Dijital Sistem Modelinin oluşturulmasına esas teşkil eden verinin kontrollü, izlenebilir, doğrulanabilir biçimde üretilmesini ve model oluşturma süreçlerine aktarılabilmesini sağlayan bir Model Veri Üretici (DSM-MDG) bileşenine sahip olmalıdır.

2. DSM-MDG, Model Kurulum Verisi üretimi amacıyla en az aşağıdaki harici veri kaynaklarına erişebilmeli ve bu kaynaklardan elde edilen veriyi kontrollü, izlenebilir biçimde yönetmelidir:
   1. Sistem konfigürasyon yönetimi veritabanı,
   2. Sistem yazılım birimleri ve kurulum betikleri kaynak kod deposu,
   3. Sistem Yazılım Birimleri Paket Deposu,
   4. Sistem Ağ Topolojisi Veri Kaynağı,

3. DSM-MDG, sistem ağ topolojisi verisini aşağıdaki yöntemlerden biriyle elde edebilmelidir:
   1. Kaynak kod deposunda bulunan Ansible deposundan otomatik olarak,
   2. Ağ topolojisini tanımlayan bir dosyanın kullanıcı tarafından yüklenmesi yoluyla.

4. DSM-MDG, her veri kaynağı için kaynak türünün, kaynak adının, erişim yönteminin, bağlantı adresinin ve bağlantı için gereken kullanıcı bilgilerinin kullanıcı tarafından tanımlanmasını veya seçilmesini sağlamalıdır.

5. DSM-MDG, kullanıcı tarafından tanımlanan veya seçilen veri kaynağı bağlantı konfigürasyonlarını kaydetmelidir.

6. DSM-MDG, veri edinim işlemlerini proje bilgisi, platform bilgisi ve sistem sürüm numarası ile ilişkilendirerek yürütmelidir.

7. DSM-MDG, güncel proje bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir.

8. DSM-MDG, seçilen projeye ait platform bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir.

9. DSM-MDG, seçilen proje ve platforma ait sistem sürüm bilgisini konfigürasyon yönetimi veritabanından elde edebilmelidir.

10. DSM-MDG, konfigürasyon yönetimi veritabanından elde edilen sistem sürüm bilgileri içinde hâlihazırda yürürlükte olan sürüm bilgisini işaretlemelidir.

11. DSM-MDG, seçilen proje, platform ve sürüm bilgisine göre sistem ortamında çalışacak yazılım birimlerinin ad ve sürüm bilgisini "Yazılım Birimi Sürüm Envanteri" olarak kaydetmelidir.

12. DSM-MDG, hedef ortama kurulum için değerlendirilen yazılım biriminin aday sürümünü, seçilen sistem sürümünde tanımlı diğer yazılım birimi sürümleriyle birlikte kullanarak Yazılım Birimi Sürüm Envanterini güncellemeli ve kaydetmelidir.

13. DSM-MDG, konfigürasyon yönetimi veritabanından elde edilen veride eksiklik, erişim hatası veya format uyumsuzluğu tespit ettiğinde veri edinim sürecini hata durumuyla işaretlemelidir.

14. DSM-MDG, Yazılım Birimi Sürüm Envanteri kapsamındaki yazılım birimlerinin kaynak kodlarına, kurulum betiklerine ve konfigürasyon dosyalarına kaynak kod deposu aracılığıyla erişmeli ve bunları sisteme aktarmalıdır.

15. DSM-MDG, kaynak kod deposundan elde edilen her dosya için dosya adını, dosya yolunu, paket/sürüm bilgisini ve güncelleme zaman damgasını kaydetmelidir.

16. DSM-MDG, kaynak kod deposundan elde edilmesi zorunlu olan dosyalardan herhangi birinin eksik olması durumunda veri edinim sürecini "eksik veri" durumuyla raporlamalıdır.

17. DSM-MDG, kaynak kod deposundan elde edilen dosyalarda erişim, yetkilendirme veya bütünlük hatası oluşması durumunda ilgili hatayı görüntülemeli ve kaydetmelidir.

18. DSM-MDG, alınan veya kullanıcı tarafından yüklenen tüm kaynak veriler için model oluşturma kapsamında zorunlu alan varlığı kontrolü gerçekleştirmelidir.

19. DSM-MDG, kontrolden geçemeyen her veri için hata nedenini, kaynak adını, kaynak türünü, ilişkili proje/platform bilgisini ve hata zamanını kaydetmelidir.

20. DSM-MDG, doğrulama kontrollerinden geçen kaynak veriyi model oluşturma sürecine aktarılmak üzere hazırlamalı ve Model Kurulum Verisi dosyası olarak kaydetmelidir.

---

## 2. Senaryo Üretici

1. DSM, saha kayıtlarına ihtiyaç duymadan, kullanıcı tarafından belirlenen senaryo girdilerine dayalı olarak sentetik veri üretebilen bir Senaryo Üretici (DSM-SCG) bileşenine sahip olmalıdır.

2. DSM-SCG, ayrıntıları kritik tasarım aşamasında belirlenecek sistem genelindeki tüm simülasyon süreçleri için veri kaynağı görevi görmeli ve simülasyon süreçlerinde kullanılacak sentetik veriyi üretmelidir.

3. DSM-SCG, senaryo üretimi için gerekli olan senaryo kapsamının, senaryo türünün, zaman aralığının, veri yoğunluğunun ve üretilecek veri türlerinin kullanıcı tarafından belirlenmesini sağlamalıdır.

4. DSM-SCG, kullanıcı girdilerine dayalı olarak, yazılım birimlerinin kullandığı konu/mesaj veri şemasına, alan adlandırmasına ve değer aralığı kısıtlarına uygun, eşdeğer yapıda sentetik veri üretebilmelidir.

5. DSM-SCG, üretilen sentetik veriyi senaryo adı, üretim zamanı, ilişkili proje bilgisi, platform bilgisi ve sistem sürüm numarası ile birlikte kaydetmelidir.

6. DSM-SCG, sentetik verinin üretiminde kullanılan kullanıcı girdilerini izlenebilir biçimde kaydetmelidir.

7. DSM-SCG, üretilen sentetik veriyi Analitik Veri Yöneticisi bileşenine aktarılmak üzere hazırlamalıdır.

---

## 3. Saha Verisi Yöneticisi

1. DSM, sistemin kurulu olduğu platformlardan sistem veri kayıt mekanizması aracılığıyla elde edilen sistem veri kayıtlarını ve telemetri verisini "Sistem Saha Kayıtları" olarak merkezi biçimde depolamak ve yönetmek amacıyla bir Saha Verisi Yöneticisine (DSM-FDM) sahip olmalıdır.

2. DSM-FDM, sistem saha ortamından elde edilen telemetri ve sistem veri kayıtlarının kullanıcı tarafından Saha Verisi Yöneticisine kontrollü, izlenebilir biçimde yüklenmesini sağlamalı; yüklenen kayıtları ilgili proje bilgisi, platform bilgisi ve sistem sürüm numarası ile ilişkilendirerek kaydetmelidir.

3. DSM-FDM, yüklenen Sistem Saha Kayıtlarını kayıt kaynağı, yükleme zamanı ve ilişkili proje, platform ve sistem sürüm bilgisi ile birlikte izlenebilir biçimde kaydetmelidir.

4. DSM-FDM, mevcut Sistem Saha Kayıtlarının kullanıcı tarafından proje, platform, sistem sürümü, kayıt kaynağı veya yükleme zamanı gibi ölçütlere göre listelenmesini, aranmasını ve seçilmesini sağlamalıdır.

5. DSM-FDM, yükleme sırasında tespit edilen format uyumsuzluğu, bütünlük hatası veya eksik alan durumlarını raporlamalı ve kaydetmelidir.

6. DSM-FDM, ayrıntıları kritik tasarım aşamasında belirlenecek disk kapasitesine sahip depolama donanımı üzerinde çalışmalıdır.

---

## 4. Analitik Veri Yöneticisi

1. DSM, analiz, doğrulama ve simülasyon süreçlerinde kullanılacak Analitik Değerlendirme Verisinin kontrollü, izlenebilir, doğrulanabilir biçimde hazırlanmasını ve Temel Sistem Modeline aktarılabilmesini sağlayan bir Analitik Veri Yöneticisi (DSM-ADM) bileşenine sahip olmalıdır.

2. DSM-ADM, Analitik Değerlendirme Verisinin hazırlanmasında kullanılacak Sistem Saha Kayıtlarını Saha Verisi Yöneticisinden elde edebilmelidir.

3. DSM-ADM, Senaryo Üretici tarafından üretilen sentetik veriyi Analitik Değerlendirme Verisinin oluşturulması için gerekli veri olarak elde edebilmelidir.

4. DSM-ADM, Sistem Saha Kayıtlarını veya Senaryo Üretici tarafından sağlanan sentetik veriyi işlemeli, uygun biçimde ilişkilendirmeli ve ayrıntıları kritik tasarım aşamasında belirlenecek Analitik Değerlendirme Verisini üretmeli; bu veri ardından Temel Sistem Modeline iletilmelidir.

5. DSM-ADM, Sistem Saha Kayıtlarında format uyumsuzluğu veya okunamayan veri tespit edilmesini raporlamalı ve kaydetmelidir.

6. DSM-ADM, Senaryo Üretici tarafından sağlanan sentetik veride format uyumsuzluğu, okunamayan veri veya eksik alan tespit edilmesini raporlamalı ve kaydetmelidir.

---

## 5. Sistem Modeli Yöneticisi

1. DSM, Model Kurulum Verisini kullanarak sistemin yapısal ve ilişkisel gösterimini düğüm-ilişki yapısında oluşturan; Analitik Değerlendirme Verisini modeldeki ilgili sistem varlıkları ve bunlar arasındaki bağlantılarla eşleştirerek statik analiz, doğrulama ve simülasyon süreçlerinde kullanılabilir hâle getiren bir Sistem Modeli Yöneticisi (DSM-SMM) bileşenine sahip olmalıdır.

2. DSM-SMM, Model Veri Üretici bileşeni tarafından üretilen Model Kurulum Verisini girdi olarak kabul edebilmelidir.

3. DSM-SMM, Temel Sistem Modelinin oluşturulmasından önce Model Kurulum Verisi üzerinde format, şema, bütünlük ve zorunlu alan kontrolleri gerçekleştirmelidir.

4. DSM-SMM, kontrollerden geçen Model Kurulum Verisini düğüm-ilişki tabanlı bir Temel Sistem Modeline dönüştürmelidir.

5. DSM-SMM, Temel Sistem Modelini ilgili proje, platform ve sistem sürüm bilgisi ile ilişkilendirerek oluşturmalıdır.

6. DSM-SMM, Model Kurulum Verisinde bulunan en az aşağıdaki yapısal sistem varlıklarını düğüm-ilişki yapısında düğüm olarak temsil etmelidir:
   1. Sistem,
   2. Yazılım Segmenti,
   3. Bilgisayar Yazılım Konfigürasyon Birimi (CSCI),
   4. Bilgisayar Yazılım Bileşeni (CSC),
   5. Bilgisayar Yazılım Birimi (CSU),
   6. Rol,
   7. Konu,
   8. Mesaj,
   9. Operatör Konsolu ve İşlemci Birimleri,
   10. Ağ bileşenleri,
   11. Ara Katman Yazılımı Servisleri,
   12. Haberleşme Teknolojilerine ait Servisler.

7. DSM-SMM, yapısal sistem varlıkları arasındaki en az aşağıdaki ilişki türlerini düğüm-ilişki yapısında ilişki olarak temsil etmelidir:
   1. Operatör Konsolu ve İşlemci Birimleri üzerinde çalışma,
   2. Ara Katman Yazılımı ve Haberleşme Servislerini kullanma,
   3. Veri yayınlama,
   4. Veri tüketme,
   5. Bir kütüphaneye veya yazılım birimine bağımlı olma,
   6. Bir yazılım biriminin bir role atanması.

8. DSM-SMM, sistemin yazılım birimlerine ait işlemci çekirdeği tahsisini (CPU tahsisi), işletim sistemi ayarlarını ve çalışma zamanı ortamı konfigürasyonlarını (JVM vb.) düğüm-ilişki yapısı üzerinde sorgulanabilir öznitelikler olarak temsil etmelidir.

9. DSM-SMM, Temel Sistem Modelinin oluşturulması sırasında tespit edilen eksik varlık ve geçersiz ilişki hatalarını raporlamalı ve kaydetmelidir.

10. DSM-SMM, Analitik Veri Yöneticisi bileşeni tarafından üretilen Analitik Değerlendirme Verisini girdi olarak kabul edebilmelidir.

11. DSM-SMM, Analitik Değerlendirme Verisini ilgili proje, platform, sistem sürümü ve Temel Sistem Modeli ile ilişkilendirmeli; verideki kayıt, telemetri ve sentetik veriyi ilgili düğüm ve ilişkilerle eşleştirmeli ve düğüm-ilişki yapısına bağlamalıdır.

12. DSM-SMM, Analitik Değerlendirme Verisinin Sistem Saha Kayıtları kullanılarak mı yoksa Senaryo Üretici tarafından sağlanan sentetik veri kullanılarak mı üretildiğine ilişkin bilgiyi korumalıdır.

13. DSM-SMM, Analitik Değerlendirme Verisini Temel Sistem Modelindeki düğüm ve ilişkileri değiştirmeden modele bağlamalı ve Temel Sistem Modeli verisi ile Analitik Değerlendirme Verisinin birbirinden ayrılabilir kalacak biçimde yönetilmesini sağlamalıdır.

14. DSM-SMM, Analitik Değerlendirme Verisinde karşılığı bulunamayan düğüm veya ilişki kayıtlarını raporlamalı ve kaydetmelidir.

15. DSM-SMM, oluşturulan Temel Sistem Modeli için kullanılan Model Kurulum Verisi dosyasını, model oluşturma zamanını, proje bilgisini, platform bilgisini, sistem sürüm numarasını ve model durumunu kaydetmelidir.

16. DSM-SMM, Temel Sistem Modelini Tasarım Doğrulama Motoru bileşeninin kullanımına sunmalıdır.

17. DSM-SMM, Tasarım Doğrulama Motoru bileşeninin düğümlere, ilişkilere ve bunlarla ilişkilendirilmiş Analitik Değerlendirme Verisine erişmesini sağlamalıdır.

18. DSM-SMM, aynı Temel Sistem Modeli üzerinde birden fazla kullanıcı oturumu tarafından eşzamanlı olarak gerçekleştirilen okuma/yazma işlemlerini model bütünlüğünü veya sorgu sonuçlarının tutarlılığını bozmadan ele almalıdır.

19. DSM-SMM, üretim dağıtım hattındaki işlemleri ve sayısı kritik tasarım aşamasında belirlenecek kullanıcıların analiz ve simülasyon işlemlerini, işlemlerin birbirini etkilemesini önleyerek eşzamanlı ve birbirinden bağımsız olarak yürütmelidir.

20. DSM-SMM, hedef ortama kurulum için değerlendirilen yazılım biriminin aday sürümünü hedef sistem sürümündeki diğer yazılım birimleriyle birlikte kullanarak işleme özgü yeni bir Temel Sistem Modeli oluşturmalıdır.

---

## 6. Tasarım Doğrulama Motoru

1. DSM, kullanıcının sistem bileşenleriyle doğrudan etkileşime girmesini ve model üzerinde tasarım doğrulama, statik analiz ve değerlendirme işlemleri gerçekleştirmesini sağlayan bir Tasarım Doğrulama Motoru (DSM-DVE) bileşenine sahip olmalıdır.

2. DSM-DVE, Model Veri Üretici, Senaryo Üretici, Analitik Veri Yöneticisi ve Sistem Modeli Yöneticisi bileşenleriyle etkileşime girebilmelidir.

3. DSM-DVE, sisteme erişmek isteyen kullanıcıların kullanıcı adı ve parola bilgilerini tanımlı bir LDAP dizin servisi aracılığıyla doğrulamalı ve yalnızca kimlik doğrulamasını başarıyla tamamlayan kullanıcıların yetkileri kapsamında sisteme erişmesine izin vermelidir.

4. DSM-DVE, işlem yapılacak proje, platform ve sistem sürümünün kullanıcı tarafından seçilmesini sağlamalı ve proje ve platform için hâlihazırda yürürlükte olan sistem sürümünü ayırt edici biçimde görüntülemelidir.

5. DSM-DVE, seçilen proje, platform ve sistem sürümüne ait Model Kurulum Verisi dosyalarını kullanıcıya listelemeli ve kullanılacak dosyanın kullanıcı tarafından seçilmesini sağlamalıdır.

6. DSM-DVE, kullanıcının Model Kurulum Verisi üretim sürecini başlatmasını ve sürecin durumunu devam ediyor, başarılı veya başarısız durumlarından biri olarak izlemesini sağlamalıdır.

7. DSM-DVE, kullanılan tüm veri kaynaklarının erişilebilirlik durumunu kullanıcıya sürekli ve izlenebilir biçimde görüntülemelidir.

8. DSM-DVE, Model Kurulum Verisi üretimi sırasında tespit edilen eksik veri, erişim, yetkilendirme, format veya bütünlük hatalarını kullanıcıya görüntülemelidir.

9. DSM-DVE, kullanıcının seçilen Model Kurulum Verisini kullanarak Temel Sistem Modelini oluşturma sürecini başlatmasını ve işlemin sonucunu başarılı veya başarısız durumlarından biri olarak izlemesini sağlamalıdır.

10. DSM-DVE, Analitik Değerlendirme Verisinin oluşturulmasında kullanılacak veri kaynağının kullanıcı tarafından aşağıdaki seçeneklerden biri olarak belirlenmesini sağlamalıdır:
    1. Sistem Saha Kayıtları,
    2. Senaryo Üretici tarafından sağlanan sentetik veri.

11. DSM-DVE, Sistem Saha Kayıtlarının kullanılacağı durumda kullanılacak kayıtların kullanıcı tarafından seçilmesini sağlamalıdır.

12. DSM-DVE, sentetik verinin kullanılacağı durumda senaryo kapsamı, senaryo türü, zaman aralığı, veri yoğunluğu ve üretilecek veri türlerine ilişkin girdilerin kullanıcı tarafından belirlenmesini sağlamalıdır.

13. DSM-DVE, kullanıcının sentetik veri üretim sürecini başlatmasını ve takip etmesini ve üretim sırasında oluşan hataları görüntülemesini sağlamalıdır.

14. DSM-DVE, kullanıcının Analitik Değerlendirme Verisi üretim sürecini başlatmasını ve takip etmesini ve üretim sırasında oluşan hataları görüntülemesini sağlamalıdır.

15. DSM-DVE, tasarım doğrulama ve analiz işlemlerini Temel Sistem Modelindeki düğüm ve ilişkileri değiştirmeden gerçekleştirmelidir.

16. DSM-DVE, Temel Sistem Modeline bağlanan Analitik Değerlendirme Verisi ile ilişkili proje, platform ve sistem sürüm bilgisini kullanıcıya görüntülemeli ve verideki kayıt, telemetri ve sentetik verinin düğüm ve ilişkilerle eşleşme durumunu raporlamalıdır.

17. DSM-DVE, kullanıcının Temel Sistem Modelinden türetilen bir çalışma modeli üzerinde, yapısal bütünlüğünü bozmadan, düğüm ekleme/çıkarma, ilişki ekleme/çıkarma ve düğüm/ilişki özniteliklerini güncelleme gibi yapısal değişiklikler gerçekleştirmesini sağlamalı ve güncellenen çalışma modeli üzerinde tasarım doğrulama ve analiz işlemlerinin yürütülmesini sağlamalıdır.

18. DSM-DVE, Analitik Değerlendirme Verisi kullanmadan yalnızca Temel Sistem Modeli üzerinde analiz gerçekleştirebilmelidir.

19. DSM-DVE, Temel Sistem Modeli üzerinde sistem varlıkları arasındaki yapısal bağımlılıkların, haberleşme bağlantılarının ve çalışma zamanı ortamı ilişkilerinin analizini gerçekleştirebilmelidir.

20. DSM-DVE, Temel Sistem Modeli üzerinde konu veri iletimi hizmet kalitesi parametrelerinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalı ve en az aşağıdaki parametrelere ilişkin uyumsuzlukları tespit etmelidir:
    1. Kalıcılık (Durability),
    2. Güvenilirlik (Reliability),
    3. Yaşam Süresi (Lifespan),
    4. İletim Önceliği (Transport Priority).

21. DSM-DVE, Temel Sistem Modeli üzerinde konu veri yayıncısı ve veri tüketicisi eşleşmelerini doğrulamalı ve en az aşağıdaki uyumsuzlukları tespit etmelidir:
    1. Veri yayıncısı olmayan bir konu,
    2. Veri tüketicisi olmayan bir konu,
    3. Aynı adla tanımlanmış olup içerik tanımları birbirinden farklı olan konular.

22. DSM-DVE, Temel Sistem Modeli üzerinde, kritik tasarım aşamasında belirlenecek haberleşme servisleri aracılığıyla yürütülen ara katman yazılımı dışı haberleşmelerde kaynak, hedef, mesaj ve haberleşme yönü bilgilerinin karşılıklı tutarlılığını doğrulamalıdır.

23. DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerinin Operatör Konsolu ve İşlemci Birimleri arasındaki dağılımının kritik tasarım aşamasında belirlenecek yük dengeleme kurallarına uygunluğunu analiz etmelidir.

24. DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerine yapılan işlemci çekirdeği tahsisinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalı ve en az aşağıdaki uyumsuzlukları tespit etmelidir:
    1. Bir İşlemci Birimi üzerinde tahsis edilen toplam çekirdek sayısının mevcut çekirdek kapasitesini aşması,
    2. Aynı çekirdeklerin birden fazla uygulamaya çakışacak biçimde tahsis edilmesi,
    3. Yüksek performansla çalışması gereken uygulamalara ayrılmış çekirdek tahsis edilmemesi.

25. DSM-DVE, Temel Sistem Modeli üzerinde işlemci/konsol birimlerinde çalışan işletim sistemi ayarlarının kritik tasarım aşamasında belirlenecek kurallara ve yapılan işlemci çekirdeği tahsisine uygunluğunu denetlemelidir.

26. DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimlerinin çalışma zamanı ortamı konfigürasyonlarındaki bellek tahsis parametrelerinin kritik tasarım aşamasında belirlenecek kurallara uygunluğunu doğrulamalıdır.

27. DSM-DVE, Temel Sistem Modeli üzerinde işlemci çekirdeği tahsisi, işletim sistemi ayarları ve çalışma zamanı ortamı konfigürasyonları arasındaki tutarsızlıklardan kaynaklanan, kaynak çekişmesine ve darboğazlara yol açabilecek durumları tespit etmelidir.

28. DSM-DVE, Temel Sistem Modeli üzerinde sistemin yazılım birimleri arasındaki döngüsel bağımlılıkları tespit etmelidir.

29. DSM-DVE, Temel Sistem Modeli üzerinde Temel Sistem Modeli içindeki düğümler arasındaki kopuk, eksik, geçersiz veya eşleşmemiş yapısal ilişkileri tespit etmelidir.

30. DSM-DVE, Temel Sistem Modeli üzerinde kritik tasarım aşamasında belirlenecek mimari kuralları ihlal eden tasarım örüntülerini tespit etmelidir.

31. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak analiz gerçekleştirebilmelidir.

32. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak düğümler arasındaki mesaj akış yönünü, mesaj sayısını, veri hacmini ve mesajlaşma sıklığını analiz etmelidir.

33. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak bir düğümün veya ilişkinin devre dışı kalmasının Temel Sistem Modeli üzerindeki etkilerini değerlendirebilmelidir.

34. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak tasarım zamanı trafik analizi gerçekleştirebilmeli ve simülasyon içinde oluşturulan yük koşullarının sistem varlıkları ve ilişkiler üzerindeki etkileri kapsamında en az aşağıdaki durumları değerlendirebilmelidir:
    1. Konu/Mesaj yoğunluğunda artış,
    2. Konu/Mesaj yayınlama veya tüketme davranışında değişiklik.

35. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak simülasyon içinde oluşturulan arıza, yük, haberleşme kesintisi veya bant genişliği daralması koşullarının bağımlı düğümlere yayılımını belirlemeli; doğrudan veya dolaylı olarak etkilenen düğümleri/ilişkileri ve etkinin izlediği yayılım yolunu tespit etmelidir.

36. DSM-DVE, Senaryo Üretici tarafından sağlanan sentetik veriden üretilen Analitik Değerlendirme Verisini kullanarak, gerçekleştirilecek simülasyon sonucunda en yüksek kaynak kullanımına veya en yoğun mesajlaşmaya sahip sistem varlıklarını belirlemeli ve bunları kullanıcıya özet değerlendirme göstergeleri olarak sunmalıdır.

37. DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak analiz gerçekleştirebilmelidir.

38. DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak Temel Sistem Modeli üzerinde özellikle en az aşağıdaki konularda analiz gerçekleştirebilmelidir:
    1. Çalışma ve sağlık durumu,
    2. İşlemci, bellek, depolama ve ağ kullanım değerleri,
    3. Hata, uyarı, yeniden başlatma ve zaman aşımı bilgileri,
    4. Mesaj akış yönü, mesaj sayısı, veri hacmi ve mesajlaşma sıklığı,
    5. Haberleşme gecikmesi, mesaj kaybı ve başarılı iletim oranları,
    6. Konu yayınlama ve tüketme faaliyetleri.

39. DSM-DVE, Model Kurulum Verisindeki düğüm ve ilişkileri, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisinde gözlemlenen çalışma zamanı sistem varlıkları ve ilişkileriyle karşılaştırmalı ve en az aşağıdaki durumları tespit etmelidir:
    1. Model Kurulum Verisinde bulunan ancak çalışma zamanı verisinde gözlemlenmeyen sistem varlıkları ve ilişkiler,
    2. Model Kurulum Verisinde bulunmayan ancak çalışma zamanı verisinde gözlemlenen sistem varlıkları ve ilişkiler,
    3. Model Kurulum Verisi ile çalışma zamanı verisi arasında uyumsuzluk gösteren sistem varlıkları ve ilişkiler.

40. DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisinde bulunan düğüm ve ilişkilerle ilişkili olay kayıtlarını analiz etmelidir.

41. DSM-DVE, Sistem Saha Kayıtlarından üretilen Analitik Değerlendirme Verisini kullanarak, analiz sonucunda en yüksek kaynak kullanımına veya en yoğun mesajlaşmaya sahip sistem varlıklarını belirlemeli ve bunları kullanıcıya özet değerlendirme göstergeleri olarak sunmalıdır.

42. DSM-DVE, tasarım doğrulama ve analiz sonuçlarını kritik tasarım aşamasında belirlenecek kurallara/metriklere göre "uygun" veya "uygun değil" sınıflarından biri olarak sınıflandırmalıdır.

43. DSM-DVE, kullanıcının düğüm-ilişki yapısı üzerinde bir sistem varlığını veya ilişkiyi aramasını; sonuçları tür, proje, platform, sistem sürümü veya yazılım birimi bilgisine göre filtrelemesini; görsel yakınlaştırma, uzaklaştırma, kaydırma ve düğüm/ilişki seçimi ile öznitelik görüntüleme işlemlerini gerçekleştirmesini sağlamalıdır.

44. DSM-DVE, analiz sonuçlarında tespit edilen her bulguyu kullanıcıya en az aşağıdaki bilgilerle birlikte sunmalıdır:
    1. Bulgu tanımlayıcısı,
    2. Bulgu türü,
    3. Bulgu açıklaması,
    4. Etkilenen sistem varlığı veya ilişki,
    5. İlgili doğrulama kuralı veya kabul ölçütü,
    6. Bulguyu destekleyen veri veya kanıt,
    7. Bilgilendirme, düşük, orta, yüksek veya kritik seviyelerinden biri olarak ifade edilen bulgu önem seviyesi.

45. DSM-DVE, aynı işlem kapsamında tespit edilen ilişkili bulgular arasındaki neden-sonuç ilişkisini kaydetmeli ve kullanıcıya görüntülemelidir.

46. DSM-DVE, kullanıcının bulguları işlem türüne, değerlendirme sonucuna, bulgu türüne, önem seviyesine, projeye, platforma, sistem sürümüne veya etkilenen düğümlere göre sıralamasını ve filtrelemesini sağlamalıdır.

47. DSM-DVE, bir tasarım doğrulama, analiz veya simülasyon işlemi sırasında oluşan hata nedenini, işlemin kesintiye uğradığı aşamayı ve hata zamanını kaydetmelidir.

48. DSM-DVE, simülasyon işlemlerinde kullanılan senaryo adını, senaryo girdilerini, veri üretim zamanını ve ilişkili proje, platform ve sistem sürüm bilgisini kaydedebilmelidir.

49. DSM-DVE, tasarım doğrulama, analiz ve simülasyon sonuçlarına ilişkin özet veya ayrıntılı sistem raporunu ayrıntıları kritik tasarım aşamasında belirlenecek dışa aktarılabilir bir dosya formatında üretmeli ve raporların en az aşağıdaki bilgileri içermesini sağlamalıdır:
    1. Proje bilgisi,
    2. Platform bilgisi,
    3. Sistem sürüm bilgisi,
    4. Kullanılan Temel Sistem Modeli,
    5. Kullanılan Analitik Değerlendirme Verisi ve veri kaynağı,
    6. İşlem tanımlayıcısı ve işlem türü,
    7. İşlem başlangıç ve bitiş zamanı,
    8. Değerlendirme sonucu,
    9. Tespit edilen bulgular,
    10. Etkilenen düğümler ve ilişkiler,
    11. Önem seviyeleri,
    12. Bulgulara ilişkin ek bilgiler.

50. DSM-DVE, kullanıcı arayüzleri aracılığıyla yapılan analiz taleplerini Derleme Otomasyon Araçları ve Komut Satırı Arayüzü (CLI) aracılığıyla da kabul etmeli; devam eden işlemlere ilişkin durum bilgisini sisteme erişen kullanıcılara ve otomasyon istemcilerine (ör. Jenkins) sunmalı ve analiz işlemlerinin eşzamanlı ve birbirinden bağımsız olarak yürütülmesini sağlamalıdır.

51. DSM-DVE, bir yazılım biriminin hedef ortama kurulum uygunluğunu en az aşağıdaki değerlendirme başlıkları altında analiz etmelidir:
    1. Yapısal ve mimari uygunluk,
    2. Arayüz, konu ve haberleşme uygunluğu,
    3. Bağımlılık ve entegrasyon uygunluğu,
    4. Kaynak ve performans yeterliliği.

52. DSM-DVE, kurulum uygunluk değerlendirmesinde kullanılan her kontrol kuralını kural tanımlayıcısı, değerlendirme başlığı, önem seviyesi, ağırlık değeri, kabul ölçütü ve engelleme durumu ile tanımlamalı; kural sonuçlarına ait uygunluk kategorilerini ve puanlama yöntemini ayrıntıları kritik tasarım aşamasında belirlenecek biçimde sınıflandırmalı ve puanlamalıdır.

53. DSM-DVE, kritik önem seviyesine sahip bir bulgu veya değerlendirme profilinde engelleyici olarak tanımlanmış bir kontrol kuralının ihlalini tespit ettiğinde, hedef ortam için kurulum sonucunu genel uygunluk puanından bağımsız olarak "uygun değil" olarak belirlemeli ve üretim dağıtım hattının devam etmesini engelleyen karar bilgisini otomasyon istemcisine iletmelidir.

54. DSM-DVE, üretim dağıtım hattı kapsamında bir veya daha fazla yazılım birimi için başlatılan kurulum uygunluk değerlendirmelerini birbirinden bağımsız işlem tanımlayıcıları kullanarak yürütmeli; her yazılım birimi için ayrı uygunluk puanını, puan sınıfını, engelleyici bulguları ve kurulum kararını ve ayrıca toplu işlem sonucunu otomasyon istemcisine makine tarafından işlenebilir bir formatta sunmalıdır.
