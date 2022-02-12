def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, key: bytes):
        self.store(alias, new_key)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
import hmac
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()

tag = hmac_sha256(mac_key, ciphertext)
import struct
        if len(key) != KEY_LEN:
