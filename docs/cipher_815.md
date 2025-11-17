raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_P = 1
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
