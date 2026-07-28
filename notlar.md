# Notlar: Yazılım Mimarisi Türleri (Büyük Harita)

## Temel Çerçeve
Mimariler tek bir seçim değildir. Gerçek bir sistem, üç ayrı grupta ayrı ayrı
karar verir. Bu yüzden "en iyi mimari" diye bir şey yoktur; her biri belirli bir
problemi belirli bir bedelle çözer. İyi mimar "hangi mimariyi kullanayım?" değil,
"benim problemim ne ve hangi bedeli ödemeye değer?" diye sorar.

Üç grup:
1. Uygulama içi düzen — tek uygulamanın iç organizasyonu
2. Sistem / dağıtım — sistemi kaç ayrı parçaya bölerim
3. İletişim / veri akışı — parçalar birbiriyle nasıl haberleşir

---

## GRUP 1 — Uygulama İçi Mimariler

### Katmanlı (Layered)
- Sunum → iş mantığı → veri erişimi şeklinde dilimlere ayırma.
- Bağımlılık tek yönde, aşağı doğru akar.
- En yaygın başlangıç mimarisi.
- Zayıflık: iş mantığı hâlâ veri katmanına bağımlıdır; veritabanı "altta"dır
  ve mantık ona bakar.

### Hexagonal / Ports & Adapters
- Katmanlıdaki bağımlılık okunu tersine çevirir: iş mantığı MERKEZE alınır,
  veritabanı ve arayüz dışarı itilir.
- İş mantığı hiçbir dış detayı bilmez; dış dünya ona uyum sağlar.
- Çözdüğü problem: iş mantığını framework/veritabanı değişikliklerinden tamamen
  izole etmek.

### Clean Architecture / Onion
- Hexagonal ile aynı fikrin farklı çizimi (iç içe halkalar).
- Tek kural: bağımlılıklar hep içeri (iş kurallarına doğru) akar.
- Hexagonal / Clean / Onion pratikte kardeştir; birini anlarsan üçünü anlarsın.

### MVC / MVP / MVVM
- Tam "mimari" değil, sunum katmanı DESENLERİDİR.
- Kullanıcı arayüzünü mantıktan ayırmanın yolları.
- Web'de MVC, masaüstü/mobilde MVVM yaygındır.
- Katmanlının içinde yaşarlar, onun rakibi değildir.

---

## GRUP 2 — Sistem / Dağıtım Mimarileri

### Monolit
- Tüm uygulama tek bir çalıştırılabilir parça.
- Basit, hızlı, tek yerden yönetilir.
- Çoğu proje için DOĞRU cevaptır (küçümsenmemeli).
- Zayıflık: çok büyüyünce tek ekip tek kod tabanında boğulur; bir kısmı ölçeklemek
  için hepsini ölçeklemek gerekir.

### Modüler Monolit
- Hâlâ tek parça, ama içi net modüllere bölünmüş, aralarında sıkı sınırlar var.
- Monolitin basitliğini korurken düzeni sağlar.
- Çoğu ekip için mikroservise geçmeden önceki (ve genelde yeterli olan) tatlı nokta.

### Mikroservisler
- Sistemi birbirinden bağımsız, ayrı dağıtılan küçük servislere böler.
- Çözdüğü problem: büyük ekiplerin bağımsız çalışması, parçaları ayrı ölçekleme.
- EN KRİTİK DERS: bedeli ağırdır — ağ gecikmesi, dağıtık hata ayıklama, veri
  tutarlılığının zorlaşması. Çoğu proje mikroservise ihtiyaç duymaz.

---

## GRUP 3 — İletişim / Veri Akışı Mimarileri

### Event-Driven (Olay Güdümlü)
- Parçalar birbirini doğrudan çağırmaz; "olay" yayınlar, ilgilenen dinler.
- Örn: "SiparişOnaylandı" olayı yayınlanır, stok servisi duyup stok düşer.
- Çözdüğü problem: parçaları gevşek bağlamak (sistem ölçeğinde düşük coupling).
- Zayıflık: akışı takip etmek zorlaşır; "kim neyi ne zaman yaptı" görünmez olabilir.

### CQRS (Command Query Responsibility Segregation)
- Yazma (komut) ve okuma (sorgu) yollarını ayırmak.
- Okuma çok, yazma az olan sistemlerde her birini ayrı optimize etmek için.
- Zayıflık: karmaşıklık ekler; küçük projede gereksiz.

### Event Sourcing
- Sistemin anlık DURUMUNU değil, ona götüren tüm OLAYLARI saklamak.
- Örn: banka hesabının bakiyesini değil, tüm işlem geçmişini tutup bakiyeyi
  hesaplamak.
- Güçlü ama ileri seviye; şimdilik tanımak yeter.

### Serverless
- Sunucuyu sen yönetmezsin; kod sadece bir olay olunca (istek gelince) çalışır.
- Bulut sağlayıcı altyapıyı halleder.
- Çözdüğü problem: altyapı yönetimini ortadan kaldırmak, kullandığın kadar ödemek.

---

## Akılda Kalması Gereken Tek Cümle
Bu mimarilerin hiçbiri "en iyi" değildir. Mikroservis, event-driven, CQRS — hepsi
karmaşıklık EKLER. Ancak çözdükleri problem o karmaşıklığa değiyorsa kullanılır.

## Gerçek Sistemlerde Nasıl Birleşir?
Bir sistem üç gruptan da seçim yapar. Örnek bir kombinasyon:
Modüler monolit (Grup 2) + içinde hexagonal düzen (Grup 1) + parçalar event ile
haberleşir (Grup 3). Yani "hangi mimari?" tek bir seçim değil, her katmanda ayrı
bir karardır.