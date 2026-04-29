import requests

url = "https://opensky-network.org/api/states/all"

print("📡 Radara bağlanılıyor... (Dünyadaki tüm uçaklar çekildiği için 3-5 saniye sürebilir)")
print("-" * 80)

response = requests.get(url)
raw_data = response.json()

plane_list = raw_data["states"]

total_plane = len(plane_list)

print(f"\n✅ Radar başarıyla bağlandı.")
print(f"✅ Toplam tespit edilen uçak sayısı: {total_plane}")

sample_plane = plane_list[0]

print("\nİlk uçak verisi (Örnek):")
print(sample_plane)