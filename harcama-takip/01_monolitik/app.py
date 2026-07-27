# app.py — Harcama Takip (Monolitik sürüm: "her şey tek yerde")
# Bu sürüm KASITLI olarak kötü tasarlanmıştır. Analiz edeceğimiz referans bu.

import json
import os


def main():
    harcamalar = []
    dosya = "harcamalar.json"

    # Program açılınca eski verileri diskten yükle
    if os.path.exists(dosya):
        with open(dosya, "r", encoding="utf-8") as f:
            harcamalar = json.load(f)

    while True:
        print("\n1) Harcama ekle  2) Listele  3) Toplam  4) Kategoriye göre  5) Çıkış")
        secim = input("Seçiminiz: ")

        if secim == "1":
            tutar = float(input("Tutar: "))
            kategori = input("Kategori: ")
            aciklama = input("Açıklama: ")
            harcamalar.append({
                "tutar": tutar,
                "kategori": kategori,
                "aciklama": aciklama
            })
            # Veriyi hemen diske yaz
            with open(dosya, "w", encoding="utf-8") as f:
                json.dump(harcamalar, f, ensure_ascii=False, indent=2)
            print("Harcama eklendi.")

        elif secim == "2":
            if not harcamalar:
                print("Henüz harcama yok.")
            for h in harcamalar:
                print(f"- {h['tutar']} TL | {h['kategori']} | {h['aciklama']}")

        elif secim == "3":
            toplam = 0
            for h in harcamalar:
                toplam += h["tutar"]
            print(f"Toplam harcama: {toplam} TL")

        elif secim == "4":
            kategori = input("Hangi kategori? ")
            toplam = 0
            for h in harcamalar:
                if h["kategori"] == kategori:
                    toplam += h["tutar"]
            print(f"{kategori} kategorisinde toplam: {toplam} TL")

        elif secim == "5":
            print("Görüşürüz!")
            break

        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()