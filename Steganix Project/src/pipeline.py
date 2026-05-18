"""
Ana Pipeline Modülü
Steganografi ve Kriptografi işlemlerini birleştiren ana akış
"""

from src.lsb_module import LSBSteganography
from src.aes_module import AESEncryption
import base64


class SteganographyPipeline:
    """Mesaj gizleme ve çıkarma ana pipeline'ı"""
    
    @staticmethod
    def hide_message_pipeline(image_path, message, password, output_path):
        """
        Mesajı görüntüye gizle: Şifrele (AES) → Gizle (LSB)
        
        Args:
            image_path (str): Orijinal görüntü yolu
            message (str): Gizlenecek metin
            password (str): Şifre
            output_path (str): Çıktı görüntüsü yolu
            
        Returns:
            dict: İşlem sonucu
        """
        try:
            # 1. Kapasiteyi kontrol et
            capacity = LSBSteganography.calculate_capacity(image_path)
            
            # 2. Mesajı AES-256 ile şifrele
            encrypted_message, salt = AESEncryption.encrypt_message(message, password)
            
            # 3. Tuzu şifrelenmiş mesajın başına ekle
            salt_and_encrypted = salt + encrypted_message
            
            # 4. Kontrol: Kapasite yeterli mi?
            if len(salt_and_encrypted) > capacity:
                return {
                    'success': False,
                    'error': f'Mesaj çok büyük! Max: {capacity} bytes, Gerekli: {len(salt_and_encrypted)} bytes'
                }
            
            # 5. Mesajı LSB'ye gizle
            LSBSteganography.hide_message(image_path, salt_and_encrypted, output_path)
            
            return {
                'success': True,
                'output_path': output_path,
                'message_size': len(message),
                'encrypted_size': len(salt_and_encrypted),
                'capacity': capacity,
                'remaining_capacity': capacity - len(salt_and_encrypted)
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def extract_message_pipeline(image_path, password):
        """
        Mesajı görüntüden çıkar: Çıkar (LSB) → Şifre çöz (AES)
        
        Args:
            image_path (str): Steganografik görüntü yolu
            password (str): Şifre
            
        Returns:
            dict: Çıkarılan mesaj ve sonuç
        """
        try:
            # 1. Görüntüden veri çıkar (salt + encrypted message)
            extracted_data = LSBSteganography.extract_message(image_path, None)
            
            # 2. Salt ve mesajı ayır (salt = ilk 16 byte)
            salt = extracted_data[:16]
            encrypted_message = extracted_data[16:]
            
            # 3. AES ile şifre çöz
            decrypted_message = AESEncryption.decrypt_message(
                encrypted_message, password, salt
            )
            
            return {
                'success': True,
                'message': decrypted_message,
                'encrypted_size': len(encrypted_message)
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
