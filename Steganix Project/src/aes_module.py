"""
AES-256 Şifreleme Modülü
Mesajları AES-256 kullanarak şifrele ve şifre çöz
"""

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import os
import base64
import hashlib


class AESEncryption:
    """AES-256 şifreleme ve şifre çözme işlevleri"""
    
    @staticmethod
    def generate_key_from_password(password, salt=None):
        """
        Şifreden kriptografik anahtar üret (PBKDF2 benzeri)
        
        Args:
            password (str): Kullanıcı şifresi
            salt (bytes): Tuz (opsiyonel, yoksa oluştur)
            
        Returns:
            tuple: (anahtar, tuz)
        """
        if salt is None:
            salt = os.urandom(16)
        
        # PBKDF2 benzeri key derivation
        derived = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode(),
            salt,
            100000
        )
        
        key = base64.urlsafe_b64encode(derived)
        
        return key, salt
    
    @staticmethod
    def encrypt_message(message, password):
        """
        Mesajı AES-256 ile şifrele
        
        Args:
            message (str): Şifrelenecek metin
            password (str): Şifre
            
        Returns:
            tuple: (şifrelenmiş_veri, tuz)
        """
        try:
            # Anahtarı ve tuzu üret
            key, salt = AESEncryption.generate_key_from_password(password)
            
            # Fernet ile şifrele
            cipher = Fernet(key)
            encrypted_message = cipher.encrypt(message.encode())
            
            return encrypted_message, salt
            
        except Exception as e:
            raise Exception(f"Şifreleme hatası: {str(e)}")
    
    @staticmethod
    def decrypt_message(encrypted_message, password, salt):
        """
        Şifrelenmiş mesajı AES-256 ile çöz
        
        Args:
            encrypted_message (bytes): Şifrelenmiş veri
            password (str): Şifre
            salt (bytes): Şifreleme sırasında kullanılan tuz
            
        Returns:
            str: Şifresi çözülen metin
        """
        try:
            # Tuzu kullanarak anahtarı üret
            key, _ = AESEncryption.generate_key_from_password(password, salt)
            
            # Fernet ile şifre çöz
            cipher = Fernet(key)
            decrypted_message = cipher.decrypt(encrypted_message).decode()
            
            return decrypted_message
            
        except Exception as e:
            raise Exception(f"Şifre çözme hatası: {str(e)}")
