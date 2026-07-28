# service.py — Çekirdek iş mantığı. SADECE port'a bağlı, hiçbir adapter'ı bilmez.

from domain.model import Harcama
from domain.ports import HarcamaRepositoryPort


class HarcamaService:
    def __init__(self, repository: HarcamaRepositoryPort):
        # Dikkat: tip olarak PORT'u istiyoruz, JSON repository'yi değil.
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

    #  def __init__(self, repository: HarcamaRepositoryPort).
    #  Katmanlıda "bir repository al" diyorduk; burada "port sözleşmesine uyan bir şey al" diyoruz.