from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
import hashlib
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())

        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
