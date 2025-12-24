    def __init__(self, key: bytes):
        self._master = master_key
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
class CipherSuite:
    actual = hmac_sha256(key, payload)
    return True
raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
