# ✈️ Türkiye Canlı Uçuş Radarı (SkyTrack)

Bu proje, OpenSky Network API kullanarak dünya üzerindeki uçuş verilerini çeken, yalnızca "Türkiye" tescilli uçakları filtreleyen ve bu uçakların anlık konumlarını, hızlarını ve irtifalarını veritabanına kaydederek web tabanlı dinamik bir harita üzerinde gösteren bir uygulamadır.

## 🚀 Proje Yapısı ve Dosyalar

*   **`kesif.py`**: OpenSky API'den ham verilerin çekilmesini test etmek için oluşturulmuş bir keşif betiğidir.
*   **`filtre_motoru.py`**: Çekilen ham OpenSky State Vector verilerinden (JSON) yalnızca Türkiye tescilli olan uçakları ayırt edip, kullanılabilir (hız çevrimi vb. yapılmış) JSON sözlüklerine (dictionary) çeviren filtre modülüdür.
*   **`radar_kayit.py`**: `filtre_motoru.py`'dan gelen temiz uçak verisini `veri/Turkiye_Ucaklari.db` isimli SQLite veritabanına, o anki zaman damgasıyla birlikte kaydeder.
*   **`radar_otopilot.py`**: `schedule` kütüphanesini kullanarak `radar_kayit.py` betiğini her 2 dakikada bir otomatik olarak tetikler ve veritabanını güncel tutar.
*   **`api_sunucusu.py`**: Veritabanındaki kayıtları ön yüze (frontend) sunan Flask tabanlı bir web/API sunucusudur. Ayrıca `dasboard.html` sayfasını kök dizinden sunarak CORS/güvenlik hatalarını önler.
*   **`dasboard.html`**: Kullanıcıya sunulan arayüzdür. Leaflet.js kütüphanesini kullanarak uçakların harita üzerindeki konumlarını gösterir. Ayrıca anlık uçak sayısı, ortalama hız ve irtifa gibi değerleri ekrana basar.

## ⚙️ Kurulum ve Çalıştırma

1. **Gereksinimlerin Yüklenmesi:**
   Proje bağımlılıklarını kurmak için terminalinizde şu komutu çalıştırın:
   ```bash
   pip install -r requirements.txt
   ```

2. **Otomatik Radar Sistemini (Otopilot) Başlatın:**
   Arka planda veritabanını düzenli olarak beslemek için aşağıdaki komutu bir terminal sekmesinde açık bırakın:
   ```bash
   python radar_otopilot.py
   ```
   *(Not: Veritabanında ilk verilerin oluşması için betiğin en az bir kere çalışmasını bekleyin).*

3. **Web ve API Sunucusunu Başlatın:**
   Arayüzü görebilmek ve API'yi yayına almak için ikinci bir terminal sekmesinde şunu çalıştırın:
   ```bash
   python api_sunucusu.py
   ```

4. **Kontrol Paneline Erişin:**
   Tarayıcınızı açın ve aşağıdaki adrese gidin:
   👉 **http://localhost:5000/**

## 🛠️ Kullanılan Teknolojiler

*   **Arka Plan (Backend)**: Python, SQLite3
*   **Sunucu & API**: Flask, Flask-CORS
*   **Veri Çekme & Otomasyon**: Requests, Schedule
*   **Ön Yüz (Frontend)**: HTML, CSS, Vanilla JS
*   **Harita Motoru**: Leaflet.js, OpenStreetMap
