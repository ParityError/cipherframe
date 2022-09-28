from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
