# Açıklama
Program 2 Node'dan oluşuyor. Sunucunun görevi gelen veriyi işleyip hedefe uzaklığı hesaplamak. 

## Komutlar

**Derleme:**

```bash
colcon build
source install/setup.bash
```

**Terminal 1 – Sunucu:**

```bash
source install/setup.bash
ros2 run enro_uzaklik uzaklik_sunucu
```

**Terminal 2 – İstemci:**

```bash
source install/setup.bash
ros2 run enro_uzaklik uzaklik_istemci
```

**Terminal 3 – Servisi elle çağırma (isteğe bağlı):**

```bash
source install/setup.bash
ros2 service call /enro/uzaklik_kontrol enro_interfaces/srv/UzaklikKontrol \
  "{robot_x: 0.0, robot_y: 0.0, hedef_x: 3.0, hedef_y: 4.0, yakinlik_esigi_m: 6.0}"
```

# Cevaplar

![Cevaplar](cevaplar.png)

## Topic çıktısı

Ayrı bir terminalde topic dinlenir:

```bash
source install/setup.bash
ros2 topic echo /enro/hedef_uzakligi
```


![Topic çıktısı](topic_cikti.png)

Beşinci örnekte yakınlık eşiği 0 olduğu için istek geçersizdir. Sunucu basarili=False ile hata açıklaması döndürür ve topic'e **yayın yapmaz**. Bu yüzden yukarıda beşinci bir data satırı yoktur.
