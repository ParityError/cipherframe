    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

with self._lock:

    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
