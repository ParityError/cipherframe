        self._master = master_key
class KeyStore:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)

        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
