# ui.py — Sunum katmanı: SADECE kullanıcıyla konuşur (menü, print, input).
# Hesap YAPMAZ, dosya AÇMAZ. Bu işleri service'e devreder.

class HarcamaUI:
    def __init__(self, service):
        # Service'i de dışarıdan alıyoruz (yine Dependency Injection).
        self.service = service

    def calistir(self):
        while True:
            print("\n1) Ekle  2) Listele  3) Toplam  4) Kategoriye göre  5) Çıkış")
            secim = input("Seçiminiz: ")

            if secim == "1":
                tutar = float(input("Tutar: "))
                kategori = input("Kategori: ")
                aciklama = input("Açıklama: ")
                self.service.ekle(tutar, kategori, aciklama)
                print("Harcama eklendi.")

            elif secim == "2":
                harcamalar = self.service.hepsini_getir()
                if not harcamalar:
                    print("Henüz harcama yok.")
                for h in harcamalar:
                    print(f"- {h.tutar} TL | {h.kategori} | {h.aciklama}")

            elif secim == "3":
                print(f"Toplam harcama: {self.service.toplam()} TL")

            elif secim == "4":
                kategori = input("Hangi kategori? ")
                toplam = self.service.kategoriye_gore_toplam(kategori)
                print(f"{kategori} kategorisinde toplam: {toplam} TL")

            elif secim == "5":
                print("Görüşürüz!")
                break

            else:
                print("Geçersiz seçim.")

#  ui.py'de artık json yok, sum() yok, hesap yok. Sadece "kullanıcıdan al → service'e ilet → sonucu göster".
#  Her katman tek işini yapıyor. İşte yüksek cohesion bu.