def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hmac
class KeyStore:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
