def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
