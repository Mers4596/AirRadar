from flask import Flask, jsonify, send_file
from flask_cors import CORS
import sqlite3
import os

# Garsonu (API Sunucusunu) oluşturuyoruz
app = Flask(__name__)
CORS(app) # Güvenlik görevlisine "Gelenlere zorluk çıkarma, hepsi bizim siteden" diyoruz.

# Ana sayfa (Dashboard'u sunan rota)
@app.route('/')
def ana_sayfa():
    # Güvenlik hatalarını (CORS/file://) önlemek için HTML'yi Flask üzerinden sunuyoruz
    return send_file('dasboard.html')

# JS'nin veriyi isteyeceği adres (Menüdeki yemek adı gibi)
@app.route('/api/ucaklar', methods=['GET'])
def ucaklari_servis_et():
    # 1. Mutfağa (Veritabanına) Gir
    baglanti = sqlite3.connect("veri/Turkiye_Ucaklari.db")
    cursor = baglanti.cursor()
    
    # 2. Bütün uçuş geçmişini zamana göre sırayla al
    cursor.execute("SELECT plane_code, country, speed, height, lat, lon FROM flight_journey ORDER BY time ASC")
    satirlar = cursor.fetchall()
    baglanti.close()

    # 3. Veriyi JS'nin istediği JSON Matruşkasına Çevir (Veri Şekillendirme)
    ucak_sozlugu = {}
    
    for satir in satirlar:
        kod, ulke, hiz, yukseklik, lat, lon = satir
        
        # Eğer bu uçağı ilk defa görüyorsak, ona özel bir kutu aç
        if kod not in ucak_sozlugu:
            ucak_sozlugu[kod] = {
                "plane_code": kod,
                "country": ulke,
                "history": [] # İz bırakacağı noktalar
            }
            
        # Uçağın güncel durumunu sürekli güncelle (en son satır en güncelidir)
        ucak_sozlugu[kod]["speed"] = hiz
        ucak_sozlugu[kod]["height"] = yukseklik
        # Leaflet haritası genellikle [Enlem, Boylam] şeklinde sever
        ucak_sozlugu[kod]["current_pos"] = [lat, lon] 
        
        # Geçtiği her noktayı "history" listesine ekle ki JS çizgiyi çizebilsin
        ucak_sozlugu[kod]["history"].append([lat, lon])

    # Sözlüğü listeye çevirip gönder (Garson tabağı masaya götürüyor)
    return jsonify(list(ucak_sozlugu.values()))

# API Sunucusunu 5000 numaralı portta (kapıda) çalıştır
if __name__ == '__main__':
    print("🚀 API Garsonu göreve hazır! http://localhost:5000/api/ucaklar adresinde bekliyor...")
    app.run(port=5000, debug=True)