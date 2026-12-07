
# Hafta 4 - Hazır Modelle Nesne Tespiti

NeuraVix Yazılım Eğitim Kampı'nın dördüncü haftası kapsamında Ultralytics YOLO26 ve OpenCV kullanılarak nesne tespiti, sınıf filtreleme, trafik ışığı renk tespiti ve araç takibi uygulamaları gerçekleştirilmiştir. Ayrıca farklı YOLO modelleri ve güven eşikleri karşılaştırılmıştır.

## Görev 1 - YOLO Kurulumu ve Webcam Testi

- Ultralytics kütüphanesinin kurulması
- Hazır YOLO26n modelinin yüklenmesi
- Webcam üzerinden gerçek zamanlı nesne tespiti

## Görev 2 - Video Üzerinde Nesne Tespiti

- OpenCV ile trafik videosunun okunması
- Video karelerinin YOLO modeline verilmesi
- Tespit edilen nesnelerin etrafına kutu çizilmesi
- Nesne sınıflarının ve güven skorlarının gösterilmesi
- Anlık FPS değerinin hesaplanması

## Görev 3 - Sınıf Filtreleme ve Nesne Sayımı

- Güven eşiğinin 0.50 olarak belirlenmesi
- İnsan, otomobil, trafik ışığı ve DUR levhası sınıflarının filtrelenmesi
- Her karede tespit edilen nesnelerin sınıflarına göre sayılması
- Nesne sayaçlarının bilgi panelinde gösterilmesi

## Görev 4 - Trafik Işığı Rengi Tespiti

- YOLO tarafından tespit edilen trafik ışıklarının ROI olarak alınması
- Üçüncü haftada geliştirilen HSV tabanlı renk tespiti yönteminin kullanılması
- Kırmızı, sarı ve yeşil renk maskelerinin oluşturulması
- Tespit edilen renge göre trafik ışığı kutusunun ve etiketinin renklendirilmesi

## Görev 5 - Araç Takibi

- model.track() ile nesne takibinin gerçekleştirilmesi
- persist=True parametresi ile kareler arasında takip bilgilerinin korunması
- Tespit edilen otomobillere takip ID'lerinin atanması
- Araç ID'lerinin güven skorlarıyla birlikte gösterilmesi
- İşlenmiş videonun kaydedilmesi
- FFmpeg ile çıktı videosunun H.264 formatında sıkıştırılması

## Görev 6 - Veri Toplama ve Etiketleme

Beşinci haftada gerçekleştirilecek özel model eğitimi için takımın ortak Roboflow veri seti kullanılacaktır. Görsel seçimi ve etiketleme aşaması henüz tamamlanmamıştır.

## Bonus 1 - YOLO26n ve YOLO26s Karşılaştırması

Her iki model aynı trafik videosu, aynı nesne sınıfları ve 0.50 güven eşiği kullanılarak test edilmiştir.

| Ölçüm | YOLO26n | YOLO26s |
| --- | ---: | ---: |
| Güven eşiği | 0.50 | 0.50 |
| İşlenen kare sayısı | 850 | 850 |
| Ortalama FPS | 27.20 | 14.57 |
| Toplam tespit süresi (sn) | 31.25 | 58.35 |
| İnsan | 239 | 519 |
| Otomobil | 2402 | 3624 |
| Trafik ışığı | 227 | 472 |
| DUR levhası | 8 | 51 |
| Toplam tespit | 2876 | 4666 |

### Değerlendirme

- YOLO26n modeli yaklaşık 1.87 kat daha hızlı çalışmıştır.
- YOLO26s modeli yaklaşık %62.2 daha fazla nesne tespiti üretmiştir.
- YOLO26s modelinde özellikle insan, trafik ışığı ve DUR levhası tespit sayılarında belirgin artış gözlemlenmiştir.
- YOLO26n hız açısından, YOLO26s ise tespit sayısı açısından avantaj sağlamıştır.

## Bonus 2 - Güven Eşiği Karşılaştırması

YOLO26n modeli 0.25, 0.50 ve 0.75 güven eşiklerinde aynı trafik videosu üzerinde test edilmiştir.

