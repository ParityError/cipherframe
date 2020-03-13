    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
import hmac

