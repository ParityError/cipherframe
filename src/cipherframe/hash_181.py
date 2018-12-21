from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
import hashlib
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
