"""
Steganografi + Kriptografi Streamlit Uygulaması
Profesyonel ve Modern Arayüz
"""

import streamlit as st
import os
import base64
from PIL import Image
from io import BytesIO
import pyperclip

from src.project_paths import ensure_project_on_path, project_path
from src.temp_files import temp_png_path

ensure_project_on_path()
_APP_DIR = project_path()

from src.pipeline import SteganographyPipeline
from src.lsb_module import LSBSteganography
from src.aes_module import AESEncryption
from src.steganalysis import Steganalysis


def _bullet_list(items):
    """Madde madde dikey liste (Streamlit markdown)."""
    return "\n".join(f"- {item}" for item in items)


# ============================================================================
# SAYFA KONFIGÜRASYONU
# ============================================================================
st.set_page_config(
    page_title="Steganografi",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com',
        'Report a bug': "https://github.com",
        'About': "# Steganografi ve Kriptografi Uygulaması"
    }
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Exo+2:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');
    
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --success-color: #10b981;
        --danger-color: #ef4444;
        /* Genel okunabilirlik (~%12); logo genişliği metin ölçeğiyle uyumlu */
        --app-body-size: 1.125rem;
    }
    
    /* Uygulama geneli: gövde metni biraz büyük */
    .stApp {
        font-size: var(--app-body-size) !important;
    }
    [data-testid="stSidebar"] {
        font-size: 1.0625rem !important;
    }
    
    .stApp .stMarkdown h1 {
        font-size: 2.35rem !important;
        line-height: 1.2 !important;
    }
    .stApp .stMarkdown h2 {
        font-size: 1.9rem !important;
        line-height: 1.25 !important;
    }
    .stApp .stMarkdown h3 {
        font-size: 1.55rem !important;
        line-height: 1.3 !important;
    }
    
    body, .main {
        font-family: 'Inter', sans-serif;
        padding-top: 0;
    }
    
    /* Logonun üstündeki fazla boşluk (Streamlit varsayılan üst padding) */
    section[data-testid="stMain"] > div {
        padding-top: 0 !important;
    }
    [data-testid="stMain"] .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 1rem !important;
    }
    .main .block-container {
        padding-top: 0.5rem !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
        padding: 15px;
        border-radius: 8px;
        display: flex;
        justify-content: center;
        align-items: center;
        flex-wrap: wrap;
        font-family: 'Inter', sans-serif;
    }
    
    .stTabs [role="tab"] {
        color: #1f2937 !important;
        font-weight: 600 !important;
        font-size: 1.4rem !important;
        letter-spacing: 0.02em !important;
        font-feature-settings: "kern" 1, "liga" 1 !important;
        background-color: #f0f1f6 !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
        padding: 16px 34px !important;
        border: 2px solid transparent !important;
        min-width: 170px !important;
        text-align: center !important;
        font-family: 'Inter', sans-serif;
    }
    /* Streamlit sekme metni iç sarmalayıcıları */
    .stTabs [role="tab"] p,
    .stTabs [role="tab"] span {
        font-size: inherit !important;
    }
    
    .stTabs [role="tab"]:hover {
        background-color: #e0e3f5 !important;
        color: #6366f1 !important;
        border-color: #6366f1 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(99, 102, 241, 0.2) !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #6366f1 !important;
        color: white !important;
        border-radius: 8px !important;
        border-color: #6366f1 !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4) !important;
        font-weight: 700 !important;
    }
    
    .card {
        background-color: #f9fafb;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #e5e7eb;
        margin: 10px 0;
        font-family: 'Inter', sans-serif;
    }
    
    .stButton > button {
        width: 100%;
        padding: 14px 26px;
        font-weight: 600;
        font-size: 1.05rem !important;
        border-radius: 8px;
        border: none;
        transition: all 0.3s ease;
        font-family: 'Inter', sans-serif;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
    }
    
    .stDownloadButton > button {
        width: 100%;
        padding: 14px 26px;
        font-weight: 600;
        font-size: 1.05rem !important;
        border-radius: 8px;
        font-family: 'Inter', sans-serif;
    }
    
    h1 {
        color: #1f2937;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        font-size: 2.35rem !important;
        letter-spacing: 0.5px;
    }
    
    h2, h3 {
        color: #1f2937;
        font-family: 'Exo 2', sans-serif;
        font-weight: 600;
        font-size: 1.65rem !important;
    }
    
    h4, h5, h6 {
        color: #1f2937;
        background-color: transparent;
        font-size: 1.25rem !important;
        font-weight: 600 !important;
        margin-top: 20px !important;
        margin-bottom: 15px !important;
        padding: 10px 0 !important;
        border-bottom: 2px solid #e5e7eb;
        font-family: 'Exo 2', sans-serif;
    }
    
    code, pre, .stCodeBlock {
        font-family: 'JetBrains Mono', monospace;
        font-weight: 500;
        font-size: 0.95em !important;
    }
    
    .info-box {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
        font-family: 'Inter', sans-serif;
    }
    
    .success-box {
        background-color: #d1fae5;
        border-left: 4px solid #10b981;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
        font-family: 'Inter', sans-serif;
    }
    
    .error-box {
        background-color: #fee2e2;
        border-left: 4px solid #ef4444;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
        font-family: 'Inter', sans-serif;
    }
    
    p, label, button, input, textarea, select {
        font-family: 'Inter', sans-serif;
    }
    
    /* Metrikler, bilgi kutuları, form alanları */
    [data-testid="stMetricValue"] {
        font-size: 1.85rem !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 1rem !important;
    }
    [data-testid="stMetricDelta"] {
        font-size: 0.95rem !important;
    }
    div[data-testid="stCaption"] {
        font-size: 0.95rem !important;
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox [data-baseweb="select"] {
        font-size: 1.05rem !important;
    }
    div[data-baseweb="notification"] {
        font-size: 1.05rem !important;
    }
    
    /* Sonuç görüntü — sağ kolon, tam genişlik */
    [data-testid="stVerticalBlock"]:has(.stego-result-marker) [data-testid="column"]:last-child [data-testid="stImage"] img {
        width: 100% !important;
        max-height: 72vh !important;
        object-fit: contain !important;
        border-radius: 10px;
        box-shadow: 0 8px 28px rgba(15, 23, 42, 0.18);
    }
    
    .stego-result-note {
        background: rgba(99, 102, 241, 0.08);
        border-left: 4px solid #6366f1;
        padding: 0.95rem 1.2rem;
        border-radius: 0 10px 10px 0;
        margin-top: 0.75rem;
        font-size: 1rem;
        line-height: 1.55;
        font-family: 'Inter', sans-serif;
    }
    
    .stego-result-note strong {
        color: #6366f1;
    }
    
    @media (prefers-color-scheme: dark) {
        .stego-result-note {
            background: rgba(99, 102, 241, 0.14);
        }
    }
    
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE (Veri Hafızası)
# ============================================================================
if 'uploaded_image' not in st.session_state:
    st.session_state.uploaded_image = None
if 'stego_image' not in st.session_state:
    st.session_state.stego_image = None
if 'extracted_message' not in st.session_state:
    st.session_state.extracted_message = None
if 'hide_result' not in st.session_state:
    st.session_state.hide_result = None


def _pil_image_to_png_bytes(image: Image.Image) -> bytes:
    buf = BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


def render_stego_result(image: Image.Image, result: dict) -> None:
    """Özet solda; steganografik görüntü sağda, büyük boyutta."""
    st.markdown('<span class="stego-result-marker"></span>', unsafe_allow_html=True)
    st.markdown("---")

    summary_col, result_col = st.columns([0.36, 0.64], gap="large")

    with summary_col:
        st.success("Mesaj başarıyla gizlendi!")

        m1, m2 = st.columns(2)
        with m1:
            st.metric("Mesaj Boyutu", f"{result['message_size']} B")
            st.metric("Kapasite", f"{result['capacity'] / 1024:.1f} KB")
        with m2:
            st.metric("Şifrelenmiş+Tuz", f"{result['encrypted_size']} B")
            st.metric("Kalan", f"{result['remaining_capacity'] / 1024:.1f} KB")

        st.markdown(
            """
            <div class="stego-result-note">
                <strong>Not:</strong> Bu görüntü içinde şifrelenmiş mesaj var.
                Sadece doğru şifreyle çıkarılabilir.
            </div>
            """,
            unsafe_allow_html=True,
        )

    png_bytes = _pil_image_to_png_bytes(image)

    with result_col:
        st.markdown("#### Sonuç Görüntü")
        st.image(
            image,
            caption="Steganografik Görüntü (Gizli Mesaj İçeriyor)",
            use_container_width=True,
        )
        st.download_button(
            label="Görüntüyü İndir",
            data=png_bytes,
            file_name="steganographic_image.png",
            mime="image/png",
            use_container_width=True,
            type="primary",
            key="download_stego_result",
        )


def render_extract_result(message: str) -> None:
    """Çıkarılan mesajı profesyonel olarak göster. Mesaj solda, işlemler sağda."""
    st.markdown('<span class="stego-result-marker"></span>', unsafe_allow_html=True)
    st.markdown("---")

    message_col, actions_col = st.columns([0.64, 0.36], gap="large")

    with message_col:
        st.success("Mesaj başarıyla çıkarıldı!")
        
        st.markdown("#### Çıkarılan Mesaj")
        st.markdown(
            f"""
            <div style='
                background-color: #f0fdf4;
                border-left: 4px solid #10b981;
                padding: 20px;
                border-radius: 8px;
                margin: 10px 0;
                min-height: 150px;
                display: flex;
                align-items: center;
            '>
                <p style='
                    margin: 0; 
                    color: #1f2937; 
                    font-size: 1.05rem;
                    line-height: 1.6;
                    word-wrap: break-word;
                    white-space: pre-wrap;
                '>
                    {message}
                </p>
            </div>
            """, 
            unsafe_allow_html=True
        )

    with actions_col:
        st.markdown("#### İşlemler")
        
        # Kopyala butonu
        if st.button("📋 Panoya Kopyala", use_container_width=True, key="copy_extracted_message"):
            try:
                pyperclip.copy(message)
                st.success("Panoya kopyalandı!")
            except Exception as e:
                st.error("Kopyalama başarısız oldu")
        
        # Mesaj bilgileri
        st.markdown("#### Mesaj Bilgileri")
        
        message_bytes = message.encode('utf-8')
        message_size = len(message_bytes)
        
        m1, m2 = st.columns(2)
        with m1:
            st.metric("Boyut (Byte)", f"{message_size} B")
            st.metric("Karakterler", len(message))
        with m2:
            st.metric("Satırlar", message.count('\n') + 1)
            st.metric("Kelimeler", len(message.split()))
        



# ============================================================================
# HEADER (logo, altındaki sekmelerle aynı yatay merkezde)
# ============================================================================
_logo_file = os.path.join(_APP_DIR, "steganix_logo.svg")
try:
    with open(_logo_file, "rb") as _lf:
        _logo_b64 = base64.b64encode(_lf.read()).decode("ascii")
    st.markdown(
        f'<div style="display:flex;justify-content:center;align-items:center;width:100%;'
        f'padding:0 0 6px 0;margin:0;box-sizing:border-box;">'
        f'<img src="data:image/svg+xml;base64,{_logo_b64}" alt="Steganix" '
        f'style="max-width:min(880px,100%);width:100%;height:auto;display:block;" /></div>',
        unsafe_allow_html=True,
    )
except OSError:
    _c1, _c2, _c3 = st.columns([1, 3, 1])
    with _c2:
        st.image("steganix_logo.svg", use_container_width=True)

# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("### Nasıl çalışır?")
    with st.expander("Mesaj gizleme", expanded=False):
        st.markdown("""
        1. Görüntü yükle
        2. Gizlenecek mesajı yaz
        3. Güçlü bir şifre belirle
        4. "Gizle" butonuna tıkla
        5. Steganografik görüntüyü indir
        """)
    
    with st.expander("Mesaj çıkarma", expanded=False):
        st.markdown("""
        1. Steganografik görüntüyü yükle
        2. Kullanılan şifreyi gir
        3. "Çıkar" butonuna tıkla
        4. Gizli mesaj görüntülenecek
        """)
    
    with st.expander("Kapasite kontrolü", expanded=False):
        st.markdown("""
        1. Görüntüyü yükle
        2. Maksimum gizlenebilir veri miktarını gör
        3. Mesaj boyutunu kontrol et
        """)

tab1, tab2, tab3, tab4 = st.tabs([
    "Mesaj gizle",
    "Mesaj çıkar",
    "Kapasite",
    "Steganaliz",
])

# ============================================================================
# TAB 1: MESAJ GIZLE
# ============================================================================
with tab1:
    st.markdown("### Gizli mesaj oluştur")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### Görüntü seç")
        st.info("PNG, JPG, BMP formatı destekleniyor")
        
        uploaded_file = st.file_uploader(
            "Görüntü yükle",
            type=["png", "jpg", "jpeg", "bmp"],
            label_visibility="collapsed"
        )
        
        if uploaded_file is not None:
            st.session_state.uploaded_image = uploaded_file
            image = Image.open(uploaded_file)
            st.image(image, caption="Seçilen Görüntü", use_container_width=True)
            
            # Kapasite göster
            capacity = LSBSteganography.calculate_capacity(uploaded_file)
            st.success(f"Kapasite: {capacity:,} bytes (~{capacity/1024:.1f} KB)")
    
    with col2:
        st.markdown("#### Mesaj ve şifre")
        
        message = st.text_area(
            "Gizlenecek mesaj",
            placeholder="Buraya gizli mesajınızı yazın...",
            height=120,
            label_visibility="collapsed"
        )
        
        if message:
            st.info(f"Mesaj boyutu: {len(message.encode('utf-8'))} bytes")
        
        password = st.text_input(
            "Şifre",
            type="password",
            placeholder="Güçlü bir şifre belirleyin...",
            label_visibility="collapsed"
        )
        
        # Şifre gücü göster
        if password:
            strength = len(password)
            if strength < 6:
                st.warning("Şifre çok zayıf")
            elif strength < 12:
                st.info("Şifre orta güçte")
            else:
                st.success("Şifre güçlü")
    
    # ========================================================================
    # GIZLE BUTONU
    # ========================================================================
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        hide_clicked = st.button("Gizle", use_container_width=True, key="hide_btn")

    if hide_clicked:
        if st.session_state.uploaded_image is None:
            st.error("Lütfen önce bir görüntü yükleyin!")
        elif not message:
            st.error("Lütfen bir mesaj girin!")
        elif not password:
            st.error("Lütfen bir şifre belirleyin!")
        else:
            with st.spinner("Mesaj gizleniyor..."):
                try:
                    with temp_png_path() as temp_input, temp_png_path() as temp_output:
                        img = Image.open(st.session_state.uploaded_image)
                        img.save(temp_input)

                        result = SteganographyPipeline.hide_message_pipeline(
                            image_path=temp_input,
                            message=message,
                            password=password,
                            output_path=temp_output,
                        )

                        if result["success"]:
                            st.session_state.stego_image = Image.open(temp_output)
                            st.session_state.hide_result = result
                        else:
                            st.session_state.hide_result = None
                            st.error(f"Hata: {result['error']}")

                except Exception as e:
                    st.session_state.hide_result = None
                    st.error(f"Beklenmedik hata: {str(e)}")

    if st.session_state.stego_image is not None and st.session_state.hide_result:
        render_stego_result(st.session_state.stego_image, st.session_state.hide_result)

# ============================================================================
# TAB 2: MESAJ ÇIKAR
# ============================================================================
with tab2:
    st.markdown("### Gizli mesajı çıkar")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### Steganografik görüntü")
        st.info("Gizli mesaj içeren görüntüyü yükleyin")
        
        stego_file = st.file_uploader(
            "Görüntü yükle",
            type=["png", "jpg", "jpeg", "bmp"],
            label_visibility="collapsed",
            key="extract_image"
        )
        
        if stego_file is not None:
            image = Image.open(stego_file)
            st.image(image, caption="Yüklenen Steganografik Görüntü", use_container_width=True)
    
    with col2:
        st.markdown("#### Şifre")
        
        extract_password = st.text_input(
            "Şifre",
            type="password",
            placeholder="Mesajı gizlemek için kullanılan şifreyi girin...",
            label_visibility="collapsed",
            key="extract_password"
        )
    
    # ========================================================================
    # ÇIKAR BUTONU
    # ========================================================================
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Çıkar", use_container_width=True, key="extract_btn"):
            if stego_file is None:
                st.error("Lütfen bir görüntü yükleyin!")
            elif not extract_password:
                st.error("Lütfen şifreyi girin!")
            else:
                with st.spinner("Mesaj çıkarılıyor..."):
                    try:
                        with temp_png_path() as temp_file:
                            img = Image.open(stego_file)
                            img.save(temp_file)

                            result = SteganographyPipeline.extract_message_pipeline(
                                image_path=temp_file,
                                password=extract_password,
                            )

                            if result['success']:
                                st.session_state.extracted_message = result['message']
                            else:
                                st.error(f"Hata: {result['error']}\n\nŞifreyi yeniden kontrol edin.")

                    except Exception as e:
                        st.error(f"Beklenmedik hata: {str(e)}")
    
    if st.session_state.extracted_message is not None:
        render_extract_result(st.session_state.extracted_message)

# ============================================================================
# TAB 3: KAPASITE KONTROL
# ============================================================================
with tab3:
    st.markdown("### Görüntü kapasitesi")
    
    capacity_file = st.file_uploader(
        "Görüntü yükleyin",
        type=["png", "jpg", "jpeg", "bmp"],
        label_visibility="collapsed",
        key="capacity_image"
    )
    
    if capacity_file is not None:
        try:
            img = Image.open(capacity_file)
            
            # Görüntü bilgileri
            width, height = img.size
            capacity = LSBSteganography.calculate_capacity(capacity_file)
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.image(img, caption="Seçilen Görüntü", use_container_width=True)
            
            with col2:
                st.markdown("#### Görüntü özellikleri")
                
                # Bilgiler
                metric_col1, metric_col2 = st.columns(2)
                
                with metric_col1:
                    st.metric("Genişlik", f"{width} px")
                    st.metric("Toplam Piksel", f"{width*height:,}")
                
                with metric_col2:
                    st.metric("Yükseklik", f"{height} px")
                    st.metric("Renk Modu", img.mode)
                
                st.markdown("---")
                
                st.markdown("#### Gizlenebilir veri")
                
                # Kapasite bar
                st.metric("Maksimum Kapasite", f"{capacity:,} bytes")
                st.progress(1.0)
                
                # Dönüşümler
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "KB",
                        f"{capacity/1024:.2f}",
                        delta="1024 byte"
                    )
                
                with col2:
                    st.metric(
                        "MB",
                        f"{capacity/1024/1024:.3f}",
                        delta="1024 KB"
                    )
                
                with col3:
                    st.metric(
                        "Sayfa (A4)*",
                        f"{capacity/2048:.0f}",
                        delta="~2048 byte"
                    )
                
                with col4:
                    st.metric(
                        "Resim*",
                        f"{capacity/102400:.1f}",
                        delta="~100 KB"
                    )
                
                st.caption("* Yaklaşık değerler")
            
            # Kapasite açıklaması
            st.markdown("---")
            st.markdown("#### Kapasite Analizi ve Açıklama")
            
            st.markdown(f"""
            Bu görüntüyü kullanarak **maksimum {capacity:,} byte** veri gizleyebilirsiniz. 
            Bunu daha iyi anlamak için aşağıdaki metin kapasitesi örneklerini inceleyiniz:
            """)
            
            # Metin kapasitesi örnekleri
            st.markdown("**📝 Metin Kapasitesi:**")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                - **A4 Sayfası:** ~{capacity/2048:.0f} sayfa
                - **Sayfa (Kitap):** ~{capacity/512:.0f} sayfa
                - **Paragraf:** ~{capacity/256:.0f} paragraf
                """)
            
            with col2:
                st.markdown(f"""
                - **Cümle:** ~{capacity/100:.0f} cümle
                - **Kelime:** ~{capacity/5:.0f} kelime
                - **Karakter:** ~{capacity:.0f} karakter
                """)
            
            st.markdown("""
            ---
            
            **💡 İpucu:**
            - LSB steganografisinde her piksel 3 bit (RGB) tutabilir
            - Daha büyük görüntü = daha fazla metin gizleyebilirsiniz
            - Şifreleme ve tuz eklendiğinde kapasiteden biraz azalır
            """)
        
        except Exception as e:
            st.error(f"Hata: {str(e)}")

# ============================================================================
# TAB 4: STEGANALIZ
# ============================================================================
with tab4:
    st.markdown("### Steganaliz")
    
    st.info("""
    Steganografik görüntülerin istatistiksel olarak tespit edilebilirliğini analiz edin.
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### Orijinal görüntü")
        original_file = st.file_uploader(
            "Orijinal görüntüyü yükleyin",
            type=["png", "jpg", "jpeg", "bmp"],
            label_visibility="collapsed",
            key="steg_original"
        )
        
        if original_file:
            img = Image.open(original_file)
            st.image(img, caption="Orijinal Görüntü", use_container_width=True)
    
    with col2:
        st.markdown("#### Steganografik görüntü")
        stego_file = st.file_uploader(
            "Steganografik görüntüyü yükleyin",
            type=["png", "jpg", "jpeg", "bmp"],
            label_visibility="collapsed",
            key="steg_stego"
        )
        
        if stego_file:
            img = Image.open(stego_file)
            st.image(img, caption="Steganografik Görüntü", use_container_width=True)
    
    st.markdown("---")
    
    # Analiz butonu
    if st.button("Steganaliz yap", use_container_width=True):
        if original_file is None or stego_file is None:
            st.error("Lütfen her iki görüntüyü de yükleyin!")
        else:
            with st.spinner("Steganaliz yapılıyor… (biraz sürebilir)"):
                try:
                    with temp_png_path() as temp_original, temp_png_path() as temp_stego:
                        img1 = Image.open(original_file)
                        img2 = Image.open(stego_file)
                        img1.save(temp_original)
                        img2.save(temp_stego)

                        results = Steganalysis.generate_report(temp_original, temp_stego)

                        fig_hist = Steganalysis.visualize_histogram_comparison(
                            temp_original, temp_stego
                        )

                        fig_lsb = Steganalysis.visualize_lsb_analysis(
                            temp_original, temp_stego
                        )
                    
                    # Sonuçları göster
                    st.success("Steganaliz tamamlandı.")
                    
                    st.markdown("---")
                    
                    # 1. CHI-KARE TESTİ
                    st.markdown("### 1️⃣ Chi-Kare (İstatistiksel Tespit) Testi")
                    st.markdown(_bullet_list([
                        "İstatistiksel tespit: Orijinal ve steganografik görüntüdeki piksel dağılımı karşılaştırılır.",
                        "Tespit yöntemi: LSB steganografisi, piksel dağılımında istatistiksel sapmalar oluşturabilir.",
                        "Güvenlik ölçütü: p-değeri < 0,05 ise dağılımlar arasında anlamlı fark vardır ve steganografi tespit edilebilir; p ≥ 0,05 ise dağılımlar uyumludur.",
                    ]))
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric(
                            "Chi-kare Değeri",
                            f"{results['chi_square']:.4f}",
                        )
                    with col2:
                        st.metric(
                            "P-değeri",
                            f"{results['p_value']:.6f}",
                        )
                    
                    if results['detected']:
                        st.error(f"""
                        **⚠️ STEGANOGRAFİ TESPİT EDİLMİŞTİR**
                        
                        İstatistiksel analiz sonucunda bu görüntüde gizli veri olduğundan şüphelenilmektedir.
                        """)
                    else:
                        st.success(f"""
                        **✅ STEGANOGRAFİ GİZLİ KALMIŞTIR**
                        
                        İstatistiksel analiz sonucunda bu görüntü normal bir görüntü gibi görünmektedir.
                        """)
                    
                    st.markdown("---")
                    
                    # 2. GÖRÜNTÜ KALİTESİ ANALİZİ
                    st.markdown("### 2️⃣ Görüntü Kalitesi Analizi")
                    st.markdown(_bullet_list([
                        "Fark ölçümü: Orijinal ve steganografik görüntü piksel piksel karşılaştırılır.",
                        "Kalite metriği: MSE (hata) ve PSNR (kalite) değerleri hesaplanır.",
                        "Hassasiyet: LSB yalnızca en düşük bitleri değiştirir; görüntü çoğu zaman gözle ayırt edilemez kalır.",
                    ]))
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric(
                            "MSE (Hata)",
                            f"{results['mse']:.6f}",
                        )
                    with col2:
                        st.metric(
                            "PSNR (Kalite)",
                            f"{results['psnr']:.2f} dB",
                        )
                    
                    if results['psnr'] > 50:
                        st.success(f"""
                        **✅ GÖRÜNTÜ KALİTESİ MÜKEMMEL**
                        
                        Orijinal ve steganografik görüntü arasında hiçbir görsel fark yoktur.
                        """)
                    elif results['psnr'] > 40:
                        st.success(f"""
                        **✅ GÖRÜNTÜ KALİTESİ ÇOK İYİ**
                        
                        İki görüntü arasında gözle görülmeyecek kadar küçük farklar vardır.
                        """)
                    else:
                        st.warning(f"""
                        **⚠️ GÖRÜNTÜ KALİTESİ ETKİLENMİŞ**
                        
                        Gizlenen veri miktarı çok fazla olabilir veya görüntü kalitesi belirgin şekilde azalmıştır.
                        """)
                    
                    st.markdown("---")
                    
                    st.markdown("### 3️⃣ Histogram Analizi")
                    st.markdown(_bullet_list([
                        "Analiz: Her piksel değerinin görüntüde kaç kez geçtiğini gösteren frekans grafiğidir.",
                        "Karşılaştırma: Sol tarafta üstte orijinal, altta steganografik histogram ayrı ayrı gösterilir.",
                        "Anomali tespiti: Sağ paneldeki kırmızı çubuklar iki histogram arasındaki frekans farkını verir.",
                    ]))
                    
                    st.pyplot(fig_hist, use_container_width=True)
                    
                    st.markdown("**Teknik bilgiler**")
                    st.markdown(_bullet_list(results['histogram_findings']))
                    
                    st.markdown("---")
                    
                    st.markdown("### 4️⃣ LSB (En Düşük Bit) Analizi")
                    st.markdown(_bullet_list([
                        "Analiz: Steganografide veri, piksellerin en düşük bitine (LSB) gömülür.",
                        "Değişim haritası: Sol panelde kırmızı = LSB değişmiş, yeşil = LSB aynı kalan pikseller.",
                        "Dağılım deseni: Sağ paneldeki oran; ~%50 rastgele gizleme, çok düşük veya çok yüksek oran farklı desenlere işaret eder.",
                    ]))
                    
                    st.pyplot(fig_lsb, use_container_width=True)
                    
                    st.markdown("**Teknik bilgiler**")
                    st.markdown(_bullet_list(results['lsb_findings']))
                    
                    st.markdown("---")
                    
                    st.markdown("### 📋 Özet Rapor")
                    
                    if results['detected']:
                        st.error(f"""
                        **⚠️ STEGANOGRAFİ TESPİT EDİLMİŞTİR**
                        
                        Yapılan analizler sonucunda bu görüntüde gizli veri olduğundan 
                        şüphelenilmektedir. Başka birisi tarafından da tespit edilebilir.
                        """)
                    else:
                        st.success(f"""
                        **✅ STEGANOGRAFİ GİZLİ KALMIŞTIR**
                        
                        Yapılan bütün analizler sonucunda bu görüntü normal bir görüntü 
                        gibi görünmektedir. Steganografi başarılıdır.
                        """)
                    
                except Exception as e:
                    st.error(f"Hata: {str(e)}")
    
    # Bilgi kutusu
    st.markdown("---")
    
    st.markdown("#### Steganaliz nedir?")
    with st.expander("Açıkla", expanded=False):
        st.markdown("""
        **Steganaliz**, steganografi kullanılan görüntüleri tespit etme bilimidir.
        
        **Ana Yöntemler:**
        1. **Histogram Analizi** - Piksel dağılımını inceler
        2. **Chi-kare Testi** - İstatistiksel uyum testini yapar
        3. **LSB Analizi** - En düşük bit değişimlerini inceler
        4. **MSE/PSNR** - Görüntü kalitesini ölçer
        """)
