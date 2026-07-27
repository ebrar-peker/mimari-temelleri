# Mimari Sözlüğü

## Mimari / Tasarım / Kod farkı
> Kod: En küçük ölçek. Bir değişkenin adı, bir if bloğu. Değiştirmesi dakikalar sürer, geri dönüşü ucuz.
Tasarım: Orta ölçek. Sınıflar, fonksiyonlar, modüller nasıl düzenlenir. Bir sınıfı ikiye bölmek gibi. Değiştirmesi biraz uğraştırır ama yönetilebilir.
Mimari: En büyük ölçek. "SQL mi NoSQL mi", "tek uygulama mı, parçalı mı" gibi kararlar. Yanlışsa geri dönüşü haftalar/aylar sürebilir.

## Cohesion (Uyum)
Tek iş yapan modülü bulmak, anlamak, değiştirmek kolaydır.
>Yüksek cohesion = modül tek bir işi iyi yapar. Düşük cohesion = bir modül alakasız bir sürü işi bir arada yapar.
> Bir User sınıfı sadece kullanıcı verisini tutarsa yüksek cohesion. Ama aynı sınıf hem kullanıcı verisi tutup hem e-posta gönderip hem PDF üretiyorsa, alakasız işler bir arada demektir → düşük cohesion.

## Coupling (Bağımlılık)
Bir değişiklik tek yerde kalsın, tüm sisteme dalga dalga yayılmasın.
> Yüksek coupling = bir modül başka bir modülün iç detaylarına doğrudan bağlı; o detay değişince seninki de bozulur. Düşük coupling = modüller birbirinden habersiz ya da sadece bir "sözleşme" (arayüz) üzerinden konuşur.
> OrderService doğrudan GmailAPI'nin iç detaylarına bağlıysa, e-posta sağlayıcısını değiştirmek OrderService'i kırar → yüksek coupling. Ama OrderService soyut bir EmailSender arayüzüne bağlıysa, altta Gmail mi başkası mı olduğunu bilmez → düşük coupling.

## Kalite Nitelikleri (-ilities)

### Performans
> Sistem bir işi ne kadar hızlı yapıyor — yanıt süresi, işlem hızı.
### Ölçeklenebilirlik (Scalability)
> Yük (kullanıcı/veri) arttığında sistem bunu kaldırabiliyor mu, büyüyebiliyor mu?
### Bakılabilirlik (Maintainability)
> Kodu anlamak ve değiştirmek ne kadar kolay
### Güvenilirlik
> Sistem hata/arıza durumunda ne kadar düzgün çalışmaya devam ediyor?
### Test edilebilirlik
>Sistemin doğru çalıştığını sınamak ne kadar kolay?

>tüm seçenekler aynı anda sağlanmaz aşırı esneklik bakımı zorlaştırır; aşırı optimizasyon okunabilirliği düşürür. Mimarın işi, o projede hangisinin daha önemli olduğunu seçmek. 