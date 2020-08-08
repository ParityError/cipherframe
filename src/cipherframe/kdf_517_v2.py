with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
