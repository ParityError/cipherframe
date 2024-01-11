from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:


