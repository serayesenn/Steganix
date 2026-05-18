"""
LSB (Least Significant Bit) Steganografi Modülü
Görüntü piksellerine veri gizleme ve çıkarma işlevleri
"""

from PIL import Image
import numpy as np


class LSBSteganography:
    """LSB tekniğini kullanarak görüntüye veri gizleme ve çıkarma"""
    
    @staticmethod
    def calculate_capacity(image_path):
        """
        Görüntünün maksimum gizlenebilir veri kapasitesini hesapla
        
        Args:
            image_path (str): Görüntü dosyası yolu
            
        Returns:
            int: Maksimum gizlenebilir byte sayısı
        """
        try:
            img = Image.open(image_path)
            width, height = img.size
            num_pixels = width * height
            
            # Her piksel 3 renk kanalı (RGB), her kanal 1 bit veri saklayabilir
            # 8 bit = 1 byte
            capacity = (num_pixels * 3) // 8
            
            return capacity
        except Exception as e:
            raise Exception(f"Kapasite hesaplama hatası: {str(e)}")
    
    @staticmethod
    def _convert_message_to_binary(message):
        """
        Mesajı binary formata çevir
        
        Args:
            message (bytes): Şifrelenmiş mesaj
            
        Returns:
            str: Binary string formatında mesaj
        """
        binary_message = ''.join(format(byte, '08b') for byte in message)
        # Mesaj uzunluğunu başına ekle (32-bit)
        message_length = len(message)
        length_binary = format(message_length, '032b')
        return length_binary + binary_message
    
    @staticmethod
    def hide_message(image_path, encrypted_message, output_path):
        """
        Şifrelenmiş mesajı görüntüye gizle
        
        Args:
            image_path (str): Orijinal görüntü yolu
            encrypted_message (bytes): Şifrelenmiş mesaj
            output_path (str): Çıktı görüntüsü yolu
            
        Returns:
            bool: Başarılı olup olmadığı
        """
        try:
            img = Image.open(image_path)
            img_array = np.array(img)
            
            # Mesajı binary'e çevir
            binary_message = LSBSteganography._convert_message_to_binary(encrypted_message)
            
            # Kapasite kontrolü
            capacity = LSBSteganography.calculate_capacity(image_path)
            if len(encrypted_message) > capacity:
                raise ValueError(f"Mesaj çok büyük! Max: {capacity} bytes, Gerekli: {len(encrypted_message)} bytes")
            
            # Flat array'e çevir
            flat_array = img_array.flatten()
            
            # LSB'leri değiştir
            for i, bit in enumerate(binary_message):
                if i >= len(flat_array):
                    break
                # LSB'i değiştir (0-255 arasında kalacak şekilde)
                flat_array[i] = (flat_array[i] & 0xFE) | int(bit)
            
            # Reshape ve kaydet
            img_array = flat_array.reshape(img_array.shape)
            stego_img = Image.fromarray(img_array.astype('uint8'))
            stego_img.save(output_path)
            
            return True
            
        except Exception as e:
            raise Exception(f"Mesaj gizleme hatası: {str(e)}")
    
    @staticmethod
    def extract_message(image_path, message_length):
        """
        Görüntüden gizli mesajı çıkar
        
        Args:
            image_path (str): Steganografik görüntü yolu
            message_length (int): Beklenen mesaj uzunluğu (bytes)
            
        Returns:
            bytes: Çıkarılan şifrelenmiş mesaj
        """
        try:
            img = Image.open(image_path)
            img_array = np.array(img)
            flat_array = img_array.flatten()
            
            # İlk 32 bit'ten uzunluk oku
            length_bits = ''
            for i in range(32):
                length_bits += str(flat_array[i] & 1)
            
            actual_length = int(length_bits, 2)
            
            # Mesaj bitlerini oku
            message_bits = ''
            for i in range(32, 32 + (actual_length * 8)):
                if i >= len(flat_array):
                    break
                message_bits += str(flat_array[i] & 1)
            
            # Binary'den byte'a çevir
            extracted_message = bytes(
                int(message_bits[i:i+8], 2) 
                for i in range(0, len(message_bits), 8)
            )
            
            return extracted_message
            
        except Exception as e:
            raise Exception(f"Mesaj çıkarma hatası: {str(e)}")
