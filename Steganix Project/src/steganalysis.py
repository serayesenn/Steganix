"""
Steganaliz Modülü
Steganografik Görüntülerin Güvenliğini Test Etme
"""

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from scipy.stats import chisquare
import warnings

warnings.filterwarnings('ignore')


class Steganalysis:
    """Steganografik görüntülerin güvenliğini analiz etme"""
    
    @staticmethod
    def calculate_histogram(image_path, channel='all'):
        """
        Görüntünün histogram'ını hesapla
        
        Args:
            image_path (str): Görüntü yolu
            channel (str): 'all', 'red', 'green', 'blue'
            
        Returns:
            dict: Histogram verileri
        """
        img = Image.open(image_path)
        img_array = np.array(img)
        
        histograms = {}
        
        if len(img_array.shape) == 3 and img_array.shape[2] == 3:
            # RGB Görüntü
            colors = ['red', 'green', 'blue']
            for i, color in enumerate(colors):
                histograms[color] = np.histogram(img_array[:, :, i], bins=256, range=(0, 256))[0]
            
            # Tüm kanalların ortalaması
            histograms['all'] = (histograms['red'] + histograms['green'] + histograms['blue']) / 3
        else:
            # Gri görüntü
            histograms['gray'] = np.histogram(img_array, bins=256, range=(0, 256))[0]
        
        return histograms
    
    @staticmethod
    def chi_square_test(original_hist, stego_hist):
        """
        Chi-kare testi yap (LSB gizleme tespiti)
        
        Args:
            original_hist (np.array): Orijinal görüntü histogramı
            stego_hist (np.array): Steganografik görüntü histogramı
            
        Returns:
            dict: Chi-kare test sonuçları
        """
        # Histogram'ları normalize et
        original_hist = original_hist.astype(float)
        stego_hist = stego_hist.astype(float)
        
        # 0 değerleri 1 ile değiştir (bölüm işleminde hata vermemek için)
        original_hist = np.where(original_hist == 0, 1, original_hist)
        
        # Chi-kare istatistiği hesapla
        chi_square_stat = np.sum(((stego_hist - original_hist) ** 2) / original_hist)
        
        # P-value hesapla
        chi_square_obj = chisquare(stego_hist, original_hist)
        chi_stat = chi_square_obj.statistic
        p_value = chi_square_obj.pvalue
        
        return {
            'chi_square': chi_stat,
            'p_value': p_value,
            'detected': p_value < 0.05  # 95% güven seviyesi
        }
    
    @staticmethod
    def calculate_mse(original_path, stego_path):
        """
        Ortalama Karesel Hata (MSE) hesapla
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            
        Returns:
            float: MSE değeri
        """
        img1 = np.array(Image.open(original_path), dtype=float)
        img2 = np.array(Image.open(stego_path), dtype=float)
        
        # Aynı boyuta getir
        if img1.shape != img2.shape:
            img2 = np.resize(img2, img1.shape)
        
        mse = np.mean((img1 - img2) ** 2)
        return mse
    
    @staticmethod
    def calculate_psnr(original_path, stego_path):
        """
        Pik Sinyal-Gürültü Oranı (PSNR) hesapla
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            
        Returns:
            float: PSNR değeri (dB cinsinden)
        """
        mse = Steganalysis.calculate_mse(original_path, stego_path)
        
        if mse == 0:
            return float('inf')
        
        # Max pixel value = 255
        psnr = 20 * np.log10(255 / np.sqrt(mse))
        return psnr
    
    @staticmethod
    def calculate_ssim(original_path, stego_path):
        """
        Yapısal Benzerlik İndeksi (SSIM) hesapla
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            
        Returns:
            float: SSIM değeri (0 ile 1 arasında)
        """
        from skimage.metrics import structural_similarity as ssim
        
        img1 = np.array(Image.open(original_path), dtype=float)
        img2 = np.array(Image.open(stego_path), dtype=float)
        
        # Gri görüntüye dönüştür
        if len(img1.shape) == 3:
            img1 = np.mean(img1, axis=2)
        if len(img2.shape) == 3:
            img2 = np.mean(img2, axis=2)
        
        # Aynı boyuta getir
        if img1.shape != img2.shape:
            img2 = np.resize(img2, img1.shape)
        
        ssim_value = ssim(img1, img2, data_range=255)
        return ssim_value
    
    @staticmethod
    def generate_report(original_path, stego_path, output_dir='reports'):
        """
        Kapsamlı steganaliz raporu oluştur
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            output_dir (str): Rapor çıkış dizini
            
        Returns:
            dict: Tüm analiz sonuçları
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Histogramları hesapla
        orig_hist = Steganalysis.calculate_histogram(original_path, 'all')
        stego_hist = Steganalysis.calculate_histogram(stego_path, 'all')
        
        # Testler
        chi_square = Steganalysis.chi_square_test(orig_hist['all'], stego_hist['all'])
        mse = Steganalysis.calculate_mse(original_path, stego_path)
        psnr = Steganalysis.calculate_psnr(original_path, stego_path)
        
        try:
            ssim = Steganalysis.calculate_ssim(original_path, stego_path)
        except:
            ssim = None
        
        hist_metrics = Steganalysis._histogram_metrics(orig_hist['all'], stego_hist['all'])
        lsb_metrics = Steganalysis._lsb_metrics(original_path, stego_path)

        results = {
            'chi_square': chi_square['chi_square'],
            'p_value': chi_square['p_value'],
            'detected': chi_square['detected'],
            'mse': mse,
            'psnr': psnr,
            'ssim': ssim,
            'histograms': {
                'original': orig_hist['all'],
                'stego': stego_hist['all']
            },
            'histogram_metrics': hist_metrics,
            'histogram_findings': Steganalysis.build_histogram_findings(hist_metrics),
            'lsb_metrics': lsb_metrics,
            'lsb_findings': Steganalysis.build_lsb_findings(lsb_metrics),
        }
        
        return results

    @staticmethod
    def _histogram_metrics(orig_hist, stego_hist):
        """Histogram karşılaştırması için sayısal ölçümler."""
        difference = np.abs(orig_hist - stego_hist)
        orig_sum = float(np.sum(orig_hist)) or 1.0
        total_diff = float(np.sum(difference))
        max_diff = float(np.max(difference))
        mean_diff = float(np.mean(difference))
        changed_bins = int(np.sum(difference > 0))
        correlation = float(np.corrcoef(orig_hist, stego_hist)[0, 1])
        diff_percent = (total_diff / orig_sum) * 100.0
        peak_shift = int(np.argmax(np.abs(orig_hist - stego_hist)))

        if correlation >= 0.999 and diff_percent < 0.5:
            overlap_level = 'çok yüksek'
        elif correlation >= 0.99:
            overlap_level = 'yüksek'
        elif correlation >= 0.95:
            overlap_level = 'orta'
        else:
            overlap_level = 'düşük'

        if diff_percent < 0.5:
            diff_level = 'çok düşük'
        elif diff_percent < 2.0:
            diff_level = 'düşük'
        elif diff_percent < 5.0:
            diff_level = 'orta'
        else:
            diff_level = 'yüksek'

        return {
            'correlation': correlation,
            'total_diff': total_diff,
            'max_diff': max_diff,
            'mean_diff': mean_diff,
            'changed_bins': changed_bins,
            'diff_percent': diff_percent,
            'peak_shift': peak_shift,
            'overlap_level': overlap_level,
            'diff_level': diff_level,
        }

    @staticmethod
    def _lsb_change_map(img1, img2):
        """Piksel başına LSB değişim haritası (RGB'de herhangi bir kanal değiştiyse 1)."""
        if len(img1.shape) == 3:
            changed = np.zeros(img1.shape[:2], dtype=np.uint8)
            for c in range(min(3, img1.shape[2])):
                changed |= ((img1[:, :, c] & 1) ^ (img2[:, :, c] & 1)).astype(np.uint8)
            return changed
        return ((img1 & 1) ^ (img2 & 1)).astype(np.uint8)

    @staticmethod
    def _lsb_metrics(original_path, stego_path):
        """LSB değişim haritası için sayısal ölçümler."""
        img1 = np.array(Image.open(original_path))
        img2 = np.array(Image.open(stego_path))

        if img1.shape != img2.shape:
            img2 = np.array(
                Image.fromarray(img2).resize((img1.shape[1], img1.shape[0]))
            )

        lsb_map = Steganalysis._lsb_change_map(img1, img2)
        lsb_changed = int(np.sum(lsb_map))
        total_pixels = lsb_map.size
        change_ratio = (lsb_changed / total_pixels) * 100.0 if total_pixels else 0.0

        if change_ratio < 5:
            pattern = 'minimal'
        elif 40 <= change_ratio <= 60:
            pattern = 'random'
        elif change_ratio > 60:
            pattern = 'dense'
        else:
            pattern = 'partial'

        return {
            'lsb_changed': lsb_changed,
            'lsb_unchanged': total_pixels - lsb_changed,
            'total_pixels': total_pixels,
            'change_ratio': change_ratio,
            'pattern': pattern,
        }

    @staticmethod
    def build_histogram_findings(metrics):
        """Histogram grafiklerine dayalı sade teknik özet."""
        overlap = metrics['overlap_level']
        diff = metrics['diff_level']

        if overlap in ('çok yüksek', 'yüksek'):
            curve_text = (
                "Üst (orijinal) ve alt (steganografik) histogramlar "
                "neredeyse aynı görünüyor."
            )
        else:
            curve_text = (
                "Üst ve alt histogramlar birbirinden "
                "belirgin şekilde farklı."
            )

        diff_text = f"Sağ grafikte histogram farkı {diff} düzeyde."

        if diff in ('çok düşük', 'düşük') and overlap in ('çok yüksek', 'yüksek'):
            summary = (
                "İki görüntünün piksel dağılımları histogram üzerinden "
                "neredeyse aynı görünüyor."
            )
        elif diff == 'yüksek' or overlap == 'düşük':
            summary = (
                "Histogramlarda belirgin fark var; piksel dağılımı "
                "değişmiş olabilir."
            )
        else:
            summary = (
                "Histogramlarda hafif fark var; dağılımlar büyük ölçüde "
                "benzer kalmış."
            )

        return [curve_text, diff_text, summary]

    @staticmethod
    def build_lsb_findings(metrics):
        """LSB grafiklerine dayalı sade teknik özet."""
        ratio = metrics['change_ratio']
        pattern = metrics['pattern']

        findings = [
            f"LSB değişim oranı: %{ratio:.1f}.",
        ]

        if pattern == 'random':
            findings.append(
                "Haritada kırmızı ve yeşil alanlar karışık; değişim görüntü "
                "geneline yayılmış."
            )
            findings.append(
                "Bu görünüm, yaygın LSB gizleme yöntemine uygun."
            )
        elif pattern == 'minimal':
            findings.append(
                "Haritada çoğunlukla yeşil alanlar var; LSB değişimi az."
            )
            findings.append(
                "İki görüntü LSB açısından birbirine çok yakın."
            )
        elif pattern == 'dense':
            findings.append(
                "Haritada geniş kırmızı bölgeler var; LSB değişimi yoğun."
            )
            findings.append(
                "Görüntünün büyük bölümünde veri gizlenmiş olabilir."
            )
        else:
            findings.append(
                "Haritada kırmızı alanlar düzensiz dağılmış; değişim "
                "tüm görüntüye eşit yayılmamış."
            )
            findings.append(
                "Gizleme kısmen veya bölgesel uygulanmış olabilir."
            )

        return findings
    
    @staticmethod
    def visualize_histogram_comparison(original_path, stego_path, output_path=None):
        """
        Histogram karşılaştırması görselleştir
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            output_path (str): Çıkış dosyası yolu (opsiyonel)
            
        Returns:
            plt.Figure: Matplotlib figure nesnesi
        """
        # Histogramları hesapla
        orig_hist = Steganalysis.calculate_histogram(original_path, 'all')
        stego_hist = Steganalysis.calculate_histogram(stego_path, 'all')
        
        x_vals = np.arange(256)
        orig_y = orig_hist['all']
        stego_y = stego_hist['all']
        y_max = max(float(np.max(orig_y)), float(np.max(stego_y))) * 1.05

        fig = plt.figure(figsize=(14, 6))
        fig.patch.set_facecolor('#0e1117')
        gs = fig.add_gridspec(2, 2, width_ratios=[1, 1], hspace=0.38, wspace=0.3)
        ax_orig = fig.add_subplot(gs[0, 0])
        ax_stego = fig.add_subplot(gs[1, 0])
        ax_diff = fig.add_subplot(gs[:, 1])

        def _style_axis(ax):
            ax.set_facecolor('#1c2128')
            for spine in ('bottom', 'left'):
                ax.spines[spine].set_color('#30363d')
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.tick_params(colors='#c9d1d9')
            ax.xaxis.label.set_color('#c9d1d9')
            ax.yaxis.label.set_color('#c9d1d9')
            ax.title.set_color('#c9d1d9')
            ax.set_xlim(-2, 257)
            ax.set_ylim(0, y_max)
            ax.grid(True, alpha=0.2, color='#30363d')

        color_orig = '#00E5A0'
        color_stego = '#FF4D6D'

        ax_orig.plot(
            x_vals, orig_y, color=color_orig, linewidth=2.5,
            marker='o', markevery=24, markersize=4,
            markerfacecolor=color_orig, markeredgecolor='#ffffff',
            markeredgewidth=0.6,
        )
        _style_axis(ax_orig)
        ax_orig.set_ylabel('Frekans', fontsize=11)
        ax_orig.set_title('Orijinal', fontsize=13, fontweight='bold')
        ax_orig.tick_params(labelbottom=False)

        ax_stego.plot(
            x_vals, stego_y, color=color_stego, linewidth=2.5,
            marker='s', markevery=24, markersize=4,
            markerfacecolor=color_stego, markeredgecolor='#ffffff',
            markeredgewidth=0.6,
        )
        _style_axis(ax_stego)
        ax_stego.set_xlabel('Piksel Değeri', fontsize=12)
        ax_stego.set_ylabel('Frekans', fontsize=11)
        ax_stego.set_title('Steganografik', fontsize=13, fontweight='bold')

        fig.suptitle(
            'Histogram Karşılaştırması',
            fontsize=14, fontweight='bold', color='#c9d1d9', y=0.98,
        )

        difference = np.abs(orig_y - stego_y)
        ax_diff.set_facecolor('#1c2128')
        for spine in ('bottom', 'left'):
            ax_diff.spines[spine].set_color('#30363d')
        ax_diff.spines['top'].set_visible(False)
        ax_diff.spines['right'].set_visible(False)
        ax_diff.tick_params(colors='#c9d1d9')
        ax_diff.xaxis.label.set_color('#c9d1d9')
        ax_diff.yaxis.label.set_color('#c9d1d9')
        ax_diff.title.set_color('#c9d1d9')
        ax_diff.bar(x_vals, difference, color='#f85149', alpha=0.7, width=1)
        ax_diff.set_xlabel('Piksel Değeri', fontsize=12)
        ax_diff.set_ylabel('Frekans Farkı', fontsize=12)
        ax_diff.set_title('Histogram Fark (LSB Etkileri)', fontsize=14, fontweight='bold')
        ax_diff.grid(True, alpha=0.2, axis='y', color='#30363d')

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='#0e1117')
        
        return fig
    
    @staticmethod
    def visualize_lsb_analysis(original_path, stego_path, output_path=None):
        """
        LSB değişimlerini görselleştir
        
        Args:
            original_path (str): Orijinal görüntü yolu
            stego_path (str): Steganografik görüntü yolu
            output_path (str): Çıkış dosyası yolu (opsiyonel)
            
        Returns:
            plt.Figure: Matplotlib figure nesnesi
        """
        img1 = np.array(Image.open(original_path))
        img2 = np.array(Image.open(stego_path))

        if img1.shape != img2.shape:
            img2 = np.array(
                Image.fromarray(img2).resize((img1.shape[1], img1.shape[0]))
            )

        lsb_metrics = Steganalysis._lsb_metrics(original_path, stego_path)
        lsb_changed = lsb_metrics['lsb_changed']
        total_pixels = lsb_metrics['total_pixels']
        change_ratio = lsb_metrics['change_ratio']

        lsb_map = Steganalysis._lsb_change_map(img1, img2)
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Dark tema ayarları
        fig.patch.set_facecolor('#0e1117')
        for ax in axes:
            ax.set_facecolor('#1c2128')
            ax.spines['bottom'].set_color('#30363d')
            ax.spines['left'].set_color('#30363d')
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.tick_params(colors='#c9d1d9')
            ax.xaxis.label.set_color('#c9d1d9')
            ax.yaxis.label.set_color('#c9d1d9')
            ax.title.set_color('#c9d1d9')
        
        # LSB Değişim Haritası
        im = axes[0].imshow(lsb_map, cmap='RdYlGn_r', interpolation='nearest')
        axes[0].set_title('LSB Değişim Haritası\n(Kırmızı = Değişen, Yeşil = Aynı)', 
                          fontsize=14, fontweight='bold')
        axes[0].set_xlabel('X Koordinatı')
        axes[0].set_ylabel('Y Koordinatı')
        cbar = plt.colorbar(im, ax=axes[0], label='1=Değişti, 0=Sabit')
        cbar.ax.tick_params(colors='#c9d1d9')
        cbar.ax.yaxis.label.set_color('#c9d1d9')
        
        # İstatistikler
        axes[1].text(0.5, 0.7, 'LSB Değişim İstatistikleri', 
                    ha='center', fontsize=16, fontweight='bold', transform=axes[1].transAxes,
                    color='#c9d1d9')
        
        stats_text = f"""
Toplam Piksel: {total_pixels:,}
LSB Değişen: {lsb_changed:,}
LSB Sabit: {total_pixels - lsb_changed:,}
Değişim Oranı: {change_ratio:.2f}%

Desen:
{'Rastgele (~%50)' if lsb_metrics['pattern'] == 'random' else 'Kısmi / düzensiz' if lsb_metrics['pattern'] == 'partial' else 'Minimal' if lsb_metrics['pattern'] == 'minimal' else 'Yoğun'}
        """
        
        axes[1].text(0.5, 0.3, stats_text, 
                    ha='center', va='center', fontsize=12, transform=axes[1].transAxes,
                    color='#c9d1d9',
                    bbox=dict(boxstyle='round', facecolor='#1c2128', alpha=0.8, edgecolor='#30363d'),
                    family='monospace')
        axes[1].axis('off')
        
        plt.tight_layout()
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='#0e1117')
        
        return fig
