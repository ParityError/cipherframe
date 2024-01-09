    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
