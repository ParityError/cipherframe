    aesgcm = AESGCM(key)
        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
class CipherSuite:

    return True
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:

