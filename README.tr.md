<div align="center">

<p align="right">
  <a href="https://github.com/sezercoder-bot"><img src="https://img.shields.io/badge/EN-21262d?style=flat-square" alt="English" /></a><a href="https://github.com/sezercoder-bot/sezercoder-bot/blob/main/README.tr.md"><img src="https://img.shields.io/badge/TR-c9a86a?style=flat-square" alt="Türkçe" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/hero-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/hero-dark.png">
  <img src="./profile/cards/hero-dark.png" alt="Sezer — Savunma güvenliği, yerel yapay zekâ ve sistemler" width="100%">
</picture>

[Projeler](PROJECTS.md) · [Çevrimdışı Laboratuvarlar](LABS.md) · [Depolar](https://github.com/sezercoder-bot?tab=repositories)

<br />

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/about-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/about-dark.svg">
  <img src="./profile/cards/about-dark.svg" alt="Hakkımda — git log" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/overview-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/overview-dark.svg">
  <img src="./profile/cards/overview-dark.svg" alt="Depo özeti ve dil dağılımı" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/streak-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/streak-dark.svg">
  <img src="./profile/cards/streak-dark.svg" alt="52 haftalık katkı grafiği" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/workflow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/workflow-dark.svg">
  <img src="./profile/cards/workflow-dark.svg" alt="Çevrimdışı kanıt akışı: AĞKOR → Yerel Çalışma Alanı → NOVA Core" width="100%">
</picture>

</div>

---

## Kategorilere Göre Depolar

### Savunma Güvenliği & Adli Bilişim
Çevrimdışı günlük korelasyonu, kanıt bütünlüğü doğrulaması ve savunma güvenliği laboratuvarları.

| Depo | Teknoloji | Özet |
| --- | --- | --- |
| [agkor](https://github.com/sezercoder-bot/agkor/releases/tag/v1.6.0) | C++ · Qt 6 · Rust | UTC tarih kapsamı ve uyarı zincirleriyle çevrimdışı Windows/Linux oturum korelasyonu (`v1.6.0`). |
| [nova-core](https://github.com/sezercoder-bot/nova-core/releases/tag/v1.6.0) | C++ · Python · SQLite | Çevrimdışı kanıt incelemesi için Python CLI ve SQLite sonuç geçmişine sahip C++ görev çekirdeği (`v1.6.0`). |
| [digital-forensics-lab](https://github.com/sezercoder-bot/digital-forensics-lab) | Python | SHA-256 doğrulama ve UTC zaman çizelgesi çıkarımı için kurgusal vaka çalışma alanı. |
| [network-visualizer](https://github.com/sezercoder-bot/network-visualizer) | C++ · Qt 6 | Protokole göre gruplanmış çevrimdışı ağ trafiği özetleri için masaüstü grafik aracı. |
| [rootkit-detection-education](https://github.com/sezercoder-bot/rootkit-detection-education) | Python | Kurgusal Linux süreç kayıtları üzerinde rootkit göstergelerini tespit etmeye yönelik iki dilli eğitim. |
| [prompt-injection-prevention-education](https://github.com/sezercoder-bot/prompt-injection-prevention-education) | Python | Yapay zekâ uygulamalarında prompt injection saldırılarını tanıma ve önleme alıştırmaları. |

### Yerel Yapay Zekâ & Ajan Araçları
Yerel LLM çalıştırıcıları, model kıyaslama, kodlama ajanı yetenekleri ve ses/komut araçları.

| Depo | Teknoloji | Özet |
| --- | --- | --- |
| [local-ai-tools](https://github.com/sezercoder-bot/local-ai-tools) | Python · Go · TypeScript | 50+ bağımlılıksız yapay zekâ aracı, MCP sunucusu, Ollama/llama.cpp çalıştırıcı ve uzak ağ geçidi. |
| [local-ollama-agent](https://github.com/sezercoder-bot/local-ollama-agent) | Python | Yerel model sohbeti, oturum geçmişi ve izin kontrollü kodlama araçları. |
| [local-ai-benchmark](https://github.com/sezercoder-bot/local-ai-benchmark) | Python | Kurulu Ollama modellerini kesin yanıt senaryoları, süre ve bellek örnekleriyle kıyaslama aracı. |
| [ollama-models](https://github.com/sezercoder-bot/ollama-models) | JavaScript | Yerel Ollama kurulumundaki modellerin envanteri ve meta verileri. |
| [agent-skills](https://github.com/sezercoder-bot/agent-skills) | JavaScript | Kod inceleme ve kodlama ajanı orkestrasyonu için yeniden kullanılabilir Türkçe yetenekler. |
| [freefall-tr](https://github.com/sezercoder-bot/freefall-tr) | Python | Linux, Türkçe ses/komut, oyun modu ve hibrit arayüz odaklı Freefall çatallanması. |

### Sistemler, Linux & Gömülü Donanım
Sistem telemetrisi, araç veri yolu simülasyonu, Raspberry Pi panelleri ve Debian yapılandırması.

| Depo | Teknoloji | Özet |
| --- | --- | --- |
| [linux-system-monitor](https://github.com/sezercoder-bot/linux-system-monitor) | Rust | CPU, bellek, disk, süreçler ve isteğe bağlı NVIDIA metrikleri için terminal monitörü. |
| [canbus-lab](https://github.com/sezercoder-bot/canbus-lab) | C++ · Python | Kurgusal CAN çerçeveleri için C++ sürüş simülatörü ve Python grafik çizici. |
| [pi-control-center](https://github.com/sezercoder-bot/pi-control-center) | JavaScript | Raspberry Pi OS ve Linux için canlı grafikli yerel kontrol paneli. |
| [arduino-projects](https://github.com/sezercoder-bot/arduino-projects) | C++ | Seri örnekleme, I2C LCD ve PWM parlaklık kontrolü için Arduino Uno R3 projeleri. |
| [debian-dotfiles](https://github.com/sezercoder-bot/debian-dotfiles) | JavaScript · Lua | Türkçe klavye ayarlarıyla Hyprland, Lua ve Kitty için titanyum ve altın teması. |

### Oyunlar & Oynanabilir Sürümler
Herkese açık demolar ve ikili sürümler.

| Depo | Teknoloji | Özet |
| --- | --- | --- |
| [divine-call-demo](https://github.com/sezercoder-bot/divine-call-demo) | Sürümler | *Divine Call* için herkese açık Windows demosu ve oynanabilir sürüm. |
| [divine-call-releases](https://github.com/sezercoder-bot/divine-call-releases) | Sürümler | *Divine Call* için kapalı kaynak Windows uygulama sürümleri (`.exe`). |

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/footer-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/footer-dark.svg">
  <img src="./profile/cards/footer-dark.svg" alt="git push origin main" width="100%">
</picture>

**[Ayrıntılı proje rehberini oku](PROJECTS.md)** · **[Üç çevrimdışı deneyi dene](LABS.md)**

<sub>2026-12-26 tarihli açık depo özeti (bu profil deposu hariç 19 proje deposu).</sub>

</div>
