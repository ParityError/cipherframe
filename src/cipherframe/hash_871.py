        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:
class CipherSuite:
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
