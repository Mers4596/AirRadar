import schedule
import time
import subprocess
from datetime import datetime

def radari_calistir():
    su_an = datetime.now().strftime("%H:%M:%S")
    print(f"\n[{su_an}] 🚀 Otopilot tetiklendi! Uçaklar taranıyor...")
    try:
        # Kendi kodumuzu terminalden çalıştırıyoruz
        subprocess.run(["python", "radar_kayit.py"], check=True)
    except Exception as e:
        print(f"❌ Bir hata oluştu: {e}")

# Her 2 dakikada bir radarı çalıştır
schedule.every(2).minutes.do(radari_calistir)

print("✈️ HAVACILIK OTOPİLOTU DEVREDE ✈️")
print("Sistem her 2 dakikada bir veritabanını güncelleyecek. Lütfen bu pencereyi açık bırakın.")

# İlk çalışmayı hemen yapsın, 2 dakika beklemeyelim
radari_calistir()

# Sonsuz döngü ile zamanı bekle
while True:
    schedule.run_pending()
    time.sleep(1)