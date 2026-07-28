
### Proje: Harcama Takip

Basit bir harcama takip uygulamasını (harcama ekle, listele, topla) bilerek
küçük tuttum — çünkü bu repoda yıldız *özellikler* değil, *mimari* kararlar.
Aynı uygulamayı üç farklı mimariyle yazdım:

| Klasör | Mimari | Ana Fikir |
|--------|--------|-----------|
| `01_monolitik` | Monolitik | Her şey tek fonksiyonda. Referans (kasıtlı olarak "kötü"). |
| `02_katmanli` | Katmanlı (Layered) | Sunum / iş mantığı / veri katmanlarına ayrım. |
| `03_hexagonal` | Hexagonal (Ports & Adapters) | İş mantığı izole bir çekirdek; bağımlılıklar içeri akar. |

Her sürüm bir öncekinin sorunlarını çözer. Karşılaştırmalı analiz `analiz.md`'de.

## İçerik

- **`harcama-takip/`** — Aynı uygulamanın üç mimari sürümü.
- **`analiz.md`** — Her sürümün coupling & cohesion analizi ve karşılaştırması.
- **`notlar.md`** — Yazılım mimarisi türleri üzerine kavram notları.
- **`SOZLUK.md`** — Temel mimari kavramlarının kendi cümlelerimle tanımları.

