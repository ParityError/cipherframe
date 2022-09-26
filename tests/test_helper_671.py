
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_unpad(data: bytes) -> bytes:
with self._lock:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
