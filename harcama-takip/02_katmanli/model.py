# model.py — Uygulamanın temel kavramı: bir "Harcama" nedir?
# Bu katman hiçbir şeye bağlı değil: ne veriyi ne ekranı bilir. Sadece "veri şekli"ni tanımlar.

from dataclasses import dataclass


@dataclass
class Harcama:
    tutar: float
    kategori: str
    aciklama: str

    #@dataclass kullanıyoruz çünkü Python'da veri taşıyan sınıfları yazmanın kısa yolu bu
    # bizim yerimize __init__ gibi kalıp kodları otomatik yazıyor. Artık h.tutar diyeceğiz; yanlış yazarsan (h.tutr) editör bile uyarır.
    # Bu katman hiçbir şeye bağlı değil — mimarinin en içteki, en korunaklı çekirdeği.