import requests



def filter_turkey_planes():
    url = "https://opensky-network.org/api/states/all"

    response = requests.get(url)
    raw_data = response.json()

    plane_list = raw_data["states"]

    filtered_Turkey_planes = []

    kmh_transformation = 3.6
    # 2. UÇAKLARI FİLTRELEME
    for plane in plane_list:
        country_name = plane[2]

        if country_name == "Turkey":
            raw_speed = plane[9]
            if raw_speed is not None:
                real_speed = raw_speed * kmh_transformation
            else:
                real_speed = 0
            
            cleaned_plane = {
                "plane_code" : plane[0],
                "origin_country" : plane[2],
                "height" : plane[7],
                "speed_kmh" : real_speed,
                "longitude" : plane[5],
                "latitude" : plane[6]
            }

            filtered_Turkey_planes.append(cleaned_plane)

    return filtered_Turkey_planes

if __name__ == "__main__":
    print(f"\n🇹🇷 Tespit edilen Türkiye kayıtlı uçak sayısı: {len(filtered_Turkey_planes)}")

    print("\n✈️ ÖRNEK TÜRK UÇAKLARI:")
    for plane in filtered_Turkey_planes[:3]:
        print(plane)

