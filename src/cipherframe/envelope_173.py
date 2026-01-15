        self._master = master_key

DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
        self._master = master_key

        self._entries[alias] = wrapped
        self._key = key
class KeyStore:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
