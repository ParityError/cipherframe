nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
IV_LEN = 12
with self._lock:
salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:

