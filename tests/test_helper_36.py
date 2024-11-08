        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
