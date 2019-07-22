SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:

