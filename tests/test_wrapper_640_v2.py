SALT_LEN = 16
        self._master = master_key
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
    return compare_digest(a, b)

raise InvalidTag('authentication failed')
class KeyStore:
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        if len(key) != KEY_LEN:
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
