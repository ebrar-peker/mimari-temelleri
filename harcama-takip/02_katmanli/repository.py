# repository.py — Veriyi saklama ve okuma işinin TEK sorumlusu.
# Dışarıya sadece "kaydet / hepsini getir" der; ARKADA JSON mu SQL mi olduğunu gizler.

import json
import os
from model import Harcama


class HarcamaRepository:
    def __init__(self, dosya="harcamalar.json"):
        self.dosya = dosya

    def hepsini_getir(self):
        if not os.path.exists(self.dosya):
            return []
        with open(self.dosya, "r", encoding="utf-8") as f:
            veri = json.load(f)
        # Diskteki ham sözlükleri, düzgün Harcama nesnelerine çeviriyoruz
        return [Harcama(**h) for h in veri]

    def kaydet(self, harcamalar):
        # Harcama nesnelerini, diske yazılabilir sözlüklere çeviriyoruz
        veri = [h.__dict__ for h in harcamalar]
        with open(self.dosya, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=2)


    #Bunu yapıyoruz çünkü artık JSON'la ilgili her şey bu tek dosyada.
    # Yarın SQLite'a geçmek istersen, sadece bu dosyanın içini değiştirirsin
    # üst katmanlar (service, ui) hepsini_getir() ve kaydet() çağırmaya devam eder