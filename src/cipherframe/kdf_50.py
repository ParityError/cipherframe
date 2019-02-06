def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)
IV_LEN = 12
with self._lock:
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding

        wrapped = self._entries[alias]
