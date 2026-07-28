# adapters/json_repository.py — Port'u JSON dosyasıyla UYGULAYAN adapter (bir "fiş").
# Çekirdeğin yazdığı sözleşmeye (HarcamaRepositoryPort) uyar.

import json
import os
from domain.model import Harcama
from domain.ports import HarcamaRepositoryPort


class JsonHarcamaRepository(HarcamaRepositoryPort):  # ← Port'u uyguluyoruz
    def __init__(self, dosya="harcamalar.json"):
        self.dosya = dosya

    def hepsini_getir(self) -> list[Harcama]:
        if not os.path.exists(self.dosya):
            return []
        with open(self.dosya, "r", encoding="utf-8") as f:
            veri = json.load(f)
        return [Harcama(**h) for h in veri]

    def kaydet(self, harcamalar: list[Harcama]) -> None:
        veri = [h.__dict__ for h in harcamalar]
        with open(self.dosya, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=2)