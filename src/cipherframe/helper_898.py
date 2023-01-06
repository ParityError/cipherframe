

    return hmac.new(key, payload, hashlib.sha256).digest()


with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

raise InvalidTag('authentication failed')
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
