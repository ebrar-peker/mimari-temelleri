# domain/model.py — Çekirdeğin veri şekli. Hiçbir dış detay bilmez.

from dataclasses import dataclass


@dataclass
class Harcama:
    tutar: float
    kategori: str
    aciklama: str