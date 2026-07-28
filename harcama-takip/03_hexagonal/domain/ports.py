# domain/ports.py — PORT: Çekirdeğin dış dünyadan İSTEDİĞİ yeteneklerin sözleşmesi.
# Çekirdek burada sadece "bana şöyle biri lazım" der. JSON/SQL/dosya... hiçbirini bilmez.

from abc import ABC, abstractmethod
from domain.model import Harcama


class HarcamaRepositoryPort(ABC):
    """İş mantığının ihtiyaç duyduğu veri yeteneklerinin sözleşmesi (arayüz)."""

    @abstractmethod
    def hepsini_getir(self) -> list[Harcama]:
        ...

    @abstractmethod
    def kaydet(self, harcamalar: list[Harcama]) -> None:
        ...