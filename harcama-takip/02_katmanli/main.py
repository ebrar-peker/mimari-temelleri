# main.py — Composition Root: tüm katmanların BİRLEŞTİRİLDİĞİ tek yer.
# Kim kime bağlanacak kararı burada verilir. Uygulamanın "montaj hattı".

from repository import HarcamaRepository
from service import HarcamaService
from ui import HarcamaUI


def main():
    # Aşağıdan yukarı yazıyoruz:
    repository = HarcamaRepository("harcamalar.json")  # 1) Veri katmanını kur
    service = HarcamaService(repository)               # 2) Servise repository'yi ver
    ui = HarcamaUI(service)                             # 3) UI'a servisi ver
    ui.calistir()                                       # 4) Uygulamayı başlat


if __name__ == "__main__":
    main()


    #Bağlantı zinciri: UI → Service → Repository.
    # Her nesne, bir alttakini alıp bir üsttekine veriliyor.
    # Bunu tek bir yerde yapıyoruz çünkü "kim kime bağlı" kararı dağılmasın, tek noktadan görülsün ve değiştirilebilsin.