# Analiz: Harcama Takip — Monolitik Sürüm (01_monolitik)

## Genel Bakış
Bu sürümde tüm uygulama tek bir dosyada, tek bir `main()` fonksiyonunda toplanmış.
Kod çalışıyor — ama "çalışıyor olması" iyi mimariye sahip olduğu anlamına gelmiyor.
Bu dosyayı, ileride yazacağım daha iyi sürümlerle karşılaştırmak için bir referans
olarak analiz ediyorum.

## 1. Cohesion (Uyum) — Düşük
`main()` fonksiyonu birbirinden bağımsız üç farklı işi aynı anda yapıyor:
- **Kullanıcıyla iletişim:** menüyü basma, `input` ile veri alma, sonuçları `print` etme.
- **İş mantığı:** toplam hesaplama, kategoriye göre filtreleyip toplama.
- **Veri saklama:** başta JSON dosyasından okuma, harcama eklenince dosyaya yazma.

Bu üç sorumluluk tek fonksiyonda iç içe geçtiği için cohesion düşüktür. Bir fonksiyonun
ideal olarak tek bir sorumluluğu olmalı; burada üç tane var. Ayrıca veri saklama mantığı
tek bir yerde toplanmamış, koda dağılmış durumda.

## 2. Coupling (Bağımlılık) — Yüksek
Parçalar birbirine yapışık olduğu için değişime dayanıksız:

- **Veri kaynağını değiştirmek zor:** Veriyi JSON yerine bir veritabanında saklamak
  istesem, `json` ve `open(...)` geçen tüm noktaları tek tek bulup değiştirmem gerekir.
  Veri saklama mantığı tek bir yerde olmadığı için değişiklik kodun her yerine yayılır.

- **İş mantığı sunuma gömülü:** Toplam hesaplama gibi mantık, `print` ifadelerinin
  içine gömülü. Uygulamayı terminal yerine web veya mobil arayüzle sunmak istesem,
  hesaplama mantığını olduğu gibi tekrar kullanamam; sunumdan ayrık olmadığı için
  yeniden yazmam gerekir.

## 3. İyileştirme Fikirleri (Sonraki Sürüm İçin)
- Veri saklamayı ayrı bir sorumluluğa (Repository) taşımak: veri kaynağı değişince
  sadece orayı değiştiririm, `main`'e dokunmam.
- İş mantığını ayrı bir sorumluluğa (Service) taşımak: aynı mantığı terminalde de,
  web'de de tekrar kullanabilirim.
- "Harcama" kavramını bir `dict` yerine bir sınıf yapmak: kavram netleşir ve
  `h["tutar"]` gibi anahtar yazım hatalarının önüne geçilir.

## Çıkarılan Ders
Kötü mimari = bozuk kod değildir. Bu kod çalışıyor, ama sorumluluklar ayrılmadığı
için büyüdükçe bakımı zorlaşır ve her değişiklik yeni riskler doğurur. Bir sonraki
adımda (`02_katmanli`) bu sorumlulukları ayrı katmanlara ayıracağım.


# Analiz: Harcama Takip — Katmanlı Sürüm (02_katmanli)

## Genel Bakış
Aynı uygulamayı bu kez katmanlı mimariyle yeniden yazdım. Kullanıcı açısından
hiçbir şey değişmedi — uygulama birebir aynı işi yapıyor. Ama kod artık tek bir
`main()` yerine, her biri tek sorumluluğu olan 5 katmana ayrıldı. Bu, mimari
iyileştirmenin kullanıcıya değil, kodu büyütecek ve bakacak kişiye kazandırdığını
gösteriyor.

## Katmanlar ve Sorumlulukları (Cohesion — artık Yüksek)
Monolitte `main()` üç işi birden yapıyordu; şimdi her iş kendi katmanında:
- **model.py** — "Harcama" kavramının veri şeklini tanımlar. Hiçbir şeye bağlı değil.
- **repository.py** — Verileri saklar ve okur (JSON). Veri işinin tek sorumlusu.
- **service.py** — Hesap ve kuralları uygular, sonucu döndürür. Ekranı ve dosyayı bilmez.
- **ui.py** — Sadece kullanıcıyla konuşur (menü, input, print). Hesap yapmaz.
- **main.py** — Tüm katmanları doğru sırayla bağlayıp uygulamayı başlatır (composition root).

Her katmanın tek bir işi olduğu için cohesion yüksektir.

## Coupling — artık Düşük
Monolitin en büyük derdi, veri kaynağını değiştirmenin kodun her yerine dokunmayı
gerektirmesiydi. Katmanlı sürümde bu çözüldü:

- Veriyi JSON yerine SQLite'a taşımak istesem, **yalnızca repository.py'yi**
  değiştiririm. main.py'de sadece hangi repository'nin kurulduğunu belirten tek
  satır değişir.
- **service.py ve ui.py'a hiç dokunmam** — çünkü onlar "bir repository var" bilir,
  ama onun JSON mu SQL mi olduğunu bilmez. Değişiklik tek katmanda hapsolur.

## Dependency Injection'ın Katkısı
service, repository'yi kendi içinde yaratmaz; dışarıdan (main.py'den) alır. Bunun
iki faydası var:
1. **Esneklik:** Veri kaynağı değişse bile service sabit kalır, yine aynı repository
   arayüzünü çağırır.
2. **Test edilebilirlik:** service'e gerçek dosya yerine sahte bir repository
   verebilirim; böylece diske hiç dokunmadan, hızlıca iş mantığını test ederim.

## Monolitten Katmanlıya: Çözülen 3 Sorun
| Sorun (Monolit) | Çözüm (Katmanlı) |
|-----------------|------------------|
| Tek fonksiyon üç işi birden yapıyordu (düşük cohesion) | Her iş kendi katmanında, tek sorumluluk |
| İş mantığı print'e gömülüydü, tekrar kullanılamıyordu | service saf mantık döndürür, her arayüzde kullanılabilir |
| Veri değişikliği her yeri kırıyordu (yüksek coupling) | Veri işi repository'de hapsedildi, tek yerden değişir |

## Çıkarılan Ders
Katmanlı mimari, sorumlulukları ayırarak düşük coupling + yüksek cohesion sağlar.
Bir sonraki adımda (03_hexagonal) bağımlılıkları tersine çevirip iş mantığını dış
detaylardan tamamen bağımsız hale getireceğim.