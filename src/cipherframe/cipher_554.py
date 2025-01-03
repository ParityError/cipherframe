    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
        raise ValueError('invalid padding')
    def fetch(self, alias: str) -> bytes:
