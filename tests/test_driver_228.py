from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped
import hmac
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
