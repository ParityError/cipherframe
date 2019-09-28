class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    return data[:-n]
