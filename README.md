# Steganografi ve Kriptografi Projesi

LSB (Least Significant Bit) steganografi ve AES-256 şifreleme ile görüntü içine gizli mesaj gizleyen Python uygulaması.

## Özellikler

- LSB tabanlı steganografi
- AES-256 şifreleme
- Kapasite hesaplama
- Streamlit web arayüzü
- Steganaliz (arayüz üzerinden)

## Gereksinimler

- **Python 3.10 veya üzeri** ([python.org](https://www.python.org/downloads/))
- Windows, macOS veya Linux
- İnternet (ilk kurulumda paket indirmek için)

Ayrıntılı kurulum ve sorun giderme için **[KURULUM.md](KURULUM.md)** dosyasına bakın.

## Hızlı başlangıç

Projeyi indirdikten sonra proje klasöründe:

### Windows

`run.bat` dosyasına çift tıklayın veya PowerShell/CMD içinde:

```bat
run.bat
```

### macOS / Linux

```bash
chmod +x run.sh
./run.sh
```

Tarayıcıda **http://localhost:8501** adresi açılır.

## Manuel kurulum

```bash
# Proje klasörüne girin
cd proje-klasoru

# Sanal ortam (önerilir)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Klasör yapısı

```
.
├── app.py                 # Streamlit arayüzü
├── run.bat / run.sh       # Tek tıkla çalıştırma
├── requirements.txt
├── src/
│   ├── lsb_module.py
│   ├── aes_module.py
│   ├── pipeline.py
│   ├── steganalysis.py
│   ├── project_paths.py   # Taşınabilir yol yardımcıları
│   └── temp_files.py
├── README.md
└── KURULUM.md
```

## Notlar

- `.venv` klasörü her bilgisayarda yeniden oluşturulur; projeyle birlikte paylaşmayın.
- **Panoya kopyala** (Linux): `xclip` veya `xsel` gerekebilir (`sudo apt install xclip`).

## Teknolojiler

- Python 3.10+
- Pillow, Cryptography, NumPy, SciPy, Streamlit, Matplotlib, scikit-image

## Yazar

Seray Esen — UBI 528 Ağ Güvenliği Dönem Projesi
