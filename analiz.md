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