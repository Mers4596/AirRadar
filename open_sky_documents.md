# OpenSky Network State Vector Veri Dokümantasyonu

Bu doküman, OpenSky Network API'sinden elde edilen "State Vector" (Durum Vektörü) verilerinin detaylı açıklamasını, veri tiplerini ve kullanım alanlarını içermektedir.

## 📋 İçindekiler
1. [Genel Bakış](#genel-bakış)
2. [State Vector Veri Yapısı (Alanlar)](#state-vector-veri-yapısı-alanlar)
3. [Detaylı Alan İncelemeleri](#detaylı-alan-incelemeleri)
    - [Zaman Alanları](#zaman-alanları)
    - [Konum ve İrtifa](#konum-ve-irtifa)
    - [Hareket ve Yön](#hareket-ve-yön)
    - [Özel Durumlar (Squawk & SPI)](#özel-durumlar-squawk--spi)
4. [Referans Tabloları](#referans-tabloları)
    - [Position Source (Konum Kaynağı)](#position-source-konum-kaynağı)
    - [Aircraft Category (Hava Aracı Kategorisi)](#aircraft-category-hava-aracı-kategorisi)
5. [Örnek Veri Analizi](#örnek-veri-analizi)

---

## 1. Genel Bakış
OpenSky API, belirli bir zaman diliminde tespit edilen tüm uçuşların durum vektörlerini sağlar. Her bir vektör, bir uçağın o anki konumunu, irtifasını, hızını ve kimlik bilgilerini içeren bir JSON dizisi (array) formatındadır. Bu yapı bant genişliği tasarrufu sağlamak için key-value (anahtar-değer) çiftleri yerine sabit indeksli dizi olarak sunulur.

---

## 2. State Vector Veri Yapısı (Alanlar)

Aşağıdaki tablo, bir vektör içindeki verilerin indeks sırasına göre tam listesini gösterir:

| İndeks | Alan Adı        | Veri Tipi | Temel Açıklama |
|-------:|----------------|----------|----------------|
| 0 | `icao24` | string | Uçağın benzersiz ICAO 24-bit transponder adresi (hex formatında). |
| 1 | `callsign` | string | Uçağın çağrı adı (uçuş kodu). Maks. 8 karakter (Örn: `THY1234`). |
| 2 | `origin_country` | string | Uçağın tescilli olduğu ülke (Örn: `Turkey`). |
| 3 | `time_position` | int | Son konum bilgisinin alındığı Unix zaman damgası. |
| 4 | `last_contact` | int | Uçaktan alınan son geçerli mesajın Unix zaman damgası. |
| 5 | `longitude` | float | Boylam (WGS-84, decimal derece). |
| 6 | `latitude` | float | Enlem (WGS-84, decimal derece). |
| 7 | `baro_altitude` | float | Barometrik irtifa (metre cinsinden). |
| 8 | `on_ground` | boolean | Uçağın yerde olup olmadığını belirtir (`true`/`false`). |
| 9 | `velocity` | float | Uçağın yer hızı (metre/saniye). |
| 10 | `true_track` | float | Uçağın yönü (Kuzey=0°, saat yönünde derece). |
| 11 | `vertical_rate` | float | Dikey hız (metre/saniye). Pozitif=tırmanış, negatif=alçalma. |
| 12 | `sensors` | int[] | Veriyi sağlayan sensör ID'lerinin listesi (Genelde `null` döner). |
| 13 | `geo_altitude` | float | Geometrik (GPS tabanlı) irtifa (metre). |
| 14 | `squawk` | string | Transponder (SSR) kodu (4 haneli oktal sayı). |
| 15 | `spi` | boolean | Özel amaçlı gösterge (Special Purpose Indicator). |
| 16 | `position_source` | int | Konum verisinin kaynağı (0=ADS-B, 1=ASTERIX vb.). |
| 17 | `category` | int | Hava aracı kategorisi (Helikopter, planör, yolcu uçağı vb.). |

---

## 3. Detaylı Alan İncelemeleri

### ⏱️ Zaman Alanları
Zaman verileri her zaman **Unix Timestamp (saniye)** formatındadır.
- **`time_position` (İndeks 3):** Uçağın konumunun (enlem/boylam) son tespit edildiği saniyedir. Eğer uçak uzun süredir konum verisi göndermiyorsa, bu değer eski olabilir.
- **`last_contact` (İndeks 4):** Uçağın ağ ile en son iletişim kurduğu saniyedir. Herhangi bir sinyal (konum içermese bile) bu zamanlayıcıyı günceller.

### 🌍 Konum ve İrtifa
- **`latitude` & `longitude` (İndeks 6 & 5):** WGS-84 formatında ondalık derece olarak verilir. Güney ve Batı yarımküreler için negatif değerler alır.
- **`baro_altitude` (İndeks 7):** Uçağın altimetresi tarafından standart basınca (1013.25 hPa / 29.92 inHg) göre ölçülen irtifadır.
- **`geo_altitude` (İndeks 13):** Uçağın GPS alıcısı tarafından ölçülen gerçek yüksekliğidir. Hava durumu ve basınçtan bağımsızdır. Genellikle `baro_altitude` ile arasında küçük farklar olur.

### ✈️ Hareket ve Yön
- **`velocity` (İndeks 9):** Uçağın yere göre hızıdır (Ground Speed). Metre/saniye (m/s) cinsindendir. Kilometre/saat (km/h) çevrimi için değeri `3.6` ile, knot için `1.94384` ile çarpabilirsiniz.
- **`true_track` (İndeks 10):** Uçağın gerçek kuzeye göre gidiş yönüdür (0-359.9 derece arası).
  - `0°`: Tam Kuzey
  - `90°`: Tam Doğu
  - `180°`: Tam Güney
  - `270°`: Tam Batı
- **`vertical_rate` (İndeks 11):** Yükselme veya alçalma hızı (m/s). Örneğin `-5.5`, saniyede 5.5 metre alçaldığını gösterir.

### 🚨 Özel Durumlar (Squawk & SPI)
- **`squawk` (İndeks 14):** ATC (Hava Trafik Kontrolü) tarafından atanan 4 haneli kod. Önemli acil durum kodları:
  - `7500`: Uçak kaçırılma (Hijack)
  - `7600`: Telsiz arızası (Radio failure)
  - `7700`: Genel acil durum (Emergency)
- **`spi` (İndeks 15):** ATC uçağın panelindeki "IDENT" butonuna basmasını istediğinde `true` olur. Uçağın radar ekranında parlamasını sağlar.

---

## 4. Referans Tabloları

### 📡 Position Source (Konum Kaynağı)
Verinin hangi teknoloji ile elde edildiğini gösterir.

| Değer | Kaynak Teknolojisi | Açıklama |
|------:|--------------------|----------|
| `0` | **ADS-B** | Uçağın doğrudan kendi GPS verisini şifresiz yayınlaması. (En hassas) |
| `1` | **ASTERIX** | Eurocontrol standartlarındaki radar/sensör verisi. |
| `2` | **MLAT** | Çoklu alıcı (Multilateration). Eski transponderlar için konumun zaman farkından hesaplanması. |
| `3` | **FLARM** | Çarpışma önleme sistemi. Genellikle planörler ve küçük hava araçları kullanır. |

### 🚁 Aircraft Category (Hava Aracı Kategorisi)
Uçağın tipini sınıflandırır.

| Değer | Kategori Tipi | Açıklama / Örnek |
|------:|--------------|------------------|
| `0` | Bilgi yok | Sistem kategori bilgisi alamamış. |
| `1` | ADS-B bilgi yok | Emitter kategorisi gönderilmemiş. |
| `2` | Hafif Uçak | < 15,500 lbs (Örn: Cessna 172) |
| `3` | Küçük Uçak | 15,500 - 75,000 lbs (Örn: İş jetleri) |
| `4` | Büyük Uçak | 75,000 - 300,000 lbs (Örn: Boeing 737, Airbus A320) |
| `5` | Yüksek Türbülans | Wake vortex'i büyük olan araçlar (Örn: B757) |
| `6` | Ağır Uçak | > 300,000 lbs (Örn: Boeing 747, Airbus A380) |
| `7` | Yüksek Performans | 5g ve 400 knot üzeri kapasiteli (Savaş uçakları) |
| `8` | Helikopter | Tüm helikopter türleri |
| `9` | Planör | Motorsuz hava araçları |
| `10` | Balon / Zeplin | Havadan hafif araçlar |
| `11` | Paraşütçü | Atlayış yapan paraşütçüler |
| `12` | Ultra Hafif | Microlight, yamaç paraşütü vb. |
| `13` | Rezerve | İleride kullanılmak üzere ayrılmış |
| `14` | İHA (Drone) | İnsansız Hava Araçları |
| `15` | Uzay Aracı | Yörünge altı / uzay araçları |
| `16-20` | Yer Araçları ve Engeller | Acil durum araçları, anten kuleleri vb. |

---

## 5. Örnek Veri Analizi

API'den dönen tipik bir dizi (array):

```json
[
  "4b1805",      // icao24: Uçağın hex kodu
  "THY1234 ",    // callsign: THY uçuşu (8 karaktere tamamlamak için boşluk olabilir)
  "Turkey",      // origin_country: Kayıtlı olduğu ülke
  1714380000,    // time_position: Konumun belirlendiği an
  1714380005,    // last_contact: Son iletişim anı (5 sn geçmiş)
  32.8597,       // longitude: Boylam (Doğu)
  39.9334,       // latitude: Enlem (Kuzey - Ankara civarı)
  10668.0,       // baro_altitude: Yaklaşık 35,000 feet irtifa (10668 metre)
  false,         // on_ground: Uçak havada
  230.5,         // velocity: Hız ~ 830 km/h (230.5 * 3.6)
  90.0,          // true_track: Tam Doğu yönünde uçuyor
  2.5,           // vertical_rate: Saniyede 2.5 metre tırmanıyor
  null,          // sensors: Sensör bilgisi yok
  10972.0,       // geo_altitude: Gerçek yüksekliği 10,972 metre
  "7000",        // squawk: Standart VFR/IFR izleme kodu
  false,         // spi: IDENT butonu basılı değil
  0,             // position_source: Veri doğrudan uçağın ADS-B'sinden gelmiş
  4              // category: Büyük yolcu uçağı
]
```