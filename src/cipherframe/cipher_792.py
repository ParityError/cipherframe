
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16

TAG_LEN = 16
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
class KeyStore:
with self._lock:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
