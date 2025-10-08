from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]

    aesgcm = AESGCM(key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16

        return decrypt(self._master, wrapped, alias.encode())
