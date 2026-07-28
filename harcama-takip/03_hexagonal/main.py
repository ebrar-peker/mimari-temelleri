# main.py — Composition Root: port'a hangi adapter'ın takılacağına BURADA karar verilir.

from adapters.json_repository import JsonHarcamaRepository
from adapters.cli import CliArayuz
from service import HarcamaService


def main():
    # Çekirdeğin portuna JSON adapter'ını "takıyoruz".
    # Yarın SQLite istersek SADECE bu satır değişir, çekirdek hiç etkilenmez.
    repository = JsonHarcamaRepository("harcamalar.json")

    service = HarcamaService(repository)  # çekirdeğe adapter'ı enjekte et
    arayuz = CliArayuz(service)           # arayüz adapter'ını çekirdeğe bağla
    arayuz.calistir()


if __name__ == "__main__":
    main()