import hmac
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    aesgcm = AESGCM(key)
        self._key = key
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC



        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
