# service.py — İş mantığının TEK sorumlusu: kurallar, hesaplar.
# Ekranı (print/input) BİLMEZ. Veriyi nasıl sakladığımızı da BİLMEZ (repository'ye sorar).
# Bu sayede aynı mantık terminalde de, web'de de, mobilde de aynen kullanılabilir.

from model import Harcama


class HarcamaService:
    def __init__(self, repository):
        # Repository'yi DIŞARIDAN alıyoruz, içeride yaratmıyoruz. (Dependency Injection)
        self.repository = repository
        self.harcamalar = repository.hepsini_getir()

    def ekle(self, tutar, kategori, aciklama):
        yeni = Harcama(tutar=tutar, kategori=kategori, aciklama=aciklama)
        self.harcamalar.append(yeni)
        self.repository.kaydet(self.harcamalar)
        return yeni

    def hepsini_getir(self):
        return self.harcamalar

    def toplam(self):
        return sum(h.tutar for h in self.harcamalar)

    def kategoriye_gore_toplam(self, kategori):
        return sum(h.tutar for h in self.harcamalar if h.kategori == kategori)

    #  1. Servis, print/input içermiyor. Sadece hesap yapıp sonucu döndürüyor (return).
    # Kim çağırırsa çağırsın — terminal, web, mobil — aynı toplam() metodunu kullanır.
    # Monolitin "mantık sunuma yapışık" sorunu çözüldü.


    #  2. __init__(self, repository) — repository'yi dışarıdan alıyoruz. Servis, HarcamaRepository()'yi kendi içinde yaratmıyor.
    # Bu Dependency Injection (Bağımlılık Enjeksiyonu). Neden önemli? Çünkü servis "veriyi biri saklıyor" der ama kimin sakladığıyla ilgilenmez.
    # Test etmek istersen sahte bir repository verirsin, gerçek dosyaya dokunmadan test edersin.