| Ölçüm | 0.25 | 0.50 | 0.75 |
| --- | ---: | ---: | ---: |
| İşlenen kare sayısı | 850 | 850 | 850 |
| Ortalama FPS | 27.13 | 26.39 | 28.02 |
| Toplam tespit süresi (sn) | 31.33 | 32.21 | 30.34 |
| İnsan | 679 | 239 | 51 |
| Otomobil | 4604 | 2402 | 918 |
| Trafik ışığı | 500 | 227 | 40 |
| DUR levhası | 22 | 8 | 0 |
| Toplam tespit | 5805 | 2876 | 1009 |

### Değerlendirme

- Düşük güven eşiğinde daha fazla nesne tespit edilmiş ancak hatalı tespit riski artmıştır.
- Güven eşiği yükseldikçe gösterilen nesne sayısı azalmıştır.
- 0.75 güven eşiğinde DUR levhası tespiti yapılamamıştır.
- Güven eşiği değişiminin FPS üzerindeki etkisi, model değişiminin etkisine göre daha sınırlı kalmıştır.
- Mevcut uygulamalarda başlangıç değeri olarak 0.50 güven eşiği tercih edilmiştir.

Not: Tespit sayıları tüm video karelerinde yapılan tespitlerin toplamıdır. Benzersiz nesne sayılarını ifade etmez. Etiketlenmiş bir test verisi kullanılmadığı için bu sonuçlar kesin model doğruluğu olarak değerlendirilmemelidir. FPS ölçümlerine video okuma, kutu çizme, görüntüleme ve kaydetme süreleri dahil edilmemiştir.

## Kullanılan Teknolojiler

- Python
- NumPy
- OpenCV
- Ultralytics YOLO26
- FFmpeg

## Dosya Yapısı

| Dosya | Açıklama |
| --- | --- |
| nesne_tespiti.py | Temel YOLO nesne tespiti ve FPS hesaplama |
| filtreleme_sayma.py | Sınıf filtreleme ve nesne sayımı |
| trafik_isigi_yolo.py | YOLO ve HSV ile trafik ışığı renk tespiti |
| arac_takibi.py | ID tabanlı araç takibi ve video kaydetme |
| model_karsilastirma.py | YOLO26n ve YOLO26s karşılaştırması |
| guven_esigi_karsilastirma.py | Farklı güven eşiklerinin karşılaştırılması |
| trafik.mp4 | Orijinal test videosu |
| trafik_sonuc.mp4 | İşlenmiş sonuç videosu |

## Kurulum ve Çalıştırma

Gerekli Python kütüphaneleri:

```bash
pip install ultralytics opencv-python numpy
```

Projenin ana klasöründe gerekli model dosyalarının bulunması ve hafta4 klasöründe trafik.mp4 dosyasının yer alması gerekmektedir.

Terminalde hafta4 klasörüne girilerek aşağıdaki komutlar çalıştırılabilir:

```bash
python nesne_tespiti.py
python filtreleme_sayma.py
python trafik_isigi_yolo.py
python arac_takibi.py
python model_karsilastirma.py
python guven_esigi_karsilastirma.py
```

Q tuşuna basılarak görüntüleme işlemi sonlandırılabilir.

## Test Videosu

- Çözünürlük: 1280 x 720
- Süre: 34 saniye
- Video FPS: 25
- Toplam kare sayısı: 850

Kaynak: https://www.youtube.com/watch?v=brJqR9XXfyY

Videonun 15:06 - 15:40 aralığı test amacıyla kullanılmıştır.

İşlenmiş video FFmpeg ile sıkıştırılarak dosya boyutu yaklaşık 82.43 MB'dan 24.36 MB'a düşürülmüştür. Çözünürlük, FPS ve kare sayısı korunmuştur.

## Sonuç

Hazır YOLO26 modeli kullanılarak trafik videosu üzerinde nesne tespiti, sınıf filtreleme, nesne sayımı, trafik ışığı renk tespiti ve araç takibi gerçekleştirilmiştir.

Uzak nesnelerin algılanmasında, araç türlerinin sınıflandırılmasında ve Türkiye'deki DUR levhalarının tespitinde modelin bazı sınırlamaları gözlemlenmiştir.

Model ve güven eşiği karşılaştırmaları sonucunda işlem hızı ile tespit sayısı arasındaki ilişki incelenmiştir. Elde edilen gözlemler, beşinci haftada özel veri seti kullanılarak gerçekleştirilecek model eğitimi için temel oluşturmaktadır.