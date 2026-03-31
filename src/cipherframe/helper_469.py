from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
tag = hmac_sha256(mac_key, ciphertext)
