    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)

class CipherSuite:
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



