raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
import hmac
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct

    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
