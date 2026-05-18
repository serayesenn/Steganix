# Kurulum ve Çalıştırma Kılavuzu

Bu dosya, projeyi **başka bir bilgisayarda** ilk kez kurmak ve çalıştırmak için gereken adımları anlatır.

---

## Gereksinimler

| Gereksinim | Açıklama |
|------------|----------|
| Python | **3.10 veya üzeri** ([python.org/downloads](https://www.python.org/downloads/)) |
| İşletim sistemi | Windows 10/11, macOS veya Linux |
| İnternet | İlk kurulumda paketler indirilir |
| Disk | Yaklaşık 500 MB (sanal ortam + kütüphaneler) |

**Windows’ta Python kurarken:** Kurulum sihirbazında **“Add Python to PATH”** kutusunu işaretleyin.

---

## Projeyi bilgisayara alma

1. Projeyi ZIP olarak indirin **veya** USB / ağ paylaşımı ile kopyalayın.
2. Klasörü istediğiniz yere çıkarın (örnek: `C:\Projeler\steganografi` veya `~/Desktop/steganografi`).
3. **`.venv` klasörünü kopyalamayın** — her bilgisayarda yeniden oluşturulur.

Gerekli dosyaların olduğundan emin olun:

- `app.py`
- `requirements.txt`
- `run.bat` (Windows)
- `run.sh` (macOS / Linux)
- `src/` klasörü
- `steganix_logo.svg`

---

## Yöntem 1 — Otomatik (önerilen)

### Windows

1. Proje klasörünü açın.
2. **`run.bat`** dosyasına çift tıklayın.
3. İlk seferde sanal ortam oluşur ve paketler yüklenir (birkaç dakika sürebilir).
4. Komut penceresinde şu satırı görünce tarayıcıyı açın:

   ```
   Uygulama baslatiliyor: http://localhost:8501
   ```

5. Tarayıcıda adres: **http://localhost:8501**

Uygulamayı kapatmak için siyah komut penceresinde **Ctrl + C** tuşlarına basın.

**Alternatif (PowerShell veya CMD):**

```bat
cd C:\yol\proje\klasoru
run.bat
```

### macOS / Linux

1. Terminal açın.
2. Proje klasörüne gidin:

   ```bash
   cd /yol/proje/klasoru
   ```

3. Script’e çalıştırma izni verin (yalnızca ilk sefer):

   ```bash
   chmod +x run.sh
   ```

4. Çalıştırın:

   ```bash
   ./run.sh
   ```

5. Tarayıcıda **http://localhost:8501** adresini açın.

Kapatmak için terminalde **Ctrl + C**.

---

## Yöntem 2 — Manuel kurulum

Otomatik script çalışmazsa aşağıdaki adımları uygulayın.

### Adım 1: Proje klasörüne girin

**Windows (CMD veya PowerShell):**

```bat
cd C:\yol\proje\klasoru
```

**macOS / Linux:**

```bash
cd /yol/proje/klasoru
```

### Adım 2: Sanal ortam oluşturun

```bash
python -m venv .venv
```

`python` bulunamazsa `python3` deneyin:

```bash
python3 -m venv .venv
```

### Adım 3: Sanal ortamı etkinleştirin

**Windows (CMD):**

```bat
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

PowerShell “script çalıştırma devre dışı” derse, yönetici olmadan bir kez:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

Komut satırının başında `(.venv)` görünür.

### Adım 4: Bağımlılıkları yükleyin

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Adım 5: Uygulamayı başlatın

```bash
streamlit run app.py
```

Tarayıcı otomatik açılmazsa elle gidin: **http://localhost:8501**

---

## Uygulama kullanımı (kısa)

| Sekme | Ne yapar? |
|-------|-----------|
| Mesaj gizle | Görüntü + metin + şifre → steganografik görüntü indir |
| Mesaj çıkar | Steganografik görüntü + şifre → gizli metin |
| Kapasite | Görüntüye ne kadar veri sığar gösterir |
| Steganaliz | Orijinal ve stego görüntüyü karşılaştırır |

Desteklenen görüntü formatları: **PNG, JPG, JPEG, BMP**

---

## Sık karşılaşılan sorunlar

### “python tanınmıyor” / “python is not recognized”

- Python kurulu değil veya PATH’e eklenmemiş.
- [python.org](https://www.python.org/downloads/) üzerinden yeniden kurun; Windows’ta **Add to PATH** seçeneğini işaretleyin.
- Kurulumdan sonra terminali kapatıp yeniden açın.

### `pip install` çok yavaş veya hata veriyor

- İnternet bağlantısını kontrol edin.
- Kurumsal ağdaysanız proxy ayarı gerekebilir; IT biriminize danışın.

### Port 8501 kullanımda

Başka bir port ile çalıştırın:

```bash
streamlit run app.py --server.port 8502
```

Tarayıcıda: **http://localhost:8502**

### Linux’ta “Panoya kopyala” çalışmıyor

Terminalde:

```bash
sudo apt install xclip
```

(Debian/Ubuntu; diğer dağıtımlarda `xclip` veya `xsel` paketini kurun.)

### Antivirüs / Windows SmartScreen uyarısı

`run.bat` yalnızca Python sanal ortamı oluşturur ve Streamlit başlatır. Güvenmiyorsanız **Yöntem 2 — Manuel kurulum** adımlarını kullanın.

---

## Özet — en kısa yol

| Platform | Ne yapmalı? |
|----------|-------------|
| **Windows** | `run.bat` çift tık → tarayıcıda `http://localhost:8501` |
| **macOS / Linux** | `chmod +x run.sh` → `./run.sh` → `http://localhost:8501` |

Sorun olursa bu dosyadaki **Manuel kurulum** bölümünü izleyin.
